# Parallel Frontend V2 Migration

Use this workflow when the user authorizes a React/Ant Design V2 beside an existing HTML/JS + Tabler or other frontend. A cosmetic task alone does not authorize framework migration.

## 1. Inspect and define scope

- Check Git, pending work, remote changes, and project instructions before edits. Use an isolated branch/worktree when appropriate.
- Inventory the actual inventory/report features, DOM events, API adapters, authentication, permission checks, routes, exports, and calculations. Do not infer features merely from a UI kit name.
- Record request/response examples with sensitive values removed. Identify business dates, precision, rounding, units, and snapshot semantics.
- State the chosen integration: separate frontend folder/build and `/v2` route or another architecture-compatible route. Use Ant Design Pro as the scaffold only when it fits the authorized V2 architecture; otherwise keep the selected React toolchain.

## 2. Preserve the working frontend

- Keep legacy routes and build outputs available. Do not delete or rewrite the working frontend as a prerequisite.
- Share existing backend/API contracts and authorization; do not create a second production database/backend just for V2.
- Separate CSS/build entry points so Ant resets and Tabler styles do not affect each other. Do not let React and legacy JS control the same DOM subtree.
- Configure route fallback, static asset base paths, deployment packaging, and same-origin authentication correctly. Keep credentials out of browser code.
- Extract reusable pure calculations and adapters when possible. Preserve behavior; avoid rewriting formulas for stylistic reasons.
- Ensure each write action is submitted by one frontend only. Preserve backend idempotency/concurrency behavior; never shadow-send production writes from both versions.

## 3. Migrate a complete feature slice

- Start with inventory: filters → period summaries → data table → transaction detail, including actual export/actions.
- Keep theme and supported screen widths. Use core Ant components first and optional analytical libraries only for real needs.
- Maintain one owner of filter state and preserve back navigation and shareable context.
- Use existing server pagination/filter/sort semantics. Do not change nulls, date basis, totals, or authorization to match a component example.

## 4. Compare behavior

- Compare legacy and V2 using the same data snapshot and filters; live refresh differences must not be mistaken for migration defects.
- Check record counts, aggregate totals, representative details, period boundaries, backdated/future transactions, units/currency, null/zero, negative values, and export scope where applicable.
- Check permissions, loading/empty/error, stale requests, filter/reset/sort/page, drill-down/return, and save feedback where applicable.
- Run the relevant build/type/lint checks and inspect the actual UI. A successful build alone is insufficient.
- Maintain a concise feature parity matrix: legacy behavior, V2 behavior, validation evidence, and unresolved gaps.

## 5. Review and cutover

- Deliver the V2 review route, comparison results, limitations, and rollback procedure.
- Keep default-route cutover and production deployment within the user's authorized release scope. For a review-only task, finish the reviewable V2 and retain the default legacy route.
- Do not add a new approval pause when the user already authorized release; complete checks and proceed within that scope.
- Change the default route only after applicable acceptance criteria pass. Preserve a tested way to return to legacy; remove legacy assets only in an explicitly scoped cleanup.
