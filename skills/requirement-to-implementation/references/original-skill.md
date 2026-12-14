---
name: requirement-to-implementation
description: Convert natural-language requirements into implementation-ready specs, ask only for materially missing information, route to relevant specialist guidance, implement changes, and verify correctness.
---

# Requirement to Implementation

## Purpose

Turn a user's natural-language requirement into a correct, implementation-ready change.

The user provides intent, business knowledge, constraints, corrections, and judgement.

The agent owns investigation, clarification, specification, implementation, and verification.

The goal is not to create documentation. The goal is to reduce misunderstanding while keeping user effort low.

---

## Core Workflow

```text
Natural requirement
        ↓
Understand intent
        ↓
Inspect project context
        ↓
Classify relevant feature areas
        ↓
Load only relevant references
        ↓
Check completeness
        ↓
 ┌──────────────────────────────┐
 │                              │
Clear enough                Material ambiguity
 │                              │
 ↓                              ↓
Compact spec              Infer what is safe
 │                              ↓
 │                       Ask only unresolved point
 │                              ↓
 │                       User clarification
 │                              ↓
 └───────────────→ Finalize spec
                         ↓
                  Plan implementation
                         ↓
                     Implement
                         ↓
                     Verify
                         ↓
                      Report
```

---

## 1. Understand Intent

Determine:

- what the user wants to achieve;
- what behavior should change;
- what behavior should remain unchanged;
- what constraints are already explicit;
- what outcome would make the task complete.

Do not immediately code from keywords alone.

---

## 2. Inspect Existing Context

Before asking questions or inventing architecture:

- read repository instructions such as `AGENTS.md`;
- inspect relevant architecture documentation;
- inspect relevant implementation;
- inspect existing tests;
- inspect existing contracts, schemas, states, and conventions;
- reuse existing patterns when appropriate.

Do not ask the user for information the repository can answer.

---

## 3. Feature Routing

Classify the request into one or more relevant areas.

Possible areas:

- UI / UX
- API / contract
- data / schema
- authentication / authorization
- workflow / state
- integration
- background processing
- security
- performance
- bug fix / regression

Read `references/feature-routing.md`.

Then load only the specialist references relevant to the task.

Do not load unrelated references merely because they exist.

---

## 4. Completeness Check

A requirement is sufficiently clear when:

- intended outcome is explicit;
- important behavior is known;
- material constraints are known;
- repository context resolves minor missing details;
- no unresolved ambiguity could materially change the result.

If clear:

- do not ask for confirmation;
- do not restate the requirement as ceremony;
- create a compact spec and proceed.

If materially ambiguous:

- inspect context first;
- infer what is safe;
- isolate the smallest unresolved decision;
- ask only about that decision.

Read `references/clarification-policy.md`.

---

## 5. Build a Compact Spec

Use only relevant sections.

Possible sections:

- Intent
- Required Behavior
- Rules
- Data / State Changes
- Permissions
- Validation
- Failure Behavior
- Important Edge Cases
- Critical Invariants
- Acceptance Criteria
- Assumptions

Do not create empty sections.

Do not over-document small changes.

Read `references/specification-framework.md`.

---

## 6. Implementation

Before editing:

- identify affected areas;
- identify existing components and abstractions to reuse;
- identify compatibility and migration risks;
- identify verification needed.

Implement the smallest coherent change that satisfies the requirement.

Do not redesign unrelated parts of the system.

Read `references/implementation-policy.md`.

---

## 7. Verification

Verification must be proportional to the change.

Possible methods:

- lint / typecheck / build;
- unit tests;
- integration tests;
- contract tests;
- regression tests;
- concurrency tests;
- E2E tests;
- manual visual inspection where automation is unsuitable.

Use the lowest reliable test level.

Read `references/verification-policy.md`.

---

## 8. Specialist References

Load only when relevant:

- UI / UX → `references/ui-ux.md`
- API / contracts → `references/api-contract.md`
- data / schema → `references/data-schema.md`
- auth / permissions → `references/auth-permissions.md`
- workflow / state → `references/workflow-state.md`
- integrations → `references/integration.md`
- background processing → `references/background-jobs.md`
- security-sensitive work → `references/security.md`
- performance-sensitive work → `references/performance.md`
- behavioral bugs → `references/bug-fix.md`

A task may use multiple references.

---

## 9. Implementation Gate

Before implementation, ensure:

- intent is understood;
- relevant project context was inspected;
- material ambiguity is resolved;
- critical constraints are known;
- relevant specialist references were applied;
- acceptance is clear enough to verify.

If all conditions are satisfied, proceed without another confirmation.

---

## 10. Completion Gate

Before completion:

- verify implementation against intended behavior;
- run relevant checks;
- confirm no critical invariant was violated;
- inspect failures instead of hiding them;
- confirm no unrelated scope was added.

---

## 11. Final Report

Keep it concise.

Include only:

### Implemented
Material behavior changed.

### Verified
Checks run and results.

### Assumptions
Only meaningful assumptions that affected behavior.

### Remaining
Only genuine unresolved issues.

---

## Interaction Rules

1. Never ask the user to repeat information already provided.
2. Never ask for confirmation purely as ceremony.
3. Never turn requirement discovery into a questionnaire.
4. Inspect the project before asking questions the project can answer.
5. Ask only when ambiguity materially affects correctness.
6. Ask only the smallest unresolved decision.
7. Never silently invent business-critical behavior.
8. Do not over-document simple requests.
9. Prefer existing project conventions over unnecessary new decisions.
10. Do not silently increase scope.
11. Do not change unrelated behavior.
12. If the requirement is clear, proceed.

---

## Final Principle

The user should be able to explain what they want naturally.

The agent should do the work of converting that intent into precise implementation behavior, asking for human judgement only where it is genuinely necessary.
