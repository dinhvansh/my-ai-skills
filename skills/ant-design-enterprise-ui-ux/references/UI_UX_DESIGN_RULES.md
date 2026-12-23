# UI/UX Design Rules — Ant Design Enterprise Applications

Use these rules for React ERP, reporting, dashboard, and internal application interfaces. **Ant Design is the selected primary UI kit.** Follow the project's interface language; English instructions do not require English UI labels.

## Contents

1. Selected tools
2. One-time setup
3. Supporting-skill workflow
4. Component selection
5. Theme and layout
6. Tables, filters, and drill-down
7. Forms and business behavior
8. Implementation workflow
9. Completion checks
10. AGENTS.md integration

## 1. Selected tools

| Area | Tool | Purpose |
| --- | --- | --- |
| UI implementation | React + TypeScript | Components and data types |
| Core UI | antd | Buttons, inputs, selects, tables, dialogs, drawers, tabs, status |
| Business components | @ant-design/pro-components | ProLayout, PageContainer, ProTable, ProForm, ProDescriptions |
| Icons | @ant-design/icons | One consistent icon family |
| Dates | dayjs | Date values according to installed component APIs |
| API assistance | Official skill from ant-design/ant-design-cli | Version-specific props, tokens, and examples |
| Layout assistance | ui-ux-pro-max | Business layout, density, readability, and UX recommendations |
| Review | web-design-guidelines | Accessibility, focus, forms, usability, and responsiveness |

Do not introduce shadcn/ui, Material UI, Bootstrap, or another UI kit into new screens. In an existing application using another kit, migrate only the authorized scope.

ProComponents is a component library; Ant Design Pro is a complete application scaffold with templates. Prepare Pro separately as a runnable reference when full ecosystem setup is requested. Adopt it as the production scaffold only when that architectural choice is in scope; see ANT_ECOSYSTEM.md.

## 2. One-time setup at the repository root

### Inspect before installing

1. Read AGENTS.md, package.json, and the lockfile; check Git and uncommitted changes.
2. Identify installed React, antd, ProComponents, and the package manager.
3. Preserve compatible versions; do not upgrade major versions merely for a UI change.
4. Check peerDependencies before adding ProComponents. Do not use --force or --legacy-peer-deps to suppress conflicts.

Choose a compatible release set rather than permanently forcing antd 5 or the newest versions. Inspect installed versions first. For a new project, inspect current official docs and package metadata:

```bash
npm view antd version engines peerDependencies
npm view @ant-design/pro-components version peerDependencies
npm view @ant-design/icons version peerDependencies
```

Select compatible stable releases, record the decision, and install explicit versions with the existing package manager. For an Ant Design Pro scaffold, start with its own package.json/lockfile instead of overwriting its release set. Check prerelease status; never silently adopt a beta or downgrade an existing major. Commit the lockfile.

Use [ecosystem setup](ANT_ECOSYSTEM.md) for optional packages and the separate Ant Design Pro reference application.

### Install this skill locally on Windows or another computer

Installing this personal skill in ChatGPT Work does not prove it is installed on a separate Windows computer. For a supplied skill ZIP, preserve the complete folder structure and place its top-level `ant-design-enterprise-ui-ux` folder under:

- Project scope: `<repository>/.agents/skills/`
- User scope: `~/.agents/skills/` (Windows: `%USERPROFILE%\.agents\skills\`)

Keep SKILL.md, agents metadata, assets, and references together. Verify the host recognizes the exact frontmatter name. If its skill list is stale, use its discovery/refresh mechanism; an agent can also explicitly read the local SKILL.md and its references. Do not assume a cloud Linux path exists on Windows. These files provide instructions; application dependencies and supporting skills still require setup below.

### Install supporting skills for Codex

Run at the target repository root when setup is authorized:

```bash
# Official Ant Design API CLI
npm install -g @ant-design/cli

# Official Ant Design agent skill
npx skills add ant-design/ant-design-cli --agent codex

# Layout and UX skill
npm install -g ui-ux-pro-max-cli
uipro init --ai codex

# Interface review skill
npx skills add vercel-labs/agent-skills --skill web-design-guidelines --agent codex
```

UI UX Pro Max search scripts require Python 3. Read the installed skill for actual script paths and usage. Verify the resulting SKILL.md files and availability in the agent; installer success alone does not prove a skill was loaded. Follow the host's discovery or refresh mechanism if required.

These commands target a repository/Codex environment; they do not install plugins into every ChatGPT session. Report missing capabilities. Do not run installers repeatedly or install supporting tools outside the authorized setup scope.

## 3. Supporting-skill workflow

### Before design

- Read this rule and the installed UI UX Pro Max skill.
- Identify the user, task, filters, visible data, actions, and drill-down requirements.
- For new layouts or substantial redesigns, use its documented workflow with constraints: Ant Design, enterprise application, dense business data, desktop-first, and the project's UI language.
- Translate recommendations into Ant Design components/tokens. Reject suggestions that change the established kit/theme or introduce landing-page styling into operational screens.
- For small label/spacing fixes, reuse existing tokens instead of generating a new design system.

### During implementation

- Read the official Ant Design skill and use its CLI instructions for the installed version.
- Look up unfamiliar props/tokens before coding; do not copy APIs from a different major version.
- Consult official ProComponents documentation for its APIs; the antd CLI does not replace those docs.
- Reuse project wrappers before adding components.

### After implementation

- Read and apply web-design-guidelines to changed files.
- Fix relevant label, keyboard, focus, validation, responsive, and UI-state issues.
- Inspect the running interface when browser tooling is available. Clearly distinguish code review from visual verification.
- Never claim skill usage or checks that did not actually occur.

## 4. Component selection

| Need | Default component | Selection rule |
| --- | --- | --- |
| New admin shell | ProLayout + PageContainer | Sidebar, heading, breadcrumbs; preserve router |
| Existing admin shell | Existing layout | Avoid nested application shells |
| Searchable business list | ProTable | Filters, columns, toolbar, pagination; adapt existing APIs |
| Simple or specialized report table | Table | Prefer when ProTable adds unnecessary complexity |
| Multi-field report filters | QueryFilter | Maintain one owner of filter state |
| Long business form | ProForm and ProForm fields | Apply business validation |
| Small form or cell edit | Form + Input/InputNumber/Select | Do not wrap every form in ProForm |
| Short create/edit flow | ModalForm | Use only with sufficient readable space |
| Edit alongside a list | DrawerForm | Preserve list context |
| Quick document inspection | Drawer + Descriptions/ProDescriptions | Keep users in the list |
| Complex detail | Dedicated page + Tabs | Shareable route and back navigation |
| Report date/range | DatePicker/RangePicker | Label the actual business date type |
| Large customer/Part/SO selector | Select with remote search | Debounce, loading, API pagination where needed |
| Status | Tag/Badge | Include text; do not rely on color alone |
| Approval progress/history | Steps + Timeline | Progress and history respectively |
| Useful KPI summary | Statistic in Card | Keep compact and purposeful |
| Loading/empty/error | Spin/Skeleton, Empty, Alert/Result | Offer retry when appropriate |
| Bulk action | rowSelection + toolbar | Show selection count and action scope |

Do not recreate available selects, date pickers, dialogs, or tables. Select analytical components with ANT_ECOSYSTEM.md: ProTable for operational lists, S2 for pivots, Charts/G2 for statistical visualizations, X for AI interaction, G6 for relationships, and X6 for diagram editing. Reuse a suitable existing visualization tool before adding dependencies.

## 5. Theme and layout

- Centralize theme and locale in an application-level ConfigProvider.
- Use Ant Design App for context-aware feedback APIs where appropriate; preserve correct existing integration.
- Use theme.token, theme.components, and theme.useToken(). Avoid scattered overrides of internal .ant-* structures.
- If no theme exists, proposed project defaults are primary #1677ff, 14px base text, 6px radius, #f5f5f5 content background, and white tables. Customize centrally.
- Use a 4/8/12/16/24/32px spacing scale and approximately 16–24px content padding for business screens.
- Prefer small tables for dense reports and default-size inputs for usability.
- Use @ant-design/icons; give icon-only actions accessible names and suitable tooltips.
- Order content as heading/actions, filters, necessary summaries, then data.
- Avoid decorative banners, excessive gradients, and oversized KPI cards.

## 6. Tables, filters, and drill-down

- Use server-side pagination/filtering/sorting for large datasets. Pagination controls alone do not establish server-side behavior.
- Adapt ProTable request parameters, sort, and filter to existing APIs; return data, total, and success in the expected shape. Do not change API contracts merely for component convenience.
- Treat total as the filtered record count. Obtain aggregate amounts/quantities for the entire filtered scope separately from current-page totals, and label the scope accurately.
- Use stable business IDs as rowKey, never array indexes.
- Right-align numbers and use tabular numerals. Show currency and units; do not assume every quantity is kg.
- Distinguish zero, null, and unavailable data. Preserve precision and calculations.
- Use explicit column widths, fixed identifier columns, sticky headers when useful, and intentional horizontal scrolling; do not shrink text to fit every column.
- Provide Apply/Reset for multi-field filters and debounce quick search. Reset page to 1 after changing filters.
- Make customer/Part/SO options reflect the current data/filter scope when supported by the API. Do not fake dependent filtering without backend support.
- Preserve filters/sort/page on detail navigation and return; use URL state where bookmarking/sharing is required.
- Open the correct Part/SO/Invoice detail level with the appropriate context; avoid nested modal stacks.
- Cancel or ignore obsolete requests when filters change quickly.

Ant Design supplies component presentation. Business requirements determine layout, data, and behavior. Correct component selection alone does not establish good UX.

## 7. Forms and business behavior

- Use clear labels in the project's UI language; mark required fields through actual validation rules.
- Do not substitute placeholders for labels. Place errors near fields and report failed submissions.
- Show saving state and prevent duplicate submission; report success only after API success.
- Handle unsaved changes on modal/drawer close according to project conventions.
- Confirm destructive irreversible actions when appropriate.
- Display actions according to actual permissions; enforce authorization server-side.
- Preserve calculations, API contracts, date semantics, and approval workflows outside authorized changes.

## 8. Implementation workflow

1. Inspect repository rules, dependency versions, and reusable components.
2. For substantial changes, briefly describe the proposed layout and components.
3. Use UI UX Pro Max when selecting a new layout; use the official Ant Design skill during implementation.
4. Implement with chosen components, centralized theme, and existing API adapters.
5. Review with Web Design Guidelines and check real behavior.
6. Run appropriate project typecheck/lint/build scripts and meaningful business checks for behavior changes.
7. Report changes, skills actually used, checks performed, and limitations.

## 9. Completion checks

- Verify filter/reset/sort/pagination, detail navigation, and return state.
- Verify loading/empty/error states, aggregate scope, and units.
- Check labels, keyboard interaction, visible focus, and textual status indicators.
- Inspect 1366px/1920px desktop widths when supported; check smaller supported screens for overlap and intentional table scrolling.
- Resolve relevant React key warnings, serious component warnings, and dependency conflicts.
- Preserve business behavior outside scope and avoid introducing a second UI kit.

## 10. AGENTS.md integration

Append without replacing existing project rules:

```md
For UI/UX, layout, form, table, dashboard, or report work:
- Read UI_UX_DESIGN_RULES.md at the repository root.
- Use Ant Design as the primary UI kit and ProComponents where appropriate.
- Install supporting skills once when setup is authorized, never for every edit.
- Read the official Ant Design skill before implementation; use UI UX Pro Max for new layouts or major redesigns.
- Review changes with web-design-guidelines.
- Preserve business logic, API contracts, and authorization outside scope.
- Report actual skill usage and checks; disclose missing tools.
```

## Official installation and API references

- Ant Design: https://ant.design/docs/react/introduce/
- Official skill/CLI: https://github.com/ant-design/ant-design-cli
- ProComponents: https://github.com/ant-design/pro-components
- ProComponents compatibility/migration: https://procomponents.ant.design/en-US/docs/api-changes/
- UI UX Pro Max: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Web Design Guidelines: https://github.com/vercel-labs/agent-skills
- Skill installer: https://github.com/vercel-labs/skills

This document provides setup instructions; it does not install any dependencies by itself.
