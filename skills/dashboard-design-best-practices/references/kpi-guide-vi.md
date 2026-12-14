# Dashboard Design Skill V2.2 — Hướng dẫn KPI Intelligence

## Điểm nâng cấp chính

Thêm tầng **KPI Intelligence** giữa Decision Engine và Visual Design. AI không chỉ hiển thị những trường mà user kể, mà phải tư vấn các KPI dẫn dắt quyết định; sau đó kiểm tra công thức / dữ liệu / mục đích, loại KPI không phù hợp và chọn UI.

Luồng: **Decision level × Intent × Business domain → KPI discovery → KPI contracts / prerequisites → Analysis & drill → Visual composition → QA**.

## Từ điển KPI dùng chung

- `references/enterprise-kpi-dictionary.md`: danh mục dễ đọc song ngữ, công thức và bẫy nghiệp vụ.
- `assets/enterprise-kpi-registry.json`: bản máy đọc; ID thống nhất dùng lại trong nhiều báo cáo.
- `references/kpi-intelligence-and-governance.md`: cách lựa chọn, duyệt định nghĩa, kiểm tra dữ liệu, quy tắc hành vi số dư và tỷ số.
- `references/kpi-registry-schema.md`: cấu trúc version và ví dụ hợp đồng KPI doanh nghiệp.

## Ví dụ AR / Inventory / AP / WCR

- AR: tổng phải thu, quá hạn, tỷ lệ quá hạn, DSO, sắp đến hạn. DSO **không** là ngày quá hạn.
- Inventory: giá trị tồn, vòng quay, DIO, tuổi lô, chậm luân chuyển, hết hạn, nguy cơ thiếu hàng. DIO **không** là tuổi tồn lô.
- AP: phải trả, quá hạn, DPO, sắp đến hạn. DPO **không** là tuổi nợ AP.
- WCR: WCR, thay đổi WCR, DIO + DSO − DPO = CCC, Days/CA riêng và BFR financier phải có COA mapping. CCC **không** phải jours/CA.

## Chặn tính toán sai

KPI trong Dictionary chỉ ở trạng thái tham khảo. Muốn có số liệu thực tế cần Finance/owner phê duyệt phiên bản định nghĩa, nguồn, thời điểm, mẫu số, currency, filter, grain và đối soát. Trong dashboard chọn từ 3–7 KPI có mục đích rõ và có ít nhất một thước đo rủi ro khi muốn tối ưu một KPI khác.

## Thử với AI đã cài

> Áp dụng Skill dashboard-design-best-practices V2.2. Hãy đề xuất KPI quản trị cốt lõi và các chỉ số cảnh báo cho báo cáo AR, Inventory, WCR, kèm công thức tham khảo, những dữ liệu Epicor/ClickHouse cần có và tình huống dễ tính sai. Tách KPI nào có thể tính được/thiếu dữ liệu/chưa được Finance duyệt. Sau đó thiết kế một view AR và một view Inventory thực sự khác nhau theo nhiệm vụ, có drill-down, prototype chạy được và ảnh render. Không trả về bảng chữ thay cho giao diện.

## Phạm vi

Dictionary không phải một hệ thống KPI SQL/DAX đang chạy, không phải bộ chuẩn pháp lý. Nó hướng dẫn AI chọn đúng metric và yêu cầu kiểm chứng trước khi triển khai.
