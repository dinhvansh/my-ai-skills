# Traceability and QA

## ID conventions (adapt existing IDs)
BR-### business requirement, FR-### / NFR-### requirement, RULE-###, PERM-###, ADR-###, TASK-###, TC-###, DEF-###, REL-###. Stable IDs must be unique in their registry. Keep evidence paths or URLs resolvable to a specific revision, build, issue, test run or approval.

Example (synthetic): BR-001 → FR-001 → RULE-001/PERM-001 → ADR-001 → TASK-001/PR → TC-001/TC-002 → REL-001. A negative authorization test checks a user outside permitted scope; a positive test verifies an authorized user. No claim that the example has run.

## Review checklist
| Gate | Check | Failure handling |
|---|---|---|
| Structure | Every applicable document exists and opens; CSV headers, IDs, links, versions and inventory consistent | Repair or mark missing |
| Business | Objectives, scope, rules, actors, state transitions, exception paths, acceptance, owners align | Escalate decision gaps |
| Security | Explicit allow/deny actions and scopes; server-side enforcement, negative tests, privacy, audit, separation of duties where relevant | Block sensitive release or record authorized waiver |
| Technical | Architecture, data, API, migrations and commands match repository/evidence | Mark proposed or unverified; fix drift |
| Test | Requirements map to test IDs; actual evidence, environment, build, failures and defects recorded | No false pass; retest or waiver |
| Release | Version, readiness, backup, rollback, deployment, smoke and ownership | Block or record conditional decision |
| Handover | Real UI/role instructions, admin support, known issues, escalation, ownership | Record gaps and accountable owner |
| Operations | Monitoring, incident, restore drill, RPO/RTO, access review | Identify missing capability and risk |
| Confidentiality | No real secrets, private project records or inappropriate data in shared docs | Remove/redact before sharing |

## Output audit record
Record project/revision, mode, selected documents, number generated/updated, evidence checked, missing facts, broken links, uncovered requirements, untested items, unresolved high-risk gaps, reviewers and gate state. Counts are descriptive only; never substitute template count or static validation for delivery readiness.

For test status use NOT_RUN/PASS/FAIL/BLOCKED/N/A with reason. For generated documents verify content separately from package structure. Run the package validator only for template inventory and local links; it does not validate business truth or agent behavior.
