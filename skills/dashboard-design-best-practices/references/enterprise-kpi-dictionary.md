# Enterprise KPI Dictionary — Từ điển chỉ số doanh nghiệp (v2.2)

> **REFERENCE ONLY — NOT APPROVED.** Đây là bộ ứng viên KPI có công thức tham khảo, không phải chuẩn bắt buộc. Mọi chỉ số phải có hợp đồng định nghĩa và được chủ dữ liệu/nghiệp vụ duyệt trước khi đưa số thực lên báo cáo.

**Phạm vi:** 88 chỉ số chuẩn hóa bằng ID; dùng chung giữa 9 nhóm báo cáo. Các KPI lặp lại (DSO, DIO, DPO, CCC, doanh thu...) dùng chung một `metric_id`.

## Cách sử dụng

1. Từ `decision level × intent × domain`, chọn 3–7 **KPI ứng viên** hỗ trợ nhiệm vụ (không nhồi tất cả).
2. Với mỗi ứng viên, kiểm tra dữ liệu và `reference_formula`, `measure_behavior`, phạm vi đơn vị/kỳ/as-of; lập hợp đồng và phân quyền.
3. Nếu chưa chốt công thức hoặc nguồn, hiển thị `CHƯA XÁC NHẬN`, không dùng số giả làm thực tế.
4. Tính lại chỉ số theo filter; ratio = tổng tử / tổng mẫu, số dư không cộng giữa các ngày.
5. Gắn KPI với chart phù hợp, driver, drill thực sự có dữ liệu, cảnh báo, và quyết định người xem.
6. Khi chủ nghiệp vụ duyệt, tạo phiên bản `ORG_APPROVED` trong semantic layer của **từng doanh nghiệp**, không sửa lặng lẽ công thức chung.

## Các chú ý xuyên báo cáo

- **DSO không phải số ngày quá hạn.** Nợ quá hạn dựa `due date`; DSO là tỷ lệ phải thu bình quân/doanh thu quy đổi ngày.
- **DIO khác tuổi tồn kho theo lot.** DIO dùng giá vốn; tuổi lot dùng dữ liệu nhập/layer.
- **DPO không phải tuổi nợ phải trả.** DPO quy đổi thời gian sử dụng tín dụng nhà cung cấp.
- **CCC = DIO + DSO − DPO**; **WCR days/CA** không phải CCC; `jours/CA` dùng mẫu số doanh thu và phải tách riêng.
- **WCR là số dư nhu cầu vốn**, không đồng nghĩa dòng tiền đã thu/chi; `BFR financier` chỉ có thể tính khi mapping công ty được phê duyệt.
- **COGS, gross/net, VAT, FX, missing, cancellations, rebates, UOM, as-of, fiscal period** cần được chốt trước khi gộp.
- **Phần trăm, biên lợi nhuận, tỷ số không cộng dồn/không lấy bình quân đơn giản**; snapshot chọn as-of, lưu lịch sử và không SUM giữa các tháng.
- **What-if/forecast** luôn đặt rõ nhãn mô phỏng/ước tính, giả định và mức độ bất định; không gọi là thực tế.

## Danh mục ứng viên theo nghiệp vụ

### 01 — Executive / Quản trị tổng quan

| Chỉ số (EN / VI) | Gợi ý công thức / phương pháp | Bẫy khi dùng |
|---|---|---|
| **Net revenue** — Doanh thu thuần (`net_revenue`) | Gross invoiced/recognized revenue - returns - discounts - other approved contra revenue | Confirm invoice vs recognized revenue, taxes, sales discounts and GL mapping. |
| **Revenue growth** — Tăng trưởng doanh thu (`revenue_growth`) | ([Net revenue] - [Comparable prior revenue]) / [Comparable prior revenue] × 100 | Same comparable period, currency and entity; protect zero baseline. |
| **Gross margin %** — Biên lợi nhuận gộp (`gross_margin_pct`) | [Gross profit] / [Net revenue] × 100 | Use ratio of totals, not average of product margins. |
| **EBITDA margin** — Biên EBITDA (`ebitda_margin`) | [Approved EBITDA] / [Net revenue] × 100 | Finance must approve EBITDA adjustments and chart of accounts. |
| **Operating cash flow** — Dòng tiền thuần từ hoạt động kinh doanh (`operating_cash_flow`) | Operating cash inflows - operating cash outflows, or approved indirect reconciliation | Follow approved cash-flow classification; not equivalent to WCR change. |
| **Operating working capital requirement** — Nhu cầu vốn lưu động hoạt động (`operating_wcr`) | [Eligible inventories] + [Eligible trade receivables] - [Eligible trade payables] + [Approved other operating components] | Inventory+AR-AP is a simplification; requires COA/currency/gross-net approval. |
| **Cash conversion cycle** — Chu kỳ chuyển đổi tiền mặt (CCC) (`ccc`) | [DIO] + [DSO] - [DPO] | All three methods/periods/scopes must be consistent; not WCR days/CA. |

**KPI phụ có thể cân nhắc:** Mức đạt kế hoạch (`budget_achievement`), Tỷ suất lợi nhuận trên vốn đầu tư (`roic`), Giá trị các ngoại lệ cần theo dõi (`risk_exposure_value`), Phải thu quá hạn (`ar_overdue_balance`).

### 02 — P&L / Báo cáo kết quả kinh doanh

| Chỉ số (EN / VI) | Gợi ý công thức / phương pháp | Bẫy khi dùng |
|---|---|---|
| **Net revenue** — Doanh thu thuần (`net_revenue`) | Gross invoiced/recognized revenue - returns - discounts - other approved contra revenue | Confirm invoice vs recognized revenue, taxes, sales discounts and GL mapping. |
| **Gross profit** — Lợi nhuận gộp (`gross_profit`) | [Net revenue] - [COGS] | COGS recognized on same period/scope as net revenue. |
| **Gross margin %** — Biên lợi nhuận gộp (`gross_margin_pct`) | [Gross profit] / [Net revenue] × 100 | Use ratio of totals, not average of product margins. |
| **EBITDA** — Lợi nhuận trước lãi vay thuế khấu hao (`ebitda`) | [EBIT] + depreciation + amortization under approved definition | Not a GAAP universal subtotal; company-specific adjustments. |
| **Net profit** — Lợi nhuận sau thuế (`net_profit`) | Recognized profit after tax on approved financial scope | Reconcile to financial statements and attribution. |
| **Actual vs Budget variance** — Chênh lệch thực tế so với kế hoạch (`budget_variance`) | [Actual] - [Budget] on a like-for-like approved measure | Favorable/unfavorable requires business sign rules, not numeric sign alone. |
| **Cost of goods sold** — Giá vốn hàng bán (`cogs`) | SUM(approved recognized COGS postings) | Different from cash purchase payments; define inventory costing. |

**KPI phụ có thể cân nhắc:** Biên EBITDA (`ebitda_margin`), Chi phí hoạt động (`operating_expense`), Lợi nhuận trước lãi vay và thuế (`ebit`), Biên lợi nhuận ròng (`net_profit_margin`), Lãi trên biến phí (`contribution_margin`).

### 03 — Sales / Doanh thu và khách hàng

| Chỉ số (EN / VI) | Gợi ý công thức / phương pháp | Bẫy khi dùng |
|---|---|---|
| **Net revenue** — Doanh thu thuần (`net_revenue`) | Gross invoiced/recognized revenue - returns - discounts - other approved contra revenue | Confirm invoice vs recognized revenue, taxes, sales discounts and GL mapping. |
| **Sales growth** — Tăng trưởng bán hàng (`sales_growth`) | ([Current comparable sales] - [Prior comparable sales]) / [Prior comparable sales] × 100 | Choose order/shipment/invoice/revenue basis first. |
| **Sales target attainment** — Mức hoàn thành mục tiêu bán hàng (`sales_target_attainment`) | [Actual sales measure] / [Approved sales target] × 100 | Matching channel, currency, entity and realization basis. |
| **Gross profit** — Lợi nhuận gộp (`gross_profit`) | [Net revenue] - [COGS] | COGS recognized on same period/scope as net revenue. |
| **Average selling price** — Giá bán bình quân (`average_selling_price`) | [Net invoiced sales value] / [Net invoiced units] | Only combine compatible units/SKU; returns and free goods. |
| **Order fulfillment rate** — Tỷ lệ đáp ứng đơn hàng (`order_fulfillment_rate`) | [Fulfilled eligible order lines] / [Eligible ordered lines] × 100 | Define full vs partial, cutoff, order line vs order. |
| **Customer retention** — Tỷ lệ giữ chân khách hàng (`customer_retention`) | [Customers from opening cohort active at end] / [Opening cohort customers] × 100 | Define customer activity period, cohorts and merged accounts. |

**KPI phụ có thể cân nhắc:** Tăng trưởng doanh thu (`revenue_growth`), Giá trị đơn đặt hàng (`sales_order_value`), Giá trị hàng đã giao (`shipped_sales_value`), Giá trị đơn hàng bình quân (`average_order_value`), Tỷ trọng doanh thu khách hàng lớn (`customer_concentration`), Tỷ lệ giao đúng hạn và đủ (`otif`).

### 04 — AR/AP / Công nợ

| Chỉ số (EN / VI) | Gợi ý công thức / phương pháp | Bẫy khi dùng |
|---|---|---|
| **Open accounts receivable** — Số dư phải thu khách hàng (`ar_open_balance`) | SUM(unsettled invoice residuals and approved AR components as-of cutoff) | Apply partial payments, credits/unapplied receipts, FX, as-of reconstruct. |
| **Overdue accounts receivable** — Phải thu quá hạn (`ar_overdue_balance`) | SUM(open AR amount where due date < aging date under policy) | Balance-as-of differs from aging-as-of; holiday/calendar rules. |
| **AR overdue ratio** — Tỷ lệ công nợ quá hạn (`ar_overdue_ratio`) | [Overdue AR amount] / [Eligible open AR amount] × 100 | Netting credits and negative AR requires approved denominator. |
| **Days sales outstanding** — Số ngày thu tiền bình quân (DSO) (`dso`) | [Average eligible trade AR] / [Comparable credit sales or approved gross sales] × Days | APQC gross-sales variant excludes unbilled AR; credit-sales variant differs; do not equate to overdue days. |
| **Open accounts payable** — Số dư phải trả nhà cung cấp (`ap_open_balance`) | SUM(unsettled vendor invoice residuals as-of cutoff) | Advances, credit memos, intercompany, tax and currency rules. |
| **Overdue accounts payable** — Phải trả quá hạn (`ap_overdue_balance`) | SUM(eligible open AP where due date < aging date) | Vendor terms and disputed invoices need separate flags. |
| **Days payable outstanding** — Số ngày thanh toán nhà cung cấp bình quân (DPO) (`dpo`) | [Average eligible trade AP] / [Comparable credit purchases or COGS proxy] × Days | APQC uses COGS proxy; purchase-basis variant differs; don't read DPO as overdue days. |

**KPI phụ có thể cân nhắc:** Tỷ lệ thực thu trên số đến hạn (`ar_collection_rate`), Chỉ số hiệu quả thu nợ (CEI) (`cei`), Tỷ lệ nợ xấu / xóa nợ (`bad_debt_ratio`), Phải thu đến hạn trong 30 ngày tới (`ar_due_30`), Phải trả đến hạn trong 30 ngày tới (`ap_due_30`).

### 05 — WCR / Dòng tiền

| Chỉ số (EN / VI) | Gợi ý công thức / phương pháp | Bẫy khi dùng |
|---|---|---|
| **Operating working capital requirement** — Nhu cầu vốn lưu động hoạt động (`operating_wcr`) | [Eligible inventories] + [Eligible trade receivables] - [Eligible trade payables] + [Approved other operating components] | Inventory+AR-AP is a simplification; requires COA/currency/gross-net approval. |
| **Change in operating WCR** — Biến động nhu cầu vốn lưu động (`wcr_change`) | [Operating WCR at end] - [Operating WCR at comparable start] | Explain AP inverse sign; stock-to-stock delta not cash-flow paid. |
| **Days inventory outstanding** — Số ngày tồn kho bình quân (DIO) (`dio`) | [Average inventory value] / [Comparable period COGS] × Days | DIO is not lot age nor stock coverage; cost basis; average snapshots. |
| **Days sales outstanding** — Số ngày thu tiền bình quân (DSO) (`dso`) | [Average eligible trade AR] / [Comparable credit sales or approved gross sales] × Days | APQC gross-sales variant excludes unbilled AR; credit-sales variant differs; do not equate to overdue days. |
| **Days payable outstanding** — Số ngày thanh toán nhà cung cấp bình quân (DPO) (`dpo`) | [Average eligible trade AP] / [Comparable credit purchases or COGS proxy] × Days | APQC uses COGS proxy; purchase-basis variant differs; don't read DPO as overdue days. |
| **Cash conversion cycle** — Chu kỳ chuyển đổi tiền mặt (CCC) (`ccc`) | [DIO] + [DSO] - [DPO] | All three methods/periods/scopes must be consistent; not WCR days/CA. |
| **Operating WCR days/sales** — Số ngày WCR theo doanh thu (`days_ca_wcr`) | [Operating WCR] / [Comparable revenue] × Days | May be negative; different from CCC. Accounting scope approved. |
| **Financial working capital requirement (BFR financier)** — Nhu cầu vốn lưu động tài chính (`financial_bfr`) | NOT UNIVERSAL — require company-approved account mapping and formula | Do not infer BFR financier as operating WCR or net debt. |

**KPI phụ có thể cân nhắc:** Dòng tiền thuần từ hoạt động kinh doanh (`operating_cash_flow`), Số ngày tồn kho theo doanh thu (`days_ca_inventory`), Số ngày phải thu theo doanh thu (`days_ca_ar`), Số ngày phải trả theo doanh thu (`days_ca_ap`), Số dư tiền và tương đương tiền (`cash_balance`), Dự báo số dư tiền cuối kỳ (`cash_forecast_closing`), Vòng quay hàng tồn kho (`inventory_turnover`).

### 06 — Inventory / Tồn kho

| Chỉ số (EN / VI) | Gợi ý công thức / phương pháp | Bẫy khi dùng |
|---|---|---|
| **Inventory value** — Giá trị hàng tồn kho (`inventory_value`) | SUM(valued on-hand eligible inventory at as-of date) | Costing standard/average/FIFO, ownership, in-transit, holds. |
| **Inventory turnover** — Vòng quay hàng tồn kho (`inventory_turnover`) | [Comparable COGS] / [Average inventory value] | APQC uses full year COGS / average month-end inventory; product mix. |
| **Days inventory outstanding** — Số ngày tồn kho bình quân (DIO) (`dio`) | [Average inventory value] / [Comparable period COGS] × Days | DIO is not lot age nor stock coverage; cost basis; average snapshots. |
| **Inventory aging value** — Giá trị tồn theo tuổi hàng (`inventory_aging_value`) | SUM(eligible stock value allocated to approved age buckets) | Age definition first receipt vs lot date vs FIFO layer; don't use DIO. |
| **Slow-moving inventory %** — Tỷ lệ giá trị hàng chậm luân chuyển (`slow_moving_stock_pct`) | [Inventory value of SKUs meeting approved slow rule] / [Eligible total inventory value] × 100 | Movement window, exclusions, seasonality, plan demand must be approved. |
| **Expiry risk inventory value** — Giá trị hàng có nguy cơ hết hạn (`expiry_risk_value`) | SUM(eligible stock value in defined expiry risk window) | FEFO, lot status, shelf-life policy and days-to-expiry. |
| **Stockout rate** — Tỷ lệ thiếu hàng (`stockout_rate`) | [Eligible SKU-location-days with unavailable stock] / [Eligible SKU-location-days] × 100 | This is one variant; order-line based variant is different. SKU/location/day grain. |

**KPI phụ có thể cân nhắc:** Số lượng tồn kho thực tế (`inventory_on_hand`), Số lượng có thể cam kết (`available_to_promise`), Giá trị hàng không luân chuyển (`dead_stock_value`), Tỷ lệ đáp ứng ngay yêu cầu (`fill_rate`), Độ chính xác tồn kho (`inventory_accuracy`).

### 07 — Procurement / Mua hàng

| Chỉ số (EN / VI) | Gợi ý công thức / phương pháp | Bẫy khi dùng |
|---|---|---|
| **Procurement spend** — Tổng giá trị mua hàng (`procurement_spend`) | SUM(approved PO/receipt/invoice purchasing value in period) | PO commitments vs GRN received vs AP invoice actual are distinct. |
| **Supplier on-time delivery** — Tỷ lệ nhà cung cấp giao đúng hạn (`supplier_on_time_delivery`) | [Eligible supplier deliveries on/before promised date] / [Eligible deliveries] × 100 | Promised date changes, partial deliveries, count basis defined. |
| **Supplier lead time** — Thời gian nhà cung cấp giao hàng (`supplier_lead_time`) | AVG(receipt date - order/release date) weighted or unweighted by policy | PO vs release date, canceled and partial receipts. |
| **Purchase price variance** — Chênh lệch giá mua (`purchase_price_variance`) | SUM((Actual agreed/paid unit cost - baseline unit cost) × eligible units) | Define baseline (standard, PO, previous); FX and units. |
| **Spend under contract** — Tỷ lệ chi tiêu theo hợp đồng (`contract_spend_share`) | [Contract-linked approved spend] / [Eligible total spend] × 100 | Contract scope and maverick spend matching. |
| **3-way match exception rate** — Tỷ lệ ngoại lệ đối chiếu 3 chứng từ (`three_way_match_exception`) | [Invoices failing PO/receipt/invoice match rules] / [Eligible invoices] × 100 | Tolerance thresholds, service PO exceptions, tax/price qty rules. |

**KPI phụ có thể cân nhắc:** Chênh lệch chi mua so với kế hoạch (`spend_variance`), Thời gian xử lý đơn mua hàng (`po_cycle_time`), Tỷ lệ hàng nhà cung cấp bị loại (`supplier_reject_rate`).

### 08 — HR / Nhân sự

| Chỉ số (EN / VI) | Gợi ý công thức / phương pháp | Bẫy khi dùng |
|---|---|---|
| **Active headcount** — Số nhân sự đang làm việc (`headcount`) | COUNT(DISTINCT active eligible employee IDs as-of date) | FTE vs headcount, contractors, unpaid leave, duplicate employment. |
| **Employee turnover rate** — Tỷ lệ nghỉ việc (`employee_turnover`) | [Eligible separations in period] / [Average eligible headcount] × 100 | Voluntary vs involuntary, annualization, average headcount method. |
| **Voluntary turnover** — Tỷ lệ nghỉ việc tự nguyện (`voluntary_turnover`) | [Voluntary separations] / [Average eligible headcount] × 100 | Retirement and contract expiries rules; privacy. |
| **Absenteeism rate** — Tỷ lệ vắng mặt (`absenteeism_rate`) | [Unplanned absent scheduled hours] / [Eligible scheduled working hours] × 100 | Approved vs sick vs leave treatment and union/local rules. |
| **Time to fill** — Số ngày tuyển đủ vị trí (`time_to_fill`) | AVG(offer accepted/start date - approved requisition date) | Choose accepted vs start date, reopened requests. |
| **Training completion rate** — Tỷ lệ hoàn thành đào tạo (`training_completion`) | [Completed mandatory assignments] / [Assigned mandatory trainings] × 100 | As-of date; distinct assignment vs learner; roles. |

**KPI phụ có thể cân nhắc:** Nhân sự quy đổi toàn thời gian (`fte`), Chi phí bình quân mỗi nhân sự tuyển mới (`cost_per_hire`), Tỷ lệ giờ làm thêm (`overtime_rate`).

### 09 — Operations / Vận hành

| Chỉ số (EN / VI) | Gợi ý công thức / phương pháp | Bẫy khi dùng |
|---|---|---|
| **Production throughput** — Sản lượng đầu ra (`throughput`) | SUM(accepted production output units in period) | Comparable product units, scrap/rework, production order close. |
| **Overall equipment effectiveness (OEE)** — Hiệu suất thiết bị tổng thể (`oee`) | [Availability] × [Performance] × [Quality] | A×P×Q dùng tỷ lệ dạng 0–1; nếu đầu vào là % phải đổi sang dạng số thập phân trước; không bình quân thiết bị đơn giản. |
| **First pass yield** — Tỷ lệ đạt ngay lần đầu (`first_pass_yield`) | [Units passing without rework] / [Units entering process] × 100 | Define process and unit trace; not equal final yield. |
| **On time in full (OTIF)** — Tỷ lệ giao đúng hạn và đủ (`otif`) | [Orders meeting both on-time and in-full rules] / [Eligible orders] × 100 | Order vs order-line, requested vs confirmed date, tolerance. |
| **SLA compliance** — Tỷ lệ tuân thủ SLA (`sla_compliance`) | [Eligible incidents completed within SLA] / [Eligible completed incidents] × 100 | Clock pause, priority, business hours, open cases. |
| **Mean time to repair/resolve** — Thời gian xử lý sự cố bình quân (MTTR) (`mttr`) | SUM(eligible downtime or resolution durations) / [Eligible resolved incidents] | Repair vs restore vs resolve distinction; outliers. |

**KPI phụ có thể cân nhắc:** Giá trị hàng có nguy cơ hết hạn (`expiry_risk_value`), Tỷ lệ nhà cung cấp giao đúng hạn (`supplier_on_time_delivery`), Tỷ lệ khả dụng thiết bị (`availability`), Hiệu suất tốc độ thiết bị (`performance`), Tỷ lệ sản phẩm đạt chất lượng (`quality_rate`), Tỷ lệ tái gia công (`rework_rate`).

## Mẫu hợp đồng một KPI đã được xác nhận (Metric Contract)

```yaml
metric_id: dso
name_vi: Số ngày thu tiền bình quân
owner: Finance / AR  # xác nhận thực tế theo doanh nghiệp
status: PROPOSED  # chưa được xác nhận
version: 0.1
formula: "AR bình quân / Doanh thu bán chịu hợp lệ * ngày kỳ"
numerator: "AR thương mại bình quân (đầu/cuối hoặc trung bình theo chính sách)"
denominator: "doanh thu bán chịu kỳ tương ứng; có thể dùng doanh thu gộp theo phương pháp APQC"
period: "Tháng, theo lịch tài chính và số ngày thực tế"
grain: "Công ty / Phân khúc / Tháng; tỷ số tính lại khi lọc"
currency: "VND thống nhất quy đổi"
inclusions_exclusions: "Hóa đơn chưa thu, credit note, không ghi nhận unbilled theo variant APQC"
drill: "Công ty > Khách hàng > Hóa đơn > Thanh toán"
quality: "đối soát AR cutoff, doanh thu, số ngày, số dư âm, FX"
approval: "Finance owner + Data steward"
```

## Nguồn tham khảo nền tảng

- Microsoft Semantic Models: https://learn.microsoft.com/en-us/power-bi/connect-data/semantic-models-third-party
- Microsoft reviewed measures: https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-evaluate-data
- APQC DSO: https://www.apqc.org/resources/benchmarking/open-standards-benchmarking/measures/days-sales-outstanding
- APQC DPO: https://www.apqc.org/resources/benchmarking/open-standards-benchmarking/measures/days-payable-outstanding
- APQC Inventory Turns: https://www.apqc.org/resources/benchmarking/open-standards-benchmarking/measures/total-inventory-turns
- Microsoft Aging cutoff: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/customer-aging
- OEE calculation: https://www.oee.com/calculating-oee/

**Lưu ý nguồn:** Đây là tập hợp các định nghĩa tham khảo. Không phải mọi công thức trong từ điển đều lấy nguyên văn từ nguồn trên; các công thức khác là ứng viên thông dụng cần nghiệp vụ duyệt.
