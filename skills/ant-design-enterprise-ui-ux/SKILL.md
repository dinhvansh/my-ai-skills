---
name: ant-design-enterprise-ui-ux
description: Design, implement, and review enterprise interfaces using Ant Design, ProComponents, Ant Design Pro templates, Ant Design Charts/G2, AntV S2, Ant Design X, GPT-Vis, and G6/X6. Use for new or existing enterprise applications, admin portals, dashboards, reports, forms, pivot tables, AI assistants, workflow editors, or supporting-skill setup. Select tools by requirements and preserve existing contracts and behavior outside the authorized scope.
---

# Ant Design Enterprise UI/UX

Read [UI/UX design rules](references/UI_UX_DESIGN_RULES.md) before designing or implementing an interface. Follow this reference for core components, theming, data behavior, and verification.

Read [ecosystem selection and setup](references/ANT_ECOSYSTEM.md) when selecting packages, preparing Ant Design Pro examples, or building charts, pivots, AI interfaces, or graphs.

Read [GPT-Vis integration](references/GPT_VIS.md) for AI-generated visualizations and the official chart-visualization agent skill.

## 1. Inspect the project

- Read applicable AGENTS.md files and the current request. Check Git status, uncommitted work, and remote state when a repository is available.
- Report new upstream commits, divergence, or conflicts before continuing. Preserve unrelated changes.
- Identify the package manager, React, antd, ProComponents, router, theme, and shared components.
- Preserve compatible installed versions. Check peerDependencies before adding packages; never bypass conflicts with --force or --legacy-peer-deps.
- Use Ant Design as the primary UI kit within the requested scope. Do not replace the framework/router or migrate the whole application without authorization.

## 2. Set up and use supporting skills

- For setup tasks, follow section 2 of the reference to install packages and the official Ant Design skill, UI UX Pro Max, and Web Design Guidelines.
- Install once per project; do not rerun installers for each UI task. Repository/Codex installations do not automatically make skills available in every ChatGPT session.
- Confirm that each supporting skill exists and read its actual SKILL.md before invoking it.
- Use UI UX Pro Max for new layouts or substantial redesigns. Constrain recommendations to Ant Design, dense business data, desktop-first usage, and the project's interface language. Preserve established design tokens.
- Use the official skill from ant-design/ant-design-cli to look up antd APIs for the installed version. Use official ProComponents documentation for ProTable, ProForm, and ProLayout APIs.
- Use web-design-guidelines to review changed interfaces after implementation.
- If a supporting skill/tool is unavailable, state what is missing and continue feasible work using these rules and official documentation. Never claim to have used an unavailable skill.

## 3. Select the ecosystem before coding

- Use antd + ProComponents for business forms and operational lists; use S2 for multidimensional/pivot analysis, not editable transaction grids.
- Use Ant Design Charts for standard React charts; use G2 directly only when grammar-level customization is required. Do not implement both for the same chart.
- Use Ant Design X for conversational AI interfaces, not as a reporting engine. Add SDK/Markdown packages only for required features.
- Use GPT-Vis for AI-generated visualizations backed by verified data. Follow its reference for renderer setup and the official chart-visualization skill; keep coding-agent instructions separate from runtime model integration.
- Use G6 for relationship analysis and X6 for editable node/edge diagrams. Neither executes approval workflows or guarantees BPMN semantics.
- Prepare a separate runnable Ant Design Pro reference application during a full ecosystem setup. Inspect actual dashboard/list/form/detail examples before choosing a pattern. Keep its dependencies, mocks, and Umi configuration outside the production app unless scaffold adoption is explicitly in scope.
- Record selected tools and rejected alternatives briefly in project documentation. Install required runtime packages only; do not install the entire ecosystem for a single table screen.

## 4. Select components around user tasks

- Determine the user, primary task, filters, columns, actions, and drill-down levels before selecting a layout.
- Use ProLayout + PageContainer for a new admin shell; reuse an existing shell in established applications.
- Use ProTable for lists with search and toolbars; use Table for simple tables or specialized report layouts.
- Use QueryFilter for multi-field report filters. Avoid two competing filter owners for the same table.
- Use ProForm for long business forms, Form for small forms, and ModalForm/DrawerForm for quick edits with sufficient space.
- Use Drawer + ProDescriptions for quick inspection; use a dedicated page + Tabs for complex detail with a shareable route.
- Use @ant-design/icons. Do not mix UI kits or rebuild components already available in the project.

## 5. Protect data and usability

- Use server-side pagination, filtering, and sorting for large datasets; do not download everything merely to paginate locally.
- Distinguish totals across filtered results from current-page totals, zero from null, and different business date types. Preserve calculations.
- Preserve filters/sort/page during drill-down and back navigation. Forward context correctly and ignore stale responses.
- Use stable IDs as rowKey, right-align numbers, use tabular numerals, and show units/currencies.
- Centralize theming through ConfigProvider and design tokens. Avoid scattered overrides of internal .ant-* DOM structures.
- Preserve APIs and authorization. Hiding a button does not replace server-side permission checks.
- Treat Ant Design as the component presentation layer. Business requirements determine layout, data, and behavior; using the right component alone does not establish good UX.

## 6. Verify and deliver

- Review with Web Design Guidelines when available. Check loading/empty/error states, filters/reset/sort/pagination, and drill-down.
- Check labels, keyboard access, visible focus, and responsive behavior at supported widths. Claim visual verification only after actually inspecting the running interface.
- Run appropriate project typecheck/lint/build scripts and meaningful business checks when behavior changes.
- Report changed screens/components, skills actually used, checks run, and remaining limitations.
- When asked to create project rules, use the reference as the UI_UX_DESIGN_RULES.md template and add a short AGENTS.md instruction without overwriting existing rules.

- For charts/pivots, verify aggregate definitions, totals, filters, drill-down context, negative/null values, and export scope. Provide an accessible data alternative to canvas output.
- For AI reporting, verify server-side authorization, validated structured query/filter requests, source/period disclosure, streaming cancellation, and recovery; never expose provider secrets in browser code.
- For imperative visualization engines, verify cleanup, resize handling, route unmount/remount, and duplicate-instance prevention.
