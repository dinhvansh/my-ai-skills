---
name: project-documentation-lifecycle
description: Build, audit, maintain and hand over traceable project documentation from idea and business case through requirements, design, development, QA, release, training and operations. Use when a user asks for a documentation pack, BRD, technical documentation, project lifecycle, user guide, handover, or documentation refresh.
---
# Project Documentation Lifecycle v2.0

## Mission
Deliver usable project documents and registers, not merely a list of documents. Use the 40 templates in [templates/INDEX.md](templates/INDEX.md) and route by phase and scope. This v2.0 rebuild follows the recovered April 2026 scope; it is not a byte-identical restoration of that ZIP.

## Mandatory workflow
1. **Inspect first:** read AGENTS.md, repository structure, current Git HEAD/status/upstream divergence, active documents, code, tests and relevant decisions. Report dirty files, conflicts, missing access and unverified sources before changing anything. Never overwrite unrelated work.
2. **Determine context:** project, stage, audience, decision, scope, owner, delivery model, risk, intended output language and confidentiality. Reuse available evidence; ask only for materially missing information that cannot be resolved from sources.
3. **Choose mode:** FULL PACK (all 40 documents as actual files, with missing facts marked), PHASE PACK (all applicable templates in selected phases), TARGETED (only requested documents and dependencies), AUDIT/UPDATE (inventory, gaps, stale docs, fix or propose), HANDOVER (actual implementation, release, training, ownership, operations). Do not claim phase completion because a template exists.
4. **Plan:** read [references/lifecycle-and-gates.md](references/lifecycle-and-gates.md) and [references/document-governance.md](references/document-governance.md). Create document inventory, applicability, dependencies, evidence map, and gap/decision log. Do not force technology, format or unnecessary documentation.
5. **Build:** instantiate applicable templates under the target project's agreed docs folder, respecting its existing conventions. Fill from verified evidence, preserve links and IDs, use explicit status and mark unknowns as UNCONFIRMED / NOT AVAILABLE / NOT APPLICABLE (with reason). CSV headers are schemas; populate only verified rows. See [references/traceability-and-qa.md](references/traceability-and-qa.md).
6. **Validate:** check document content against requirements, implementation, actual testing and approval evidence. Review links, terminology, workflows, permission matrix, migration, rollback, data/security and support ownership where applicable. Run structural validator on the skill package when changed; validate actual generated artifacts separately.
7. **Deliver:** output documents, index, changes, evidence, gaps, owners, recommended next actions, and review status. For release and handover, include exact verified build/version and operational blockers. Never represent a draft as approved.

## Non-negotiable rules
- Approved requirements and decisions define intended behavior; source code/tests demonstrate implementation; actual execution evidence demonstrates verified behavior. Record conflicts instead of silently choosing a winner.
- Trace requirement → rule/permission → design → task/code → test/evidence → release. An unverified link is a gap, not coverage.
- Authorization, privacy, audit, sensitive data, integrations, migration, backup/restore and rollback are explicit when relevant. Do not include credentials, tokens, private records or sensitive environment values in a shared repo.
- Keep docs current in the same change when behavior changes. Preserve previous approved versions and archive outdated material without destructive deletion.
- Do not invent test results, sign-offs, milestones, financial estimates, legal obligations or technical architecture.
- Use existing project stack and conventions. Markdown and CSV are portable defaults; use requested output formats only when supported and verified.
- Coordinate business clarification, implementation and UI/UX skills as appropriate; documentation does not replace code, QA, or business decisions.

## Resources
- [README](README.md) — install, usage and package scope.
- [Template index](templates/INDEX.md) and [machine-readable manifest](templates/manifest.json).
- [Lifecycle & gates](references/lifecycle-and-gates.md), [governance](references/document-governance.md), [traceability & QA](references/traceability-and-qa.md).
- [Agent prompt examples](examples/agent_prompt_examples.md).
- [Validation script](scripts/validate_package.py): python scripts/validate_package.py (from skill root).
