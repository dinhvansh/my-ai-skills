# Quy tắc UI/UX — Ant Design cho hệ thống nghiệp vụ

Áp dụng khi AI tạo hoặc sửa giao diện React của ERP, báo cáo, dashboard và ứng dụng nội bộ. Đây là lựa chọn của dự án: **Ant Design là bộ UI chính**.

## 1. Bộ công cụ được chọn

| Thành phần | Công cụ | Mục đích |
| --- | --- | --- |
| Ngôn ngữ giao diện | React + TypeScript | Component và kiểu dữ liệu |
| UI cơ bản | `antd` | Button, Input, Select, Table, Modal, Drawer, Tabs, Tag |
| UI nghiệp vụ nâng cao | `@ant-design/pro-components` | ProLayout, PageContainer, ProTable, ProForm, ProDescriptions |
| Icon | `@ant-design/icons` | Một bộ icon thống nhất |
| Ngày tháng | `dayjs` | Giá trị ngày cho component theo phiên bản đang dùng |
| Skill tra API | Skill từ `ant-design/ant-design-cli` | Tra prop, token, ví dụ đúng phiên bản antd |
| Skill bố cục | `ui-ux-pro-max` | Tham khảo UX, mật độ thông tin, bố cục |
| Skill review | `web-design-guidelines` | Kiểm tra UX, bàn phím, focus, form, responsive |

Không thêm shadcn/ui, Material UI, Bootstrap hoặc một UI Kit khác vào màn hình mới. Nếu dự án đang dùng thư viện khác, chỉ chuyển đổi trong phạm vi được giao; không tự di chuyển toàn bộ ứng dụng.

ProComponents là thư viện component. Không cần tạo một dự án Ant Design Pro mới, chuyển sang Umi hoặc đổi router để sử dụng nó.

## 2. Cài đặt một lần trong thư mục gốc dự án

### 2.1. Kiểm tra trước khi cài

1. Đọc `AGENTS.md`, `package.json` và lockfile. Kiểm tra Git và các thay đổi chưa commit.
2. Xác định React, antd, ProComponents và package manager hiện có.
3. Giữ phiên bản đang chạy nếu tương thích; không nâng major chỉ để làm UI.
4. Kiểm tra `peerDependencies` trước khi thêm ProComponents. Không dùng `--force` hoặc `--legacy-peer-deps` để bỏ qua xung đột.

Ví dụ dùng npm để kiểm tra phiên bản dự kiến:

```bash
npm view antd@5 peerDependencies
npm view @ant-design/pro-components@2.8.10 peerDependencies
```

Với dự án React mới, có thể chọn baseline Ant Design 5 + ProComponents 2 để dùng cùng nhau, sau khi kiểm tra các peer dependency của dự án:

```bash
npm install antd@^5 @ant-design/icons@^5 @ant-design/pro-components@2.8.10 dayjs
```

Đây là baseline của rule, không phải tuyên bố phiên bản mới nhất. Nếu dự án đã dùng antd 6, chọn ProComponents tương thích theo tài liệu hiện hành; không tự hạ antd và không tự chọn bản beta. Dùng npm/pnpm/yarn đúng lockfile và commit lockfile sau khi cài.

### 2.2. Cài skill cho Codex

Chạy trong thư mục gốc repository:

```bash
# CLI tra API Ant Design
npm install -g @ant-design/cli

# Skill chính thức của Ant Design
npx skills add ant-design/ant-design-cli --agent codex

# Skill lên bố cục và UX
npm install -g ui-ux-pro-max-cli
uipro init --ai codex

# Skill review giao diện
npx skills add vercel-labs/agent-skills --skill web-design-guidelines --agent codex
```

UI UX Pro Max cần Python 3 cho script tìm kiếm. Đọc hướng dẫn của skill đã cài để chạy đúng script và đúng đường dẫn. Kiểm tra file `SKILL.md` thực tế sau cài; không đoán skill đã được nạp chỉ vì lệnh trả về thành công. Mở lại phiên agent nếu môi trường cần tải lại skill.

Cài đặt này dành cho môi trường Codex trong repository; không tự động cài plugin vào mọi phiên ChatGPT. Nếu máy chưa có skill/CLI, báo rõ cái thiếu. Chỉ thực hiện cài một lần trong phạm vi setup đã được giao; không chạy lại installer cho mỗi task.

## 3. AI phải dùng từng skill như thế nào

### Trước khi thiết kế

- Đọc rule này và skill `ui-ux-pro-max` đã cài.
- Xác định người dùng, công việc chính, bộ lọc, cột cần xem, thao tác và đường drill-down từ yêu cầu.
- Với màn hình mới hoặc thay đổi bố cục lớn, dùng workflow của UI UX Pro Max để tham khảo bố cục nghiệp vụ và khả năng đọc dữ liệu.
- Ràng buộc đầu vào: **Ant Design, enterprise application, data-dense layout, desktop-first, Vietnamese UI**.
- Chuyển gợi ý thành component và token Ant Design. Không nhận đề xuất đổi sang shadcn/ui, font/màu mới hay phong cách landing page khi dự án đã có theme.
- Sửa nhỏ như nhãn hoặc khoảng cách: dùng token hiện có, không tạo lại design system.

### Trong khi code

- Đọc skill chính thức từ `ant-design/ant-design-cli`; sử dụng CLI theo hướng dẫn của skill để tra API/version.
- Tra các component, prop, token chưa rõ trước khi dùng. Không đoán prop hoặc chép ví dụ của major khác.
- CLI Ant Design không thay thế tài liệu ProComponents. Tra tài liệu chính thức ProComponents tương ứng phiên bản khi dùng ProTable/ProForm/ProLayout.
- Tái sử dụng wrapper/component của dự án trước khi tạo thêm.

### Sau khi code

- Đọc và áp dụng `web-design-guidelines` cho những file đã thay đổi.
- Sửa lỗi liên quan đến label, bàn phím, focus, form, responsive và trạng thái giao diện.
- Kiểm tra trong trình duyệt khi công cụ có sẵn. Nếu chỉ review code, ghi rõ chưa kiểm tra trực quan.
- Không tuyên bố đã sử dụng skill hoặc chạy kiểm tra khi chưa thực hiện.

## 4. Chọn component cụ thể

| Nhu cầu | Component mặc định | Quy tắc |
| --- | --- | --- |
| Khung admin mới | `ProLayout` + `PageContainer` | Sidebar, tiêu đề, breadcrumb; giữ router hiện tại |
| Khung admin đã có | Layout hiện có | Không tạo ProLayout lồng nhau |
| Danh sách có tìm kiếm và toolbar | `ProTable` | Tích hợp filter, cột, phân trang; dùng request adapter |
| Bảng đơn giản hoặc bố cục báo cáo đặc biệt | `Table` | Chọn khi ProTable làm tăng độ phức tạp |
| Bộ lọc báo cáo nhiều trường | `QueryFilter` | Chọn một chủ thể sở hữu bộ lọc; tránh trùng filter với ProTable |
| Form dài, nhiều nhóm nghiệp vụ | `ProForm` + các `ProForm*` | Validation theo yêu cầu nghiệp vụ |
| Form đơn giản hoặc chỉnh sửa từng ô | `Form` + `Input`/`InputNumber`/`Select` | Không cần bọc mọi form bằng ProForm |
| Tạo/sửa nhanh, ít trường | `ModalForm` | Chỉ khi đủ chỗ đọc và nhập |
| Tạo/sửa bên cạnh danh sách | `DrawerForm` | Giữ ngữ cảnh danh sách |
| Xem nhanh chứng từ | `Drawer` + `Descriptions`/`ProDescriptions` | Không bắt người dùng rời bảng |
| Chi tiết nhiều tab hoặc nhiều bảng | Trang riêng + `Tabs` | Có đường dẫn chia sẻ và quay lại danh sách |
| Ngày báo cáo/khoảng ngày | `DatePicker`/`RangePicker` | Phân biệt rõ loại ngày theo nghiệp vụ |
| Mã khách hàng/Part/SO nhiều giá trị | `Select` với tìm kiếm từ xa | Có debounce, loading, pagination phía API khi cần |
| Trạng thái | `Tag`/`Badge` | Có chữ, không chỉ dùng màu |
| Tiến trình phê duyệt | `Steps` + `Timeline` | Steps cho tiến trình, Timeline cho lịch sử |
| KPI cần thiết | `Statistic` trong `Card` | Gọn; không chiếm hết màn hình |
| Loading/không có dữ liệu/lỗi | `Spin` hoặc `Skeleton` / `Empty` / `Alert` hoặc `Result` | Lỗi có đường thử lại phù hợp |
| Hành động hàng loạt | `rowSelection` + toolbar | Hiển thị số dòng chọn và phạm vi tác động |

Không tự vẽ lại Select, DatePicker, Dialog hoặc Table bằng HTML/CSS nếu component có sẵn đáp ứng yêu cầu. Chỉ thêm thư viện biểu đồ khi yêu cầu thật sự cần, tương thích và chưa có công cụ biểu đồ hiện hành.

## 5. Theme và bố cục thống nhất

- Dùng một `ConfigProvider` ở cấp ứng dụng để quản lý theme và locale.
- Dùng Ant Design `App` khi cần message/notification/modal theo context; giữ cách tích hợp hiện có nếu đã đúng.
- Theme qua `theme.token` và `theme.components`; dùng `theme.useToken()` trong component tùy chỉnh. Không sửa DOM nội bộ hoặc rải CSS ghi đè `.ant-*`.
- Nếu chưa có theme, baseline: màu chính `#1677ff`, chữ 14px, bo góc 6px, nền nội dung `#f5f5f5`, nền bảng trắng. Đây là lựa chọn dự án, có thể chỉnh tập trung.
- Khoảng cách chuẩn 4/8/12/16/24/32px; màn hình dữ liệu ưu tiên padding 16–24px.
- Bảng báo cáo ưu tiên `size="small"`; control nhập liệu mặc định để dễ thao tác.
- Icon từ `@ant-design/icons`; nút chỉ có icon phải có tên truy cập và tooltip phù hợp.
- Header gồm tiêu đề, mô tả ngắn nếu cần và hành động chính; tiếp theo là bộ lọc, KPI cần thiết, bảng dữ liệu.
- Không thêm banner lớn, gradient trang trí hoặc KPI card quá cao vào màn hình nghiệp vụ.

## 6. Quy tắc bảng, bộ lọc và drill-down

- Dữ liệu lớn: phân trang, lọc và sắp xếp phía server. Không tải toàn bộ rồi mới chia trang trên trình duyệt.
- ProTable `request` phải chuyển `params`, `sort`, `filter` sang API hiện có, trả `{ data, total, success }`. Không thay API chỉ để phù hợp component.
- `total` là tổng bản ghi sau lọc; số tổng tiền/tổng lượng là tổng toàn bộ phạm vi lọc, không phải tổng trang hiện tại. Ghi rõ nếu chỉ có tổng trang.
- `rowKey` dùng ID nghiệp vụ ổn định; không dùng index.
- Cột số căn phải, dùng tabular numbers. Ngày, tiền tệ, số lượng và đơn vị định dạng nhất quán; không mặc định mọi số lượng đều là kg.
- Giá trị `0`, trống và không có dữ liệu phải được phân biệt; không thay null thành 0 để giao diện đẹp hơn.
- Dùng cột cố định và cuộn ngang có chủ đích khi cần; không thu nhỏ chữ để nhét mọi cột.
- Bộ lọc nhiều trường có nút “Áp dụng” và “Đặt lại”. Tìm kiếm nhanh có debounce; đổi filter đưa trang về 1.
- Khi người dùng lọc Part/SO/khách hàng, lựa chọn phải theo dữ liệu và phạm vi filter hiện tại nếu API hỗ trợ. Không giả vờ lọc liên động khi backend chưa cung cấp.
- Giữ filter/sort/page khi vào chi tiết rồi quay lại. Dùng URL khi cần bookmark/chia sẻ.
- Bấm Part/SO/Invoice mở đúng cấp chi tiết, truyền ngữ cảnh filter và không tự mở nhiều lớp modal.
- Hủy hoặc bỏ qua response cũ khi thay filter liên tục để tránh hiển thị kết quả sai.

## 7. Form và nghiệp vụ

- Nhãn tiếng Việt rõ nghĩa, trường bắt buộc thể hiện bằng rule/validation của Form.
- Không dùng placeholder thay nhãn; lỗi nằm gần trường và có thông báo khi submit thất bại.
- Khi lưu: loading và ngăn gửi trùng; chỉ báo thành công sau khi API thành công.
- Drawer/Modal có dữ liệu chưa lưu: xử lý đóng theo quy ước dự án.
- Hành động hủy/xóa không thể phục hồi có xác nhận phù hợp.
- Hiển thị action theo quyền thực tế; backend vẫn phải kiểm tra quyền.
- Giữ nguyên công thức, API, phân quyền, quy tắc ngày và luồng phê duyệt trừ khi được giao thay đổi nghiệp vụ.

## 8. Quy trình bắt buộc cho mỗi task UI

1. Đọc repo, rule, phiên bản dependency và component đang có.
2. Nêu ngắn gọn bố cục và component sẽ dùng nếu thay đổi lớn.
3. Dùng UI UX Pro Max khi cần quyết định bố cục mới; dùng skill Ant Design khi triển khai.
4. Triển khai bằng component đã chọn, theme tập trung và API adapter hiện có.
5. Review bằng Web Design Guidelines và kiểm tra hành vi thực tế.
6. Chạy typecheck/lint/build phù hợp với script dự án. Test nghiệp vụ cần thiết nếu thay đổi có ảnh hưởng hành vi.
7. Báo kết quả: màn hình/component thay đổi, skill thực sự đã dùng, kiểm tra đã chạy và phần còn thiếu.

## 9. Điều kiện hoàn thành

- Đã kiểm tra filter, reset, sort, pagination, drill-down và quay lại danh sách.
- Có loading, empty, error; số tổng và đơn vị đúng phạm vi.
- Có label, keyboard navigation và focus nhìn thấy được; status không chỉ biểu đạt bằng màu.
- Kiểm tra desktop 1366px và 1920px nếu đây là độ rộng dự án hỗ trợ; màn hình nhỏ không chồng lấn, bảng được cuộn ngang hợp lý.
- Không phát sinh lỗi React key, cảnh báo component nghiêm trọng hoặc dependency conflict.
- Không đổi nghiệp vụ ngoài phạm vi; không thêm UI Kit thứ hai.

## 10. Đoạn thêm vào AGENTS.md

```md
Khi tạo hoặc sửa UI/UX, layout, form, bảng, dashboard hoặc báo cáo:
- Bắt buộc đọc UI_UX_DESIGN_RULES.md tại gốc repository.
- Dùng Ant Design làm UI Kit chính; ProComponents cho màn hình nghiệp vụ phù hợp.
- Setup một lần các skill trong mục 2 nếu task bao gồm setup; không cài lại mỗi lần sửa UI.
- Đọc skill Ant Design trước triển khai; dùng UI UX Pro Max cho bố cục mới/thay đổi lớn.
- Review thay đổi bằng web-design-guidelines.
- Giữ nguyên business logic, API và phân quyền ngoài phạm vi được giao.
- Báo đúng skill và kiểm tra đã thực hiện; ghi rõ nếu thiếu công cụ.
```

## Nguồn hướng dẫn cài đặt và API

- Ant Design: https://ant.design/docs/react/introduce/
- Skill và CLI chính thức: https://github.com/ant-design/ant-design-cli
- ProComponents: https://github.com/ant-design/pro-components
- Tương thích/migration ProComponents: https://procomponents.ant.design/en-US/docs/api-changes/
- UI UX Pro Max: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Web Design Guidelines: https://github.com/vercel-labs/agent-skills
- Trình cài skill: https://github.com/vercel-labs/skills

Rule này là hướng dẫn setup và thực hiện; bản thân file không cài thư viện hay skill.
