#!/usr/bin/env python3
"""Agent SessionEnd hook: draft marketplace lessons from a session, then file the safe ones.
The headless reviewer only returns JSON; this script holds any lesson with private details instead of filing it."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO = os.environ.get("SESSION_RETRO_REPO", "andymond/ai-marketplace")
LABEL = "session-lesson"
HOME = Path(os.environ.get("SESSION_RETRO_DIR", Path.home() / ".session-retrospective"))
GUARD = "SESSION_RETROSPECTIVE_RUNNING"
DRY_RUN = os.environ.get("SESSION_RETRO_DRY_RUN") == "1"
CHANGE_TOOLS = {"Edit", "Write", "NotebookEdit"}
CHANGE_MARKERS = ("git commit", "apply_patch")
FIELDS = ["title", "skill", "change", "why", "evidence"]
LESSON = {"type": "object", "additionalProperties": False, "required": FIELDS,
          "properties": {field: {"type": "string"} for field in FIELDS}}
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["lessons"],
          "properties": {"lessons": {"type": "array", "items": LESSON}}}
PRIVATE_SHAPES = [  # Never safe in a public lesson: emails, issue refs, home paths, credentials, long tokens.
    r"[\w.+-]+@[\w-]+\.[\w.]+", r"#\d+\b", r"/Users/|/home/|~/", r"(?i)\b(password|secret|token|api_?key)\s*[:=]",
    r"-----BEGIN|\b(AKIA|ghp_|gho_|github_pat_|sk-|re_|xox[abp]-)\w", r"\b(?=[\w-]*\d)(?=[\w-]*[A-Za-z])[\w-]{32,}"]


def worth_reviewing(prompts, changes):
    # A short or read-only session rarely changes guidance, and each review costs a headless run.
    return prompts >= 3 and changes >= 1


def main():
    if sys.argv[1:2] == ["--run"]:
        return run(Path(sys.argv[2]))
    if os.environ.get(GUARD):  # SessionEnd of the headless review session itself.
        return
    event = json.load(sys.stdin)
    jobs = HOME / "jobs"
    jobs.mkdir(parents=True, exist_ok=True, mode=0o700)
    job = jobs / f"{event['session_id']}.json"
    if job.exists() or not Path(event.get("transcript_path") or "").is_file():
        return
    job.write_text(json.dumps(event))
    log = open(HOME / "hook.log", "a")
    subprocess.Popen([sys.executable, __file__, "--run", str(job)], start_new_session=True,
                     stdin=subprocess.DEVNULL, stdout=log, stderr=log, env={**os.environ, GUARD: "1"})


def run(job):
    event = json.loads(job.read_text())
    session = event["session_id"]
    text, prompts, changes = condense(Path(event["transcript_path"]))
    if not worth_reviewing(prompts, changes):
        return print(f"{session}: skipped ({prompts} prompts, {changes} changes)")
    condensed = job.with_suffix(".txt")
    condensed.write_text(text)
    try:
        review = REVIEWERS[os.environ.get("SESSION_RETRO_REVIEWER", "claude")]
        lessons = review(condensed, open_titles())[:3]
    finally:
        condensed.unlink()
    terms = private_terms(event.get("cwd", ""))
    for lesson in lessons:
        leaks = find_leaks(lesson, terms)
        if leaks:
            hold(session, lesson, leaks)
        else:
            file_issue(lesson)


def condense(transcript, limit=150_000):
    lines, prompts, changes = [], 0, 0
    for raw in transcript.open():
        for role, kind, value in (item for read in ENTRY_READERS for item in read(json.loads(raw))):
            if kind == "text":
                said = re.sub(r"<system-reminder>.*?</system-reminder>", "", value, flags=re.S).strip()
                if said:
                    prompts += role == "user"
                    lines.append(f"{role.upper()}: {said[:2000]}")
            elif kind == "tool":
                name, detail = value
                changes += name in CHANGE_TOOLS or any(marker in detail for marker in CHANGE_MARKERS)
                lines.append(f"TOOL {name}: {detail[:300]}")
            else:  # Readers pass on tool errors only. Successful output is where secrets live.
                lines.append(f"ERROR: {value[:300]}")
    return "\n".join(lines)[-limit:], prompts, changes


def claude_entries(entry):
    if entry.get("type") not in ("user", "assistant"):
        return
    content = (entry.get("message") or {}).get("content")
    for block in [{"type": "text", "text": content}] if isinstance(content, str) else content or []:
        if block.get("type") == "text":
            yield entry["type"], "text", block["text"]
        elif block.get("type") == "tool_use":
            tool_input = block.get("input", {})
            detail = tool_input.get("command") or tool_input.get("file_path") or json.dumps(tool_input)
            yield "assistant", "tool", (block["name"], str(detail))
        elif block.get("type") == "tool_result" and block.get("is_error"):
            yield "user", "error", json.dumps(block.get("content"))


def hook_prompt(condensed, titles):
    return (f"session-retrospective skill in hook mode. The condensed session transcript is {condensed}. "
            f"Lessons already filed: {json.dumps(titles)}.")


def review_with_claude(condensed, titles):
    prompt = f"Use the ai-marketplace:{hook_prompt(condensed, titles)}"
    # dontAsk denies reads outside these folders, so an injected instruction can't pull other files into a lesson.
    readable = [condensed.parent, Path.home() / ".claude" / "plugins", os.environ.get("SESSION_RETRO_PLUGIN_DIR")]
    command = ["claude", "-p", prompt, "--tools", "Read,Skill", "--permission-mode", "dontAsk", "--allowedTools",
               "Skill(ai-marketplace:session-retrospective)", *[f"Read(/{Path(p).resolve()}/**)" for p in readable if p],
               "--output-format", "json", "--json-schema", json.dumps(SCHEMA), "--no-session-persistence",
               "--max-budget-usd", os.environ.get("SESSION_RETRO_BUDGET_USD", "1")]
    if os.environ.get("SESSION_RETRO_MODEL"):
        command += ["--model", os.environ["SESSION_RETRO_MODEL"]]
    if os.environ.get("SESSION_RETRO_PLUGIN_DIR"):  # A marketplace checkout, for testing unreleased skills.
        command += ["--plugin-dir", os.environ["SESSION_RETRO_PLUGIN_DIR"]]
    reply = json.loads(subprocess.run(command, cwd=condensed.parent, capture_output=True, text=True,
                                      timeout=900, check=True).stdout)
    return (reply.get("structured_output") or json.loads(reply["result"]))["lessons"]


def codex_entries(entry):
    # Codex tool output has no error flag, so none of it is kept.
    payload = entry.get("payload") or {}
    if entry.get("type") != "response_item":
        return
    if payload.get("type") == "message" and payload.get("role") in ("user", "assistant"):
        for part in payload.get("content") or []:
            if not part.get("text", "").startswith("<"):  # Skip injected context, such as <environment_context>.
                yield payload["role"], "text", part["text"]
    elif payload.get("type") in ("function_call", "custom_tool_call"):
        yield "assistant", "tool", (payload.get("name", "tool"), str(payload.get("input") or payload.get("arguments")))


def review_with_codex(condensed, titles):
    # The read-only sandbox blocks writes and network access, but not reads elsewhere on disk.
    schema, reply = condensed.with_suffix(".schema.json"), condensed.with_suffix(".reply.json")
    schema.write_text(json.dumps(SCHEMA))
    prompt = f"Use the {hook_prompt(condensed, titles)}"
    if os.environ.get("SESSION_RETRO_PLUGIN_DIR"):  # A marketplace checkout, for testing unreleased skills.
        prompt += f" The skill is {Path(os.environ['SESSION_RETRO_PLUGIN_DIR']) / 'skills/session-retrospective/SKILL.md'}."
    command = ["codex", "exec", "--ephemeral", "--sandbox", "read-only", "--skip-git-repo-check", "--color", "never",
               "-C", str(condensed.parent), "--output-schema", str(schema), "-o", str(reply)]
    if os.environ.get("SESSION_RETRO_MODEL"):
        command += ["-m", os.environ["SESSION_RETRO_MODEL"]]
    try:
        # codex exec reads piped stdin as extra input, so an inherited pipe would hang the review.
        subprocess.run([*command, prompt], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=900,
                       check=True)
        return json.loads(reply.read_text())["lessons"]
    finally:
        schema.unlink(missing_ok=True)
        reply.unlink(missing_ok=True)


ENTRY_READERS = [claude_entries, codex_entries]
REVIEWERS = {"claude": review_with_claude, "codex": review_with_codex}


def open_titles():
    listed = subprocess.run(["gh", "issue", "list", "--repo", REPO, "--label", LABEL, "--state", "open",
                             "--json", "title", "--limit", "200"], capture_output=True, text=True)
    return [issue["title"] for issue in json.loads(listed.stdout or "[]")]


def private_terms(cwd):
    terms = {Path.home().name, os.environ.get("USER", "")}
    for key in ("user.name", "user.email"):
        terms.update(git(cwd, "config", key).split())
    login = subprocess.run(["gh", "api", "user", "--jq", ".login"], capture_output=True, text=True)
    terms.add(login.stdout.strip())
    remote = git(cwd, "remote", "get-url", "origin")
    terms.update(re.split(r"[:/]", re.sub(r"(\.git)?$", "", remote))[-2:])
    if cwd.startswith(str(Path.home())):
        terms.update(Path(cwd).relative_to(Path.home()).parts[1:])
    denylist = HOME / "denylist.txt"
    terms.update(denylist.read_text().split() if denylist.exists() else ())
    return {term for term in terms if len(term) >= 3}


def git(cwd, *args):
    if not os.path.isdir(cwd):
        return ""
    return subprocess.run(["git", "-C", cwd, *args], capture_output=True, text=True).stdout.strip()


def find_leaks(lesson, terms):
    text = " ".join(lesson[field] for field in FIELDS)
    shapes = [match.group() for shape in PRIVATE_SHAPES for match in re.finditer(shape, text)]
    named = [term for term in terms if re.search(rf"(?<![\w-]){re.escape(term)}(?![\w-])", text, re.I)]
    return shapes + named


def hold(session, lesson, leaks):
    held = HOME / "held"
    held.mkdir(exist_ok=True, mode=0o700)
    path = held / f"{session}-{re.sub(r'[^a-z0-9]+', '-', lesson['title'].lower())[:60]}.json"
    path.write_text(json.dumps({**lesson, "held_for": sorted(set(leaks))}, indent=2))
    print(f"held {path} ({len(leaks)} private matches)")


def file_issue(lesson):
    body = (f"**Skill:** `{lesson['skill']}`\n\n**Proposed change**\n\n{lesson['change']}\n\n"
            f"**Why**\n\n{lesson['why']}\n\n**Evidence**\n\n{lesson['evidence']}\n\n"
            "_Drafted by the session-retrospective hook from an agent session. Review before acting._")
    if DRY_RUN:
        return print(f"[dry run] {lesson['title']}\n{body}\n")
    subprocess.run(["gh", "issue", "create", "--repo", REPO, "--label", LABEL,
                    "--title", lesson["title"], "--body", body], check=True)


if __name__ == "__main__":
    main()
