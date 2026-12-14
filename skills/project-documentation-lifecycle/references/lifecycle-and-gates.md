# Lifecycle routing and gates

Use gates as evidence-based checkpoints, not mandatory waterfall. Agile teams can revisit stages per increment. Select phase by decision and work, not dates; deliverables can overlap. Project size and risk determine depth, not the existence of a template.

| Phase | Exit condition | Evidence owner (role, confirm locally) |
|---|---|---|
| 00_Idea_And_Business_Case | Sponsor agrees on problem, scope, success metrics, feasibility and funding decision; otherwise mark discovery only. | Sponsor / product owner |
| 01_Requirement_And_Business_Analysis | Business owner confirms scope, workflow, rules, roles, acceptance and unresolved high-impact decisions. | Business owner / BA |
| 02_Solution_And_Technical_Design | Design owner reviews architecture, contracts, data, UX, security and migration risks with traceable requirements. | Architect / security reviewer |
| 03_Development_And_Implementation | Implementation is traceable, reproducible and reviewed; unresolved scope and verification gaps are visible. | Engineering lead |
| 04_Testing_And_UAT | Required tests have evidence or explicit waivers; UAT and release blockers are not hidden. | QA / business owner |
| 05_Release_And_Deployment | Release owner verifies readiness, deployment and rollback evidence; no production-ready claim based on CI alone. | Release owner |
| 06_Training_And_Handover | Users and support owners receive role-specific instructions, known limitations and actual acceptance evidence. | Business / support owner |
| 07_Operation_And_Support | Operational owners can monitor, recover, escalate and maintain the service with evidence and clear responsibilities. | Service owner |

## Applicability
For FULL PACK instantiate every template; use N/A with reason when genuinely outside scope. For PHASE PACK instantiate selected phase and link upstream/downstream dependencies. For TARGETED choose only relevant docs. For AUDIT classify existing docs: active, draft, superseded, duplicate, missing, archived; preserve originals. For HANDOVER prioritize actual versions, guides, permissions, support, monitoring, recovery and outstanding risks. Do not move or delete existing docs without authorization.

For SaaS, multi-tenant, financial or personal-data workflows include security, data lineage, access scope and audit review. For integrations include contracts, reconciliation and retries. For read-only sources make write restrictions explicit. For releases involving data changes include migration validation and rollback or documented forward-recovery strategy.

## Gate decision
Record gate ID, scope, status (NOT_REVIEWED / BLOCKED / CONDITIONAL / PASSED / N/A), required evidence, gaps, accountable owner, decision date and approval reference. No pass without evidence. A waiver records authority, reason, residual risk, expiry and follow-up. A plan or CI pass alone cannot prove production readiness.
