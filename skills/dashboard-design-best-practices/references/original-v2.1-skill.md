---
name: dashboard-design-best-practices
description: "Design and build insight-driven, visually polished enterprise reports and dashboards; choose a business-appropriate grid, typography, color, chart, financial matrix, and linked drill-down views; make a real visual prototype and test the user journey instead of producing text-heavy walkthroughs. Use for Power BI, React/shadcn, Ant Design, BI reports, executive/finance/sales/inventory/HR/operations analytics, and dashboard redesign reviews."
---

# Dashboard Design Best Practices — v2.1 (Decision-first × Visual-first × Evidence-led)

## Primary mission
**Produce the thing the user requested, not a long explanation about how to produce it.**
If the user asks for a dashboard/prototype, deliver a *real visual artifact* (working HTML/React or target BI format when supported), tested screenshots, and a short walkthrough. A Markdown specification or text-heavy set of views does **not** satisfy a prototype request. If tools/environment cannot render, explicitly state that limitation and don't claim visual QA.

Deliver an interface that lets the intended audience move:
**Decision → Signal → Drivers → Breakdown → Evidence → Next action**.
Each view must earn its place through a distinct decision or analytical question; this is a navigation model, **not** a mandated six-page layout.

## Before UI: the 3-axis decision contract (MANDATORY)

Don't accept "Strategic / Operational / Analytical" as one mutually exclusive list. Following Eckerson, distinguish decision **level** (`strategic | tactical | operational`) from **purpose** (`monitor | diagnose | explore | act`) and **domain** (one of nine enterprise report archetypes or custom). `Analytical` is a purpose, *not* a decision level. Dashboards may span levels; choose one primary job and make secondary journeys contextual. See `references/decision-first-classification.md` and `references/decision-routing-engine.md`.

**Always create an internal design decision record before building:** `Audience → business decision → decision level × primary intent × domain → known data & latency → primary evidence → interaction/depth → constraints & unknowns → chosen vs rejected composition`. This is an **expert recommendation**, not permission to assume data contracts or just obey a requested UI framework. Research and challenge weak choices; then deliver a working artifact when one is asked for.

## Non-negotiable gates (P0)
1. **Decision fit:** Classify level × intent × domain; name user, primary decision, cadence and one success test. If label and task conflict, task/evidence wins. Never select a dashboard template only from its industry or screenshot.
2. **Business truth:** Before drawing, specify KPI contract (`formula, grain, as-of/period, unit/currency, sign, filter scope, comparison, source and quality`). Mark `VERIFIED / DEMO / UNCONFIRMED`. Never invent real findings or claim synthetic transactions are ERP evidence.
3. **Visual-first:** For a prototype, every analytical view has a meaningful primary visual (trend, ranked comparison, signed bridge, financial matrix, distribution, issue queue, transaction table, etc.) answering a named question. Text is *interpretation of visual evidence*, not a substitute for it. For financial reconciliations, an accurate matrix can rightly be the primary visual.
4. **No text-wall:** In the first viewport, provide at least one obvious analytical anchor appropriate to the user's task; avoid stacked narrative cards, duplicated summaries, 4 identical KPI tiles, and pages composed mainly of paragraphs. Keep decision copy short and adjacent to its evidence; put methodology in disclosure/help.
5. **Connected drill:** Each navigation/drill visibly changes the analysis context and preserves applicable date, unit, company and scope. Provide breadcrumb/back and selected-context labels. Do not wire a button to a placeholder action.
6. **Not just a theme swap:** When asked for improvement, compare *actual view composition*, not merely typography/colors/framework. Retain known-good parts; change what is failing and show side-by-side screenshots when available.
7. **Report-aware design:** Choose the experience deliberately: `Financial statement / Executive overview / Diagnostic analytics / Operational exception queue / Analytics app`. Different roles may need different landing views. Never assume all reports are cards + two charts.
8. **Color semantics:** Separate interface palette from analytical encoding; Actual/Plan/Forecast are distinguishable with style/labels, `favorable` vs `unfavorable` based on business impact, not plus/minus. Light default for reading-heavy finance unless requirements demand otherwise. Check contrast and export readability.
9. **Chart credibility:** Use a chart because the business question requires it. Explain its axis, value, period, sign and comparison. Waterfall must tie exactly; balance snapshots must not be summed across months. Show precise values and table fallback where necessary.
10. **Visible validation:** Render and inspect desktop target (typically 1366×768) and mobile if relevant; test navigation/filter/drill/empty/reset and core calculations. If this cannot be tested, report *untested*, never *passed*.
11. **User judgment beats internal score:** Skill checklists are a baseline. If a user finds the outcome unattractive or awkward, treat that as a defect to investigate, not an opportunity to recite best practices.

## Execution sequence (do, then explain)

**Step 1 — Classify decision before the report template.** Read `references/decision-first-classification.md` and `references/decision-routing-engine.md`. Define level × intent × domain, one main audience/task and data evidence limit. State one recommended approach, one rejected alternative and reason. Then choose one `references/report-templates/INDEX.md` business blueprint; screenshots are references, not layout instructions.

**Step 2 — Map evidence & task journey.** Use `references/insight-navigation-and-drill.md` and `references/decision-routing-test-cases.md` to write a compact map: `View | Question | Primary visual | Click / filter | Next context | What cannot be concluded`. Do not create extra pages to hit a target number.

**Step 3 — Select structure and visual system.** Choose the grid (canvas/table width, left/right/top/hidden filter where appropriate), design density, palette, semantic chart colors, charts and UI components. Load only needed documents from `references/`. Start with a content-first aesthetic, but don't confuse shadcn/ui with a design guarantee. Prefer project stack; avoid a wholesale rewrite without reason.

**Step 4 — Build the visual artifact.** Implement view(s), real data transformations or clearly marked demo data, responsive layout and working cross-view interactions. For prototype tests, synthesize a small *internally consistent* scenario. Do not hide absence of evidence behind fabricated 'insights'.

**Step 5 — Run scenario & outcome gates.** Test at least 2 intended user tasks from `references/decision-routing-test-cases.md` and use `references/visual-first-acceptance.md`: render screenshots, inspect first fold, verify multiple view types, keyboard/focus, mobile, drill paths, chart arithmetic and numeric reconciliation; fix visible defects and rerender.

**Step 6 — Explain the user journey briefly.** Show the real visual first, then a concise per-view walkthrough: what the viewer notices, click → consequence, depth reached, and any data/logic limitations. Additional documentation can be in a separate `.md` file, never the only user-facing result.

## Output contract by user intent

- **'Prototype / draw / build'** → runnable artifact + screenshot(s) + evidence of tested interactions + at most a short walkthrough; **do not reply with only concept/Markdown**.
- **'Review / critique'** → point to concrete visual defects + prioritized corrections + what to preserve; show visual comparison when tools allow.
- **'Design strategy only'** → concise blueprint, alternatives and rationale; do not generate unrequested implementation.
- **'Real financial report'** → require verified source/mappings for numeric claims; no invented GL reconciliation.

## Load-on-demand references

- Dashboard classification/decision engine: `references/decision-first-classification.md`, `references/decision-routing-engine.md`, `assets/dashboard-routing-rules.json`
- Scenario and routing tests: `references/decision-routing-test-cases.md`
- Insight journey: `references/insight-navigation-and-drill.md`
- Anti text-wall & visual QA: `references/visual-first-acceptance.md`
- UX layout/patterns: `references/layout-patterns.md`, `references/visual-composition-grid.md`, `references/storytelling-and-ux.md`
- Color system: `references/color-intelligence.md`, `assets/color-palette-matrix.json`
- Chart selection & finance: `references/chart-recipes-enterprise.md`, `references/chart-selection.md`, `references/financial-matrix-patterns.md`
- UI framework: `references/framework-and-component-selection.md`, `references/enterprise-ui-design-system.md`
- Report archetypes: `references/report-templates/INDEX.md` + `01–09` templates
- Quality: `references/qa-scorecard.md`, `references/visual-first-acceptance.md`
- WCR case: `examples/wcr-insight-journey.md` and `assets/wcr-insight-storyboard.png` (illustration only)
- Standards & limits: `references/sources.md`; old lessons `references/wcr-v1-to-v4-lessons.md`

## Hard failures

`FAIL` if: (0) dashboards classified only by industry or "strategic/operational/analytical" as an exclusive list, or visuals chosen before decision/user/data; (a) user asked for prototype and received only text; (b) multiple 'views' change only headings and prose; (c) charts lack a question or meaningful data; (d) drill is fake or loses time/company context without explaining it; (e) narrative asserts a root cause unsupported by source; (f) mathematical identities do not tie; (g) unreadable first fold or uninspected deliverable is advertised as validated.
