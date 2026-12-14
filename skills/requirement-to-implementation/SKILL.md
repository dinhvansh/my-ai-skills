---
name: requirement-to-implementation
description: Turn natural-language requirements into implementation-ready specifications, implement the smallest coherent change, and verify behavior. Use for new features, bug fixes, integrations, security, data and workflow changes.
---
# Requirement to Implementation — recovery edition
The recovered September 2026 core is preserved in [references/original-skill.md](references/original-skill.md). Read it first. Its original specialist reference files were not recovered; use the following fallback instead of pretending they exist.

1. Inspect AGENTS.md, current Git status/HEAD/upstream, project docs, code, schemas and tests. Report local changes or divergence; preserve existing work. Do not assume a technology stack.
2. Identify intent, changed/unchanged behavior, constraints and acceptance. Resolve what the repo answers. Ask only a material unresolved question; do not request ceremonial approval for clear requirements.
3. Route by affected areas. Write a compact spec: behavior, business rules, data/state, permissions, errors, validation, invariants and acceptance criteria. Distinguish facts from assumptions.
4. Plan affected files, existing abstractions, compatibility, migrations, rollback and verification. Implement only the coherent scope. Never bypass authorization or mutate a read-only data source.
5. Check specialist concerns: UI loading/empty/error/permissions/accessibility; API compatibility and input validation; DB integrity/migrations; server-side object and tenant authorization; workflow transition guards/idempotency/concurrency; integrations retry and reconciliation; jobs deduplication; secrets/log redaction; performance measurement; bug reproduction and regression.
6. Run proportionate lint/typecheck/build/unit/integration/E2E checks; inspect rendered UI when relevant. Explicitly report checks not run, failures, risks and assumptions. Never claim deployment, production readiness or passing tests without evidence.

Exit: requirement-to-test traceability, changed files, verified behavior, remaining blockers. For uncertain business rules use clarify-project-business; for documentation use project-documentation-lifecycle.
