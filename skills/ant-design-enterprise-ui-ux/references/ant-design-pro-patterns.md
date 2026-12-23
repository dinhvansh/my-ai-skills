# Ant Design Pro pattern map

This map points to the installed official Ant Design Pro reference at `./ant-design-pro-reference`. Paths below were checked against the installed revision (`24de7e3`, package version `6.0.3`). Read the example source before adapting it; do not copy a whole page or migrate an existing app to Umi solely because the example uses Umi.

| Business requirement | Recommended reference | Major components | Implementation notes |
|---|---|---|---|
| Enterprise application shell | `src/app.tsx` (runtime `layout` export) | `ProLayout`, runtime layout config, menu/footer/right content | Reuse the shell pattern only when the target does not already have one. Preserve the existing router and auth boundary. |
| Data reporting and listings | `src/pages/table-list/index.tsx` | `ProTable`, `ProDescriptions`, toolbar actions, request function | The `request` callback and `columns` show server-backed listing conventions. Keep filtered totals separate from page rows. |
| Advanced search and filters | `src/pages/table-list/index.tsx` and `src/pages/form/advanced-form/index.tsx` | ProTable search area, `ProForm`, `ProFormSelect`, `ProFormDateRangePicker` | Use one filter owner. Map field names to the existing API instead of changing the contract. |
| Business forms | `src/pages/form/basic-form/index.tsx` | `ProForm`, `ProFormText`, `ProFormSelect`, date and dependency fields | Preserve project validation and locale. Use this for longer forms; use ordinary `Form` for small forms. |
| KPI cards and summary | `src/pages/dashboard/analysis/index.tsx`, `src/pages/dashboard/analysis/components/IntroduceRow.tsx`, and `node_modules/@ant-design/pro-components/es/card/ProCard.d.ts` | `PageContainer`, `GridContent`, `ChartCard`, `Statistic`, `StatisticCard`, `ProCard` | Keep KPI cards compact and evidence-backed. Do not copy mock data or chart colors into a production report. |
| Record details | `src/pages/table-list/index.tsx` | `ProDescriptions`, `Drawer`, `Modal`, table row action | The table-list page demonstrates opening a detail view without leaving the list. Keep stable IDs and preserve filter/page context. |
| Create/edit workflows | `src/pages/table-list/components/CreateForm.tsx` and `src/pages/table-list/components/UpdateForm.tsx` | `ModalForm`, `ProForm*`, `StepsForm` | Adapt only when the target actually writes data. Keep server authorization and prevent duplicate submission. `DrawerForm` is available from `node_modules/@ant-design/pro-components/es/form/layouts/DrawerForm/index.d.ts` when a side-panel edit is more appropriate. |
| Multi-step business processes | `src/pages/form/step-form/index.tsx` and `src/pages/table-list/components/UpdateForm.tsx` | `StepsForm`, `StepForm`, `ProForm*` | Keep each step independently validated and preserve the existing submit semantics. |
| Authentication and access | `src/pages/user/login/index.tsx`, `src/access.ts`, `config/routes.ts`, and `src/pages/exception/403/index.tsx` | `LoginForm`, `ProFormText.Password`, access function, route `access`, 403 result | Treat these as UI patterns only. Keep the target application's real session and server-side authorization; hiding a menu is not authorization. |
| Responsive navigation | `src/app.tsx` and `config/routes.ts` | `ProLayout`, route metadata, responsive menu settings | Preserve current navigation when integrating into an established app. Test collapsed/sidebar behavior at supported widths. |

## Version note

The installed reference currently declares React `^19.2.7`, antd `^6.6.0`, `@ant-design/pro-components` `^3.1.14-2`, `@ant-design/icons` `^6.3.2`, and `@umijs/max` `^4.7.3`. A target application may use different versions. Compare peer dependencies before reusing an API; do not force an upgrade or downgrade just to match the reference.

## Reference inventory

The template preserves the example families under `src/pages`: `dashboard` (analysis, monitor, workplace), `list` (basic, card, search, table), `form` (basic, advanced, step), `profile`, `account`, `user` (login/register), `result`, `exception`, `admin`, and `chatbot`, plus `src/mock`, `src/components`, and route/layout configuration. The installed project built successfully with `npm run build` after `npm ci --ignore-scripts`.
