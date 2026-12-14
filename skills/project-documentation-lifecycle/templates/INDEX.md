# Template catalog — 40 documents

All templates are fillable, not completed project documents. MD = narrative/structured document; CSV = register schema. Maintain document control for both via project inventory. Every phase has five templates.

## 00_Idea_And_Business_Case — Idea & Business Case

Sponsor agrees on problem, scope, success metrics, feasibility and funding decision; otherwise mark discovery only.

| ID / template | Purpose | Format |
|---|---|---|
| [Project Charter](00_Idea_And_Business_Case/00-01-project-charter.md) | Set project mandate, accountability and decision boundaries. | MD |
| [Business Case](00_Idea_And_Business_Case/00-02-business-case.md) | Compare options and justify investment. | MD |
| [Stakeholder and RACI Register](00_Idea_And_Business_Case/00-03-stakeholder-raci.csv) | Map stakeholders and accountability per decision or deliverable. | CSV |
| [Feasibility and Options Assessment](00_Idea_And_Business_Case/00-04-feasibility-options.md) | Evaluate practical viability without prescribing technology. | MD |
| [Risk, Assumption and Dependency Register](00_Idea_And_Business_Case/00-05-risk-assumption-dependency-register.csv) | Maintain risk, assumption, issue and dependency tracking across all phases. | CSV |

## 01_Requirement_And_Business_Analysis — Requirements & Business Analysis

Business owner confirms scope, workflow, rules, roles, acceptance and unresolved high-impact decisions.

| ID / template | Purpose | Format |
|---|---|---|
| [Business Requirements Document (BRD)](01_Requirement_And_Business_Analysis/01-01-brd.md) | Specify what the business needs and why. | MD |
| [AS-IS / TO-BE Process and Workflow](01_Requirement_And_Business_Analysis/01-02-process-workflow.md) | Capture end-to-end flow with actors, exceptions and state transitions. | MD |
| [Functional and Nonfunctional Requirement Register](01_Requirement_And_Business_Analysis/01-03-requirement-register.csv) | Track functional, nonfunctional, reporting and data requirements. | CSV |
| [Business Rules and Decision Log](01_Requirement_And_Business_Analysis/01-04-business-rules-decision-log.csv) | Version confirmed rules and decisions; identify conflicts and gaps. | CSV |
| [Role and Permission Matrix](01_Requirement_And_Business_Analysis/01-05-role-permission-matrix.csv) | Define explicit resource and action permissions, scope and separation of duties. | CSV |

## 02_Solution_And_Technical_Design — Solution & Technical Design

Design owner reviews architecture, contracts, data, UX, security and migration risks with traceable requirements.

| ID / template | Purpose | Format |
|---|---|---|
| [Solution Architecture and ADR](02_Solution_And_Technical_Design/02-01-solution-architecture.md) | Describe the selected architecture and its alternatives. | MD |
| [Data Model and Dictionary](02_Solution_And_Technical_Design/02-02-data-model-dictionary.md) | Describe entities, fields, constraints, ownership and lifecycle. | MD |
| [API and Integration Contract](02_Solution_And_Technical_Design/02-03-api-integration-contract.md) | Define contracts and failure behavior across system boundaries. | MD |
| [UI/UX and Screen Specification](02_Solution_And_Technical_Design/02-04-ui-ux-specification.md) | Connect screens to user tasks, behavior and acceptance. | MD |
| [Security, Privacy and Threat Model](02_Solution_And_Technical_Design/02-05-security-privacy-threat-model.md) | Identify threats and controls, including access, privacy and audit. | MD |

## 03_Development_And_Implementation — Development & Implementation

Implementation is traceable, reproducible and reviewed; unresolved scope and verification gaps are visible.

| ID / template | Purpose | Format |
|---|---|---|
| [Developer Setup and Environment Guide](03_Development_And_Implementation/03-01-development-setup.md) | Enable a new developer to reproduce the supported environment. | MD |
| [Implementation Backlog and Traceability](03_Development_And_Implementation/03-02-implementation-backlog.csv) | Translate requirements into coherent delivery tasks. | CSV |
| [Coding, Git and Review Standards](03_Development_And_Implementation/03-03-coding-review-standards.md) | Set coding practices and evidence requirements by stack. | MD |
| [Implementation Design and Change Record](03_Development_And_Implementation/03-04-implementation-design-record.md) | Document what was built and deviations from approved design. | MD |
| [Configuration and Data Migration Plan](03_Development_And_Implementation/03-05-configuration-data-migration.md) | Manage configuration and data change with verified rollback or recovery. | MD |

## 04_Testing_And_UAT — Testing & UAT

Required tests have evidence or explicit waivers; UAT and release blockers are not hidden.

| ID / template | Purpose | Format |
|---|---|---|
| [Test Strategy and Plan](04_Testing_And_UAT/04-01-test-strategy-plan.md) | Define risk-based verification scope and readiness. | MD |
| [Test Cases and Execution Register](04_Testing_And_UAT/04-02-test-case-register.csv) | Track scenarios, expected results, observed results and evidence. | CSV |
| [Defect and Regression Register](04_Testing_And_UAT/04-03-defect-register.csv) | Track failures and verify fixes. | CSV |
| [UAT Plan and Sign-off](04_Testing_And_UAT/04-04-uat-plan-signoff.md) | Capture business validation and formal acceptance evidence. | MD |
| [Requirements Traceability Matrix (RTM)](04_Testing_And_UAT/04-05-requirement-traceability-matrix.csv) | Map requirement through rules, design, implementation, test and release. | CSV |

## 05_Release_And_Deployment — Release & Deployment

Release owner verifies readiness, deployment and rollback evidence; no production-ready claim based on CI alone.

| ID / template | Purpose | Format |
|---|---|---|
| [Release Readiness Checklist](05_Release_And_Deployment/05-01-release-readiness-checklist.csv) | Track evidence for release gates. | CSV |
| [Deployment and Rollback Runbook](05_Release_And_Deployment/05-02-deployment-runbook.md) | Provide an executable, environment-specific release procedure. | MD |
| [Release Notes and Known Issues](05_Release_And_Deployment/05-03-release-notes.md) | Communicate verified changes and compatibility impacts. | MD |
| [CI/CD and Environment Map](05_Release_And_Deployment/05-04-cicd-environment-map.md) | Document pipelines, artifact promotion and environment controls. | MD |
| [Cutover, Deployment and Approval Log](05_Release_And_Deployment/05-05-cutover-approval-log.csv) | Record actual release decisions, steps and evidence. | CSV |

## 06_Training_And_Handover — Training & Handover

Users and support owners receive role-specific instructions, known limitations and actual acceptance evidence.

| ID / template | Purpose | Format |
|---|---|---|
| [End User Guide](06_Training_And_Handover/06-01-end-user-guide.md) | Enable users to perform real tasks by role. | MD |
| [Administrator Guide](06_Training_And_Handover/06-02-admin-guide.md) | Document supported administrative and configuration tasks. | MD |
| [Training Plan and Materials](06_Training_And_Handover/06-03-training-plan-materials.md) | Prepare role-based onboarding and exercises. | MD |
| [Handover and Ownership Checklist](06_Training_And_Handover/06-04-handover-checklist.csv) | Transfer assets, access, documentation and accountability. | CSV |
| [Support FAQ and Service Catalog](06_Training_And_Handover/06-05-support-faq-service-catalog.md) | Help users and support teams route requests and resolve common problems. | MD |

## 07_Operation_And_Support — Operations & Support

Operational owners can monitor, recover, escalate and maintain the service with evidence and clear responsibilities.

| ID / template | Purpose | Format |
|---|---|---|
| [Operations and Monitoring Runbook](07_Operation_And_Support/07-01-operations-runbook.md) | Enable routine operation and evidence-based troubleshooting. | MD |
| [SLA/SLO and Escalation Matrix](07_Operation_And_Support/07-02-sla-slo-escalation.csv) | Define service expectations and measurable ownership. | CSV |
| [Backup, Restore and Disaster Recovery](07_Operation_And_Support/07-03-backup-disaster-recovery.md) | Define recovery capability and verify actual restore drills. | MD |
| [Incident and Problem Register](07_Operation_And_Support/07-04-incident-problem-register.csv) | Record incident timeline, impact, root cause and follow-up. | CSV |
| [Maintenance, Change and Access Review Register](07_Operation_And_Support/07-05-maintenance-change-access-review.csv) | Track ongoing improvements, patches, access reviews and approved changes. | CSV |
