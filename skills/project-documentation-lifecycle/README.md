# Project Documentation Lifecycle — v2.0

Rebuild of the April 24, 2026 design: 8 phases, 40 actual templates (25 Markdown + 15 CSV), instructions and prompt examples. The old ZIP and exact historical template inventory are unavailable; these templates are a new complete inventory, not a claim of exact restoration.

## Install
Copy this entire directory (not only SKILL.md) to the target agent's supported skill directory, for example .claude/skills/project-documentation-lifecycle or .agents/skills/project-documentation-lifecycle, subject to the agent's configuration. Keep references and templates together. Do not enable automatic writes to production repositories without reviewing agent permissions.

## Use
Ask: "Follow project-documentation-lifecycle SKILL.md and create a full documentation pack for this project. Inspect existing repository evidence first, preserve existing docs, label unknowns, and report gaps." Select phase/targeted/audit/handover mode for smaller tasks. See [examples](examples/agent_prompt_examples.md).

## Package contents
- SKILL.md: routing and non-negotiable rules.
- templates/: 40 fillable templates, [index](templates/INDEX.md), manifest.
- references/: lifecycle gates, governance, traceability and QA.
- scripts/validate_package.py: offline structural check, no dependencies beyond Python 3.

CSV files are portable empty registers with defined headers; use a spreadsheet application or text editor, add rows from evidence, and save UTF-8. Markdown files contain fillable sections and document control. This pack does not contain project-specific business information, approvals or real test evidence. For a project, maintain an inventory with owner, version, status and source for each register as well as each Markdown document.

## Status
Rebuilt version 2.0 (2026-12-14). Static structure checks are distinct from agent-runtime tests and from QA of generated project documents. See [CHANGELOG](CHANGELOG.md).
