---
name: project-documentation-lifecycle
description: Establish and maintain project documentation from idea and requirements through solution design, implementation, QA, release, training, handover and operations.
---
# Project Documentation Lifecycle — reconstructed edition
The April 2026 ZIP and 40-template pack were not recovered. This is a new reconstruction of the documented lifecycle, not a copy of the original.

## Rules
Check Git state, repository conventions, project stage, audience and existing documents before adding files. Reuse existing structure. Treat approved business decisions as requirements and code/tests as evidence of implementation; distinguish target design, implemented state, verified state and unresolved gaps. Do not invent architecture, approvals, test results or production status. Avoid credentials and personal data.
Use lightweight documents for small changes; full documentation for significant business, security, integration and release changes. Every document has owner (if known), status, date/version, purpose and source/related decisions. Maintain traceability IDs from requirement → design → implementation → test → release.

## Lifecycle deliverables
1. Idea / business case: problem, objectives, success measures, scope, constraints, stakeholders, risks, feasibility and decision.
2. Requirements: BRD, process AS-IS/TO-BE, functional/nonfunctional requirements, business rules, user stories, role/permission matrix, data requirements, acceptance criteria and decision log.
3. Solution design: architecture, component boundaries, API and integration contract, data model/dictionary, workflow/state, security/threat review, ADRs, UI specification and migration plan.
4. Development: repository setup, conventions, implementation tasks, configuration/environment reference without secrets, code review and dependency decisions.
5. Testing/UAT: strategy, test cases, regression, evidence, defects, traceability and UAT approval status.
6. Release/deployment: version, release notes, prerequisites, migration/backup/rollback, CI/CD, deployment verification, known issues and approvals.
7. Training/handover: role-specific user guide, admin guide, onboarding, support ownership and acceptance.
8. Operations/support: monitoring/SLA, runbook, backup/restore, incident log, change log, escalation, access review and maintenance.

## Maintenance
Inventory documents as active/draft/outdated/duplicate/archived. Verify against current repository and decisions; preserve history. Update affected documents in the same change, mark missing evidence and cross-link. For large rewrites archive rather than permanently delete without authorization.
At handover identify owners, current versions, release evidence, known issues, support paths, rollback and unresolved risks. Never claim a sign-off not recorded.

## Minimal reusable template
Title | Purpose | Owner | Status/version | Scope | Sources/decisions | Content | Acceptance/evidence | Risks/open issues | Change history.
Use tables for requirement ID, description, owner, priority, acceptance, implementation link, test ID and status.
