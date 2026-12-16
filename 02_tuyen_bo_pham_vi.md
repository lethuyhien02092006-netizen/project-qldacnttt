# 02. Tuyên Bố Phạm Vi Dự Án (Project Scope Statement)

## 1. Thông Tin Chung Và Vai Trò Phụ Trách

- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT)
- **Đề tài NCKH:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên, đánh giá độ chính xác của các phương pháp dự báo chi tiêu đơn giản.
- **Nhóm thực hiện:** `nhom12-66httt1` — Lớp học phần: `66HTTT1`
- **Giảng viên hướng dẫn:** Thầy Đỗ Oanh Cường
- **Mã gói công việc WBS:** `1.1.3` — *Xác định Tuyên bố phạm vi dự án (In-Scope / Out-of-Scope)* (Tuần 2)
- **Phân công RACI cho tài liệu này:**
  - **R (Thực hiện chính):** Ngô Thị Thu Lợi (MSV: `2451160806`) — Phân tích nghiệp vụ (BA)
  - **A (Phê duyệt):** Lê Thúy Hiền (MSV: `2451160773`) — Nhóm trưởng (PM)
  - **C (Tham vấn):** Nguyễn Thị Huyền Trang (MSV: `2451160839`) — Lập trình & Kiểm thử (Dev/QA)
  - **I (Thông báo):** Giảng viên Đỗ Oanh Cường

Tài liệu này cụ thể hóa ranh giới phạm vi dựa trên mục tiêu SMART tại `01_tong_quan_va_muc_tieu.md`, làm cơ sở trực tiếp để phân rã 19 gói công việc trong `03_wbs_phan_ra_cong_viec.md` (Quy tắc 100%) và kiểm soát thay đổi phạm vi tại `04_raci_va_kiem_soat_pham_vi.md`.

---

## 2. Mô Tả Tổng Quan Phạm Vi Sản Phẩm

Dự án xây dựng một **ứng dụng Web Prototype** theo kiến trúc 3 tầng gọn nhẹ (**Frontend Web Responsive – Python HTTP REST API – CSDL SQLite**, không phụ thuộc thư viện ngoài phức tạp), kết hợp giải quyết hai mục tiêu song hành:
1. **Ứng dụng thực tiễn:** Hỗ trợ sinh viên ghi chép thu/chi cá nhân, đặt hạn mức ngân sách hàng tháng và nhận cảnh báo sớm khi sắp vượt hoặc đã vượt hạn mức.
2. **Nghiên cứu khoa học (NCKH):** Cài đặt và thực nghiệm so sánh 4 phương pháp dự báo chuỗi thời gian đơn giản (`SMA`, `WMA`, `EMA`, `Linear Regression`) trên bộ dữ liệu chi tiêu tối thiểu **12 tháng** bằng các chỉ số sai số `MAE`, `RMSE`, `MAPE`.

---

## 3. Ranh Giới Phạm Vi: Trong Phạm Vi (In-Scope) Và Ngoài Phạm Vi (Out-of-Scope)

### 3.1. Các hạng mục Trong phạm vi (In-Scope)

| Nhóm hạng mục | Nội dung chi tiết được thực hiện | Ánh xạ WBS |
| :--- | :--- | :---: |
| **1. Quản lý Thu/Chi cá nhân** | - Thêm, sửa, xóa (`CRUD`), tìm kiếm và lọc giao dịch theo tháng, danh mục và từ khóa.<br>- Chuẩn hóa danh mục thu (trợ cấp gia đình, làm thêm, học bổng, khác) và danh mục chi (Ăn uống, Nhà trọ, Đi lại, Học tập, Giải trí, Khác).<br>- Hiển thị biểu đồ tổng quan thu – chi – số dư và tỷ trọng chi tiêu theo danh mục. | `1.3.1`, `1.4.2`, `1.4.4` |
| **2. Ngân sách & Cảnh báo vượt ngưỡng** | - Thiết lập hạn mức ngân sách hàng tháng cho tổng chi tiêu và từng danh mục.<br>- Tự động tính toán tỷ lệ sử dụng ngân sách theo thời gian thực và phân loại chính xác **3 trạng thái**: An toàn (`OK`: `< 80%`), Cảnh báo sớm (`WARNING`: `80% – < 100%`), Vượt ngân sách (`EXCEEDED`: `>= 100%`).<br>- Hiển thị thanh tiến độ kèm màu sắc cảnh báo trực quan trên giao diện web. | `1.3.1`, `1.4.2`, `1.4.4`, `1.5.1` |
| **3. Dự báo chi tiêu & Đánh giá NCKH** | - Cài đặt 4 thuật toán dự báo đơn giản: `SMA` (`k = 3`), `WMA` (trọng số `[0.2, 0.3, 0.5]`), `EMA` (`alpha = 0.5`), và Hồi quy tuyến tính đơn (`Linear Regression`).<br>- Hỗ trợ dự báo cho tổng chi tiêu tháng và lọc theo từng danh mục riêng lẻ.<br>- Đánh giá độ chính xác bằng phương pháp **Walk-forward** với 3 thước đo `MAE`, `RMSE`, `MAPE` trên dữ liệu tối thiểu **12 tháng**.<br>- Hiển thị biểu đồ so sánh đường thực tế với 4 đường dự báo, bảng xếp hạng mô hình và giá trị dự kiến tháng tiếp theo. | `1.4.3`, `1.4.4`, `1.5.2` |
| **4. CSDL & Bộ dữ liệu thực nghiệm** | - Thiết kế và khởi tạo CSDL SQLite gồm 4 bảng (`categories`, `transactions`, `budgets`, `alerts`).<br>- Xây dựng bộ dữ liệu lịch sử chi tiêu sinh viên **12 tháng** phục vụ kiểm thử ngược và đánh giá mô hình. | `1.3.3`, `1.4.1` |
| **5. Kiểm thử & Thử nghiệm người dùng** | - Xây dựng bộ kịch bản kiểm thử tự động (`test_app.py`) cho các API CRUD và logic cảnh báo 3 ngưỡng.<br>- Tổ chức thử nghiệm người dùng mẫu (`UAT`) trên sinh viên lớp `66HTTT1` và khắc phục lỗi trước bàn giao. | `1.5.1`, `1.5.3` |
| **6. Quản lý dự án & Báo cáo NCKH** | - Khảo sát nhu cầu sinh viên lớp `66HTTT1`.<br>- Hoàn thiện bộ hồ sơ QLDA: Tổng quan & Project Charter, Tuyên bố phạm vi, WBS 3 cấp & Từ điển WBS, Gantt & Đường găng, RACI & Kiểm soát thay đổi, Dự toán chi phí/nhân lực, Quản lý rủi ro, Biên bản họp & Báo cáo tiến độ EVM.<br>- Biên soạn Báo cáo tổng kết đề tài NCKH (`baocao_doan.pdf`) và đóng gói kho GitHub nhánh `nhom12-66httt1`. | `1.1`, `1.2`, `1.6` |

### 3.2. Các hạng mục Ngoài phạm vi (Out-of-Scope)

Nhằm tránh phình phạm vi (*Scope Creep*) trong quỹ thời gian 10 tuần, các hạng mục sau **không thuộc phạm vi** của dự án lần này:

| STT | Hạng mục loại trừ (Out-of-Scope) | Lý do loại trừ |
| :-: | :--- | :--- |
| 1 | **Tích hợp ngân hàng & ví điện tử (Open Banking)** | Không tự động kết nối API ngân hàng, MoMo, ZaloPay hay cổng thanh toán để đồng bộ giao dịch tự động do vượt phạm vi kỹ thuật và bảo mật của đồ án prototype. |
| 2 | **Ứng dụng di động gốc (Native Mobile App)** | Không phát triển ứng dụng riêng cho Android hoặc iOS; chỉ cung cấp ứng dụng Web Responsive chạy trên trình duyệt. |
| 3 | **Mô hình AI / Deep Learning phức tạp** | Không sử dụng LSTM, Transformer, Prophet hay các thư viện học sâu nặng; đề tài tập trung đánh giá các phương pháp thống kê đơn giản phù hợp chuỗi dữ liệu ngắn (12 tháng). |
| 4 | **Chức năng quét hóa đơn bằng camera (OCR)** | Không tích hợp nhận diện ảnh hóa đơn tiếng Việt tự động (đã được xem xét và loại trừ/hoãn sang hướng phát triển tương lai tại `CR-02`). |
| 5 | **Triển khai đa người dùng thương mại (Cloud Production)** | Không xây dựng hệ thống đăng ký/phân quyền phức tạp, OAuth/2FA hay thuê hạ tầng server thương mại; ứng dụng vận hành ở mức prototype cục bộ phục vụ nghiên cứu và UAT. |

---

## 4. Danh Mục Sản Phẩm Bàn Giao (Deliverables)

Khi kết thúc dự án ở Tuần 10, nhóm bàn giao đầy đủ 3 nhóm sản phẩm sau:

1. **Mã nguồn Ứng dụng Web Prototype (trên nhánh `nhom12-66httt1`):**
   - Giao diện Web Responsive tích hợp biểu đồ trực quan thu/chi, thanh cảnh báo ngân sách và biểu đồ so sánh 4 phương pháp dự báo.
   - Tầng Backend & CSDL Python 3/SQLite: `schema.sql`, `seed_data.sql`, `init_db.py`, `db.py`, `server.py`, `budget_service.py`, `forecasting.py`, và bộ kiểm thử `test_app.py`.
2. **Bộ dữ liệu thực nghiệm chi tiêu sinh viên (12 tháng):**
   - Tệp dữ liệu thu/chi phân loại rõ ràng theo danh mục, nạp sẵn vào CSDL phục vụ chạy demo và đối chiếu sai số thuật toán.
3. **Bộ tài liệu Quản lý dự án & Báo cáo tổng kết NCKH:**
   - Nhóm khởi tạo & lập kế hoạch: `01_tong_quan_va_muc_tieu.md`, `02_tuyen_bo_pham_vi.md`, `03_wbs_phan_ra_cong_viec.md`, `04_raci_va_kiem_soat_pham_vi.md`, `project_charter.md`, `gantt_chart.md`, `gantt_va_ke_hoach.xlsx`, `ke_hoach_chi_phi_nhan_luc.md`.
   - Nhóm giám sát & rủi ro: `risk_register.md`, `bien_ban_hop.md`, `bao_cao_tien_do.md` (theo dõi EVM).
   - Tài liệu tổng kết: Báo cáo tổng kết đề tài NCKH (`baocao_doan.pdf`).

---

## 5. Tiêu Chí Nghiệm Thu Phạm Vi (Acceptance Criteria)

Sản phẩm và hồ sơ dự án được nghiệm thu khi đáp ứng **100%** các tiêu chí sau:

| Hạng mục | Tiêu chí nghiệm thu cụ thể |
| :--- | :--- |
| **Chức năng Thu/Chi & Ngân sách** | - Thực hiện đầy đủ thao tác thêm, sửa, xóa, lọc giao dịch theo tháng/danh mục/từ khóa không lỗi.<br>- Kích hoạt chính xác 3 mức cảnh báo: `< 80%` (`OK`), `80% – < 100%` (`WARNING`), `>= 100%` (`EXCEEDED`).<br>- Bộ kiểm thử tự động `test_app.py` đạt **100% pass**. |
| **Mô hình Dự báo & Thực nghiệm NCKH** | - Chạy thành công cả 4 thuật toán (`SMA`, `WMA`, `EMA`, `Linear Regression`) theo tổng chi và theo từng danh mục.<br>- Xuất đầy đủ 3 chỉ số sai số `MAE`, `RMSE`, `MAPE` bằng phương pháp Walk-forward trên chuỗi dữ liệu tối thiểu **12 tháng** và có kết luận xếp hạng mô hình rõ ràng. |
| **Trải nghiệm người dùng (UAT)** | - Sinh viên lớp `66HTTT1` dùng thử được luồng nghiệp vụ chính từ nhập giao dịch, đặt ngân sách đến xem dự báo; các lỗi phát sinh trong UAT đã được khắc phục. |
| **Tiến độ, Chi phí & Đóng gói** | - Hoàn thành đủ 19 gói công việc WBS (`1.1.1` – `1.6.3`) đúng hạn **10 tuần**, không vượt nguồn lực dự kiến (**300 giờ công**, **15.000.000 VNĐ**).<br>- Kho GitHub nhánh `nhom12-66httt1` sạch sẽ, đúng cấu trúc thư mục, đủ lịch sử commit của 3 thành viên và báo cáo `baocao_doan.pdf` hoàn chỉnh. |

---

## 6. Ràng Buộc Và Giả Định Dự Án (Constraints & Assumptions)

### 6.1. Ràng buộc (Constraints)
- **Thời gian:** Toàn bộ dự án phải hoàn thành và nghiệm thu trong đúng **10 tuần** theo lịch học phần.
- **Nhân lực & Ngân sách:** Giới hạn trong **3 thành viên** nhóm `nhom12-66httt1` với tổng quỹ **300 giờ công** và ngân sách dự toán **15.000.000 VNĐ**.
- **Kỹ thuật:** Ưu tiên công nghệ gọn nhẹ (Python 3, SQLite, HTML/CSS/JS), không phụ thuộc thư viện bên thứ ba nặng hoặc hạ tầng trả phí.
- **Quy trình:** Mọi thay đổi liên quan đến phạm vi sau khi chốt tài liệu này phải đi qua quy trình kiểm soát thay đổi 5 bước (`Change Request`) tại `04_raci_va_kiem_soat_pham_vi.md`.

### 6.2. Giả định (Assumptions)
- Bộ dữ liệu chi tiêu 12 tháng thu thập/xây dựng phản ánh sát thực tế thói quen chi tiêu của sinh viên đại học.
- Sinh viên lớp `66HTTT1` tích cực tham gia khảo sát nhu cầu đầu kỳ và dùng thử sản phẩm (`UAT`) ở Tuần 9 đúng kế hoạch.
- Máy tính cá nhân, môi trường lập trình Python/SQLite và hệ thống GitHub của các thành viên hoạt động ổn định trong suốt 10 tuần.
- Giảng viên hướng dẫn Đỗ Oanh Cường phản hồi và góp ý kịp thời tại các mốc kiểm tra tiến độ.

---

## 7. Cơ Chế Kiểm Soát Phạm Vi

Tuyên bố phạm vi này là **đường cơ sở phạm vi (Scope Baseline)** chính thức của dự án. Mọi đề xuất bổ sung, điều chỉnh hoặc loại bỏ tính năng đều phải lập Yêu cầu thay đổi (`Change Request — CR`), đánh giá tác động về giờ công/đường găng/NCKH, được Nhóm trưởng (PM) và tập thể nhóm phê duyệt (hoặc tham vấn GVHD nếu thay đổi mục tiêu lớn), sau đó cập nhật đồng bộ sang `03_wbs_phan_ra_cong_viec.md` và ghi vào Nhật ký thay đổi tại `04_raci_va_kiem_soat_pham_vi.md`.
