---
name: ant-design-enterprise-ui-ux
description: Design, implement and review enterprise React interfaces with Ant Design when selected for the project, including forms, tables, layouts, responsive interaction and accessible states.
---
# Ant Design Enterprise UI/UX — recovery edition
Read [references/UI_UX_DESIGN_RULES.md](references/UI_UX_DESIGN_RULES.md), the recovered original design rules. The original skill ZIP and later versions were not recovered.

## Framework decision
Ant Design is not a mandatory choice across projects. Inspect the existing stack and select based on workflow, constraints and reuse. Do not migrate router, framework, API or database merely to redesign the UI.
When Ant Design is selected, inspect package.json and lockfile; verify installed versions and compatibility of antd, icons, ProComponents and dayjs. Use Ant Design Pro full reference templates (https://github.com/ant-design/ant-design-pro) as a separate reference workspace when requested; distinguish its complete framework from the component library. Do not install or upgrade packages silently. The historical rules are references, not a guarantee of current version compatibility.

## UX workflow
Define primary tasks, users, permissions, data density and information hierarchy. Inspect existing screens, identify friction, sketch alternatives and validate the chosen pattern. Use shared tokens and existing components before adding dependencies.
- Tables: meaningful columns, filtering/sorting/pagination, stable keys, selection, bulk actions with confirmation when destructive, loading/empty/error, accessible keyboard interaction.
- Forms: clear labels, defaults, validation, field-level errors, save/cancel, unsaved changes, predictable submission state, dependent fields.
- Navigation: preserve context, concise labels, discoverable actions, breadcrumb/back and role-aware visibility. UI hiding is not authorization.
- Layout: consistent density, alignment, typography, semantic color, contrast, light/dark support where applicable, responsive breakpoints and mobile overflow.
- Dashboard: use dashboard-design-best-practices for metrics and decisions; choose charts by analytical purpose, not visual novelty.

## Delivery
Provide a real working prototype if requested; inspect screenshots at target sizes and exercise task flow, permissions and error states. Run applicable typecheck/build/tests and report missing evidence. Do not call a screenshot or static mock a functioning application.
