---
name: dashboard-design-best-practices
description: Design decision-first enterprise dashboards and analytical reports, choose valid KPIs and evidence, build visual prototypes with meaningful drill-down, and verify data and usability.
---
# Dashboard Design Best Practices — recovered v2.1 core + v2.2 KPI supplement
Read [references/original-v2.1-skill.md](references/original-v2.1-skill.md), [references/enterprise-kpi-dictionary.md](references/enterprise-kpi-dictionary.md) and [references/kpi-guide-vi.md](references/kpi-guide-vi.md). Original template library, assets and specialist references cited inside these archived materials are not recovered. Do not treat missing resources as loaded; apply the following self-contained fallback.

## Decision contract
Classify audience and decision level (strategic/tactical/operational), purpose (monitor/diagnose/explore/act), business domain, cadence, latency and primary decision. Record chosen vs rejected composition and evidence needed. Do not force a fixed number of pages, KPI cards or chart types.

## KPI intelligence
Recommend 3–7 relevant candidate KPIs, then validate owner-approved formula, grain, as-of/period, units/currency/sign, filter scope, comparison, sources, data quality and aggregation behavior. Clearly mark VERIFIED / DEMO / UNCONFIRMED. Never invent actual results. Ratios recompute from totals; snapshots do not sum over time; DSO differs from overdue days; DIO differs from lot age; DPO differs from payable age; CCC differs from WCR days/revenue. Dictionary is reference-only until the business owner approves a metric contract.

## Composition
Decision → signal → drivers → breakdown → evidence → next action. Choose time-series for trends, ranked bars for comparisons, signed waterfall only for reconciled bridges, financial matrix for audit hierarchy, distributions for spread, detail tables and exception queues for operations. Use clear units, time bases, comparison, chart labels and restrained semantic colors. Avoid text walls, decorative charts, duplicated KPIs and unjustified drill.
Preserve scope, filters, date and units across drill-down; show back/breadcrumb and selected context. Do not create fake workflows or actions. Choose stack by project; respect source data, access controls and existing API contracts.

## QA and output
Prototype requests require runnable visual output, screenshots and tested interactions when supported; review requests need concrete defects and proposed fixes. Verify math against source, filters and totals, layout at target sizes, labels, contrast, keyboard and responsive behavior. State what is not tested. Provide concise executive insights grounded in evidence and explicit missing data. Never claim production readiness from a mock.
