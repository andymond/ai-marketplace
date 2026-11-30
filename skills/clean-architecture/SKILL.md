---
name: clean-architecture
description: Design or assess software boundaries using principles from Robert C. Martin's Clean Architecture while keeping the structure proportionate to the system.
---

# Clean architecture

Use this skill when designing or reviewing module, service, or application boundaries. It is informed by Robert C. Martin's [Clean Architecture](https://www.informit.com/store/clean-architecture-a-craftsmans-guide-to-software-structure-9780134494272); apply its dependency and policy-separation ideas without assuming every project needs the same layers.

## Start from the problem

- Consider deployment shape, team ownership, testability, and likely axes of change alongside code organization.
- Separate core policies and use cases from delivery mechanisms and infrastructure where that distinction helps.
- Prefer the simplest boundary that isolates a real reason for change. A small application may be clearer as a few cohesive modules than as a full set of layers.

## Shape dependencies deliberately

- Keep volatile details such as frameworks, databases, user interfaces, and external services behind boundaries when that protects stable business rules or allows useful substitution.
- Point source dependencies toward stable policy where practical. Inner policy should not depend on outer framework types or infrastructure-specific data formats.
- Use interfaces, ports, or adapters where they clarify ownership and control flow, not for every class.
- Make data crossing a boundary explicit and owned by the receiving policy. Translate external schemas at the edge instead of letting them spread through the core.
- Let use cases carry application-specific orchestration. Keep entities focused on business rules that are genuinely shared and stable.

## Validate the architecture

- Trace a representative change through the proposed boundaries. Check that business rules can be tested without starting infrastructure and that an outer detail can change without rewriting policy.
- Watch for awkward abstractions, duplicated mappings, or ceremony out of scale with the codebase.
- Prefer incremental boundary improvements that preserve behavior over rewrites that only make folders or diagrams match a pattern.
- Explain the forces and tradeoffs: coupling reduced, complexity added, and the cost of a simpler alternative. Say where the current design is already sufficient and which assumptions would change the recommendation.
