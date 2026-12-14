---
name: clarify-project-business
description: Discover, clarify and maintain project-specific business rules before implementation. Use for ambiguous requirements, workflow, approval routing, permissions, and domain logic.
---
# Clarify Project Business — reconstructed edition
Original package not recovered. This is a new reconstruction of the established workflow, not the original version.

## Workflow
- Read repository instructions, existing requirements, business rules, schema, code and tests before asking. Check Git state before making changes.
- Define the business objective, actors, scope, trigger, preconditions, normal flow, exceptions, approval/ownership, permissions, states, data, calculations and acceptance.
- Separate explicit user decisions, verified existing behavior, safe assumptions and unresolved questions. Do not treat implemented behavior as necessarily approved business policy.
- Resolve low-risk ambiguity from evidence; ask one concise question at a time for decisions that materially affect behavior, money, authorization, compliance or data integrity. Do not re-ask answered questions.
- Record confirmed rules in the existing project documentation, preserving history. Do not write private business information into a shared/global skill or overwrite rules silently.
- If a new request conflicts with an approved rule, show the conflict and impact; obtain a decision before changing the rule. Do not invent decision owners.
- Hand off a compact spec to requirement-to-implementation once sufficient. For large workflows include AS-IS/TO-BE, state transitions, role/permission matrix and exception scenarios.

## Rule register
Use the project's existing conventions, or record: rule ID, business domain, statement, scope, conditions, exceptions, owner, source/evidence, status (proposed/confirmed/deprecated), effective date, dependencies and acceptance example.
Keep unresolved items in a decision log with proposed options and impact. Never claim confirmation from an AI inference.

## Acceptance
A new agent can understand the rule, source, edge cases and intended behavior without repeating the same question. No unrelated scope or silent assumption is introduced.
