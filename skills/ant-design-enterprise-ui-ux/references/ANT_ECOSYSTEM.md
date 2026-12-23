# Ant Ecosystem: Selection, Setup, and Integration

## Contents

1. Selection matrix
2. Dependency and installation procedure
3. Ant Design Pro reference application
4. Charts and G2
5. S2 analytical tables
6. Ant Design X reporting assistant
7. G6 and X6
8. Shared integration and acceptance
9. GPT-Vis integration
10. Official sources

## 1. Selection matrix

| User task | Selected tool | Boundary |
| --- | --- | --- |
| Business forms, filters, document lists | antd + ProComponents | Presentation and interaction; existing backend owns business rules |
| Application shell and example pages | Ant Design Pro | Full scaffold/templates, not an npm component imported into a page |
| Standard statistical React charts | Ant Design Charts | Chart rendering; API supplies correctly scoped data |
| Custom visualization grammar | G2 | Lower-level chart engine; requires lifecycle integration |
| Month × warehouse × product-class cross-analysis | S2 | Analytical/pivot table, not a replacement for every CRUD grid |
| Natural-language reporting sidebar | Ant Design X | AI interaction UI; backend supplies models, tools, authorization, data |
| AI-generated visualizations from analytical questions | GPT-Vis | Renderer and chart-visualization agent skill; backend supplies verified data |
| Customer/order/Part relationship exploration | G6 | Graph analysis and visualization |
| Editable workflow/architecture canvas | X6 | Node/edge editing; backend must validate and execute workflows |

Select from the actual task, not ecosystem membership. For business applications, start with antd/ProComponents and Pro examples; add S2 for cross-tab analysis, Charts for useful visualizations, and X for requested AI interaction. Consider L7 only for actual geographic reporting; do not install maps for ordinary inventory tables.

## 2. Dependency and installation procedure

1. Inspect package.json, lockfile, React/antd versions, build tooling, supported browsers, and current visualization dependencies.
2. For each selected package, read official docs and check published version, engines, peerDependencies, and API changes. Pin a compatible release set rather than independently taking every latest package.
3. Keep reference-app dependencies separate from production-app dependencies. Do not suppress peer conflicts.
4. Use the project's existing npm/pnpm/yarn workflow and retain the lockfile. The npm commands below identify the packages; replace with the selected explicit versions when implementing.
5. Install only the lines required by the approved feature. Record actual versions and rationale in project documentation.

```bash
# Check selected-package metadata before installing, for example:
npm view @ant-design/charts version engines peerDependencies
npm view @antv/s2 version engines peerDependencies
npm view @antv/s2-react version peerDependencies
npm view @ant-design/x version peerDependencies

# Standard React charts
npm install @ant-design/charts

# Direct chart grammar: alternative to the Charts wrapper
npm install @antv/g2

# Framework-independent pivot engine
npm install @antv/s2

# Optional React adapter: verify compatibility with selected core release
npm install @antv/s2-react

# AI interaction components
npm install @ant-design/x

# Optional AI stream helpers and streaming Markdown renderer
npm install @ant-design/x-sdk @ant-design/x-markdown

# Relationship graph OR editable diagram, selected independently
npm install @antv/g6
npm install @antv/x6
```

These are application packages, not automatically installed agent skills. Keep the supporting skill workflow in UI_UX_DESIGN_RULES.md. If a current official package exposes its own agent skill (for example Ant Design X), inspect its actual installation docs and SKILL.md before adding it; do not infer skill availability from an npm package installation.

## 3. Ant Design Pro reference application

For full ecosystem setup, clone/install the full template separately so the agent can inspect and run real examples:

```bash
git clone --depth=1 https://github.com/ant-design/ant-design-pro.git ant-design-pro-reference
cd ant-design-pro-reference
npm install
npm start
```

- Choose a sibling reference directory or another project-approved location. Never clone over the existing application. If a copy exists, inspect its status before updating.
- Read its README, package.json, lockfile, Node requirements, and actual scripts before running. Follow its own package-manager instructions when they differ from the example.
- Record its commit SHA with `git rev-parse HEAD`. Inspect dashboard analysis/monitor, table list, basic/advanced forms, profiles, result/error pages, and AI assistant when present in that release.
- Keep the full examples. Do not run `npm run simple` on the reference app: that removes examples the user wants to retain.
- Reference actual page/source paths and explain which patterns were adopted. Retain relevant license notices when copying code.
- Adapt examples to the existing theme/API and remove sample data from production pages. Never import template mocks, demo login, or permissive sample access rules into production.
- For a new application, Ant Design Pro may become its scaffold when its Umi/build/deployment model fits the requirements. Otherwise use the existing React toolchain with ProComponents and borrow patterns.
- Do not copy Umi configuration/routes/hooks into a non-Umi app without adaptation. Never replace a project's framework just to reproduce a template.
- Report whether the reference was inspected as source, installed, or actually run. If installation/network access fails, document that limit and use the available official preview/docs; do not claim a runnable copy exists.

## 4. Charts and G2

Prefer Ant Design Charts for standard React visualizations. Use G2 directly when custom marks, scales, transforms, or compositions are actually needed.

- Choose line for temporal trends, bar/column for category comparison, stacked bars for composition, and waterfall for additive movements when appropriate. Avoid 3D decoration and excessive pie slices.
- Define metric, grain, period, timezone, units, currency, and filter scope before mapping data to marks.
- For large raw datasets, request aggregate series from the backend; do not fetch millions of transactions into the browser.
- Preserve negative values and returns. Use meaningful zero baselines for bars; disclose axis truncation where relevant.
- Keep series colors semantic and consistent across pages. Provide labels/tooltips with correct units and a table alternative.
- Chart selection should use the same filter state and drill-down contract as the table, not maintain a conflicting data scope.
- Handle loading/empty/error, hidden tabs, responsive resizing, updates, and lifecycle teardown according to the installed API.
- Compare chart sums and points against source aggregates. Verify no duplicated buckets, misleading date order, or missing categories.

## 5. S2 analytical tables

Use S2 for pivot/cross-tab analysis where users need row and column dimensions, measures, hierarchies, subtotals, and totals. Keep ProTable for operational records, selections, and per-record actions.

Example business specification (conceptual, not a version-specific API):

```text
Rows: ProductClass → Part
Columns: Warehouse → Month
Measures: OpeningQty, ReceiptQty, IssueQty, ClosingQty
Context: Company, date basis, unit of measure, currency, filter scope
Drill-down: selected Part + Warehouse + Month → transaction list
```

- Opening and closing balances are snapshots, not additive across time. Do not sum monthly closing balances into an annual total. Rates, averages, distinct counts, and mixed currencies/UOM need explicit aggregation rules.
- Decide whether server or S2 aggregates. Supply the correct grain and prevent double aggregation of precomputed totals.
- Map dimensions/measures/metadata using the installed S2 API. Do not guess props or mix S2 core/React wrapper releases.
- Bound fetched dimensions and cross-product size. Canvas virtualization improves rendering, not network volume or correctness.
- Set up container dimensions, resize handling, loading state, instance update/disposal, and hidden-tab behavior.
- Preserve full pivot context when opening transaction details and returning.
- Test null/zero, negative balances, rounding, missing combinations, hierarchy totals, and exports against a known sample.
- Canvas does not automatically provide accessible cells. Offer a readable DOM table/summary or export path and inspect keyboard access.
- Clearly label export scope: visible cells, complete filtered pivot, or underlying transactions. Preserve units, dimension keys, number precision, and total semantics.

## 6. Ant Design X reporting assistant

Use X only for requested conversational AI experiences, such as a sidebar asking for slow-moving inventory. Select documented components for conversation history, message bubbles, input, prompts, and progress in the installed release.

- Separate `@ant-design/x` UI, optional `x-sdk` stream helpers, and `x-markdown` rendering. Do not install every X package by default.
- Send requests to the application's backend. Never put provider API keys in frontend code.
- Represent intent as validated structured filters/metrics or approved tool calls. Do not execute arbitrary model-generated SQL from the browser.
- Enforce company/role/data permissions server-side for every request, including downloads and drill-down.
- Return query context, date basis, data refresh time, sources, units, and uncertainty with the answer. Distinguish proposed filters from applied filters.
- Use a preview/apply interaction when a suggestion substantially changes report context. Keep ordinary GUI filters available.
- Handle sending/streaming/completed/error/canceled states; abort obsolete streams and avoid duplicate submissions or retries of write actions.
- Treat model-generated Markdown/links/cards as untrusted output. Use appropriate sanitization and validate any executable action payload.
- Verify streamed partial output, cancellation, recovery, authorization failures, and source-grounded numbers. Installing X does not create a functioning AI backend.

## 7. G6 and X6

Use G6 for relationship exploration, clustering, and graph layout. Use X6 when users must draw/edit nodes, edges, ports, and connections.

- Define stable node/edge IDs, domain types, labels, and permissions. Preserve business IDs during serialization.
- Filter or progressively load large graphs rather than displaying everything at once.
- Validate saved graph schema and version. Verify reload fidelity and migrations for persisted diagrams.
- For workflow editors, validate start/end structure, branch/join rules, reachable nodes, cycles where forbidden, required settings, and participant permissions according to the existing workflow contract.
- Use existing workflow backend schemas, audit, and concurrency rules. X6 draws connections; it does not execute approvals, enforce join semantics, or certify BPMN compliance.
- Test selection, editing, pan/zoom, resize, save/reload, keyboard alternatives, and undo/redo if the feature implements them. Install optional graph plugins only when needed.

## 8. Shared integration and acceptance

- Use thin project wrappers such as ReportChart, AnalyticalPivot, ReportingAssistant, and WorkflowCanvas to centralize theme, empty/error states, and lifecycle handling when reuse warrants them.
- Route-load heavy optional features. Measure production bundle output before/after; do not claim a library is lightweight based on marketing alone.
- Use one owner for filter state, units, permission context, and query status across cards, tables, pivots, and charts.
- For imperative engines, mount once per container, update intentionally, remove listeners/observers, and destroy instances on unmount. Test React remount behavior and avoid duplicate canvases.
- Inspect theme/locale propagation: Ant tokens do not automatically style every AntV visualization.
- Review realistic data, loading/errors, resize and navigation, accessibility alternatives, correct totals, and authorized exports. Record which checks were actually run.

## 9. GPT-Vis integration

Read [GPT_VIS.md](GPT_VIS.md) for package and agent-skill installation, runtime integration, data validation, and verification. Use GPT-Vis for dynamic AI visualizations and keep Charts/G2 for predefined or deeply customized charts. Combine it with Ant Design X when the application needs conversation UI.

## 10. Official sources

Recheck the installed release's docs before coding:

- Ant Design Pro template and examples: https://github.com/ant-design/ant-design-pro
- Pro preview: https://preview.pro.ant.design/
- ProComponents: https://procomponents.ant.design/
- Ant Design Charts: https://charts.ant.design/ and https://github.com/ant-design/ant-design-charts
- G2: https://g2.antv.antgroup.com/ and https://github.com/antvis/G2
- S2: https://s2.antv.antgroup.com/ and https://github.com/antvis/S2
- Ant Design X: https://x.ant.design/ and https://github.com/ant-design/x
- G6: https://g6.antv.antgroup.com/ and https://github.com/antvis/G6
- X6: https://x6.antv.antgroup.com/ and https://github.com/antvis/X6
- GPT-Vis: https://gpt-vis.antv.vision/ and https://github.com/antvis/GPT-Vis
- Ecosystem directory: https://antv.antgroup.com/en/
