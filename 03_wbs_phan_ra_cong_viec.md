# Cấu Trúc Phân Rã Công Việc (Work Breakdown Structure - WBS)

## Thông Tin Chung

- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT)
- **Nhóm thực hiện:** `nhom12-66httt1` (Lớp `66HTTT1`)
- **Thành viên & Vai trò:**
  - **Lê Thúy Hiền** — Project Manager (`PM`)
  - **Ngô Thị Thu Lợi** — Business Analyst (`BA`)
  - **Nguyễn Thị Huyền Trang** — Developer / Quality Assurance (`Dev/QA`)
- **Đề tài NCKH:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên, đánh giá độ chính xác của các phương pháp dự báo chi tiêu đơn giản
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường
- **Thời gian thực hiện dự kiến:** 10 tuần
- **Phạm vi tài liệu:** Tài liệu xác định cấu trúc phân rã công việc tối thiểu 3 cấp (Dự án → Giai đoạn/Hạng mục → Gói công việc), phân công trách nhiệm theo từng thành viên và Từ điển WBS làm cơ sở lập ma trận RACI (`04_raci_va_kiem_soat_pham_vi.md`) và kiểm soát phạm vi dự án.

---

## 1. Sơ Đồ Cây WBS 3 Cấp (WBS Tree Diagram)

Hệ thống công việc của dự án được phân rã theo **3 cấp độ**:
- **Cấp 1 (Dự án):** `1.0` Toàn bộ dự án NCKH Quản lý chi tiêu, cảnh báo ngân sách và đánh giá dự báo cho sinh viên.
- **Cấp 2 (Giai đoạn / Hạng mục):** `1.1` đến `1.6` (6 hạng mục lớn xuyên suốt vòng đời dự án).
- **Cấp 3 (Gói công việc - Work Packages):** `1.1.1` đến `1.6.3` (19 gói công việc cụ thể, có thể giao việc, ước lượng và nghiệm thu độc lập).

```mermaid
flowchart TD
    Root["1.0 Dự án Quản lý Chi tiêu, Cảnh báo Ngân sách & Đánh giá Dự báo Sinh viên"]

    Root --> W1["1.1 Khởi tạo & Xác định phạm vi"]
    Root --> W2["1.2 Lập kế hoạch quản lý dự án"]
    Root --> W3["1.3 Phân tích & Thiết kế hệ thống"]
    Root --> W4["1.4 Phát triển sản phẩm & Thuật toán"]
    Root --> W5["1.5 Kiểm thử & Đánh giá độ chính xác dự báo"]
    Root --> W6["1.6 Giám sát, Tài liệu & Bàn giao NCKH"]

    W1 --> W11["1.1.1 Khảo sát nhu cầu chi tiêu sinh viên"]
    W1 --> W12["1.1.2 Xây dựng Tổng quan, Mục tiêu SMART & Project Charter"]
    W1 --> W13["1.1.3 Xác định Tuyên bố phạm vi dự án"]

    W2 --> W21["1.2.1 Xây dựng cây WBS 3 cấp & Từ điển WBS"]
    W2 --> W22["1.2.2 Lập lịch biểu Gantt & Xác định đường găng"]
    W2 --> W23["1.2.3 Lập RACI, Kiểm soát phạm vi & Dự toán chi phí"]

    W3 --> W31["1.3.1 Đặc tả yêu cầu nghiệp vụ và chức năng"]
    W3 --> W32["1.3.2 Thiết kế kiến trúc 3 tầng & REST API"]
    W3 --> W33["1.3.3 Thiết kế CSDL SQLite & Bộ dữ liệu mẫu 12 tháng"]

    W4 --> W41["1.4.1 Khởi tạo Database SQLite & Nạp dữ liệu thực nghiệm"]
    W4 --> W42["1.4.2 Phát triển Backend API Thu/Chi & Cảnh báo ngân sách"]
    W4 --> W43["1.4.3 Cài đặt Module Dự báo SMA, WMA, EMA, LR & Chỉ số sai số"]
    W4 --> W44["1.4.4 Xây dựng Giao diện Web & Biểu đồ trực quan"]

    W5 --> W51["1.5.1 Kiểm thử chức năng CRUD & Ngưỡng cảnh báo 80% / 100%"]
    W5 --> W52["1.5.2 Thực nghiệm đánh giá MAE, RMSE, MAPE của 4 mô hình"]
    W5 --> W53["1.5.3 Thử nghiệm người dùng mẫu & Khắc phục lỗi"]

    W6 --> W61["1.6.1 Quản lý rủi ro, Họp nhóm & Báo cáo tiến độ EVM"]
    W6 --> W62["1.6.2 Biên soạn Báo cáo tổng kết đề tài NCKH"]
    W6 --> W63["1.6.3 Đóng gói kho GitHub & Nghiệm thu sản phẩm"]
```
---

## 2. Bảng Phân Rã Công Việc Theo Cấp Độ (Hierarchical WBS Table)

| Cấp 1 (Dự án) | Cấp 2 (Giai đoạn / Hạng mục) | Cấp 3 (Mã & Tên Gói Công Việc - Work Package) | Thành viên phụ trách | Tuần dự kiến |
| :---: | :---: | :---: | :---: | :---: |
| **1.0 Dự án Quản lý Chi tiêu, Cảnh báo Ngân sách & Đánh giá Dự báo Sinh viên** | **1.1 Khởi tạo & Xác định phạm vi** | `1.1.1` Khảo sát nhu cầu chi tiêu sinh viên | Ngô Thị Thu Lợi (R), Lê Thúy Hiền (A) | Tuần 1 |
| | | `1.1.2` Xây dựng Tổng quan, Mục tiêu SMART & Project Charter | Lê Thúy Hiền (A/R) | Tuần 1 |
| | | `1.1.3` Xác định Tuyên bố phạm vi dự án (In-Scope / Out-of-Scope) | Ngô Thị Thu Lợi (R), Lê Thúy Hiền (A) | Tuần 2 |
| | **1.2 Lập kế hoạch quản lý dự án** | `1.2.1` Xây dựng cây WBS 3 cấp & Từ điển WBS | Lê Thúy Hiền (A/R) | Tuần 3 |
| | | `1.2.2` Lập lịch biểu Gantt & Xác định đường găng | Lê Thúy Hiền (A/R) | Tuần 3 |
| | | `1.2.3` Lập ma trận RACI, Kiểm soát phạm vi & Dự toán chi phí | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Tuần 3 |
| | **1.3 Phân tích & Thiết kế hệ thống** | `1.3.1` Đặc tả yêu cầu nghiệp vụ và chức năng (SRS) | Ngô Thị Thu Lợi (R), Lê Thúy Hiền (A) | Tuần 4 |
| | | `1.3.2` Thiết kế kiến trúc 3 tầng & REST API | Nguyễn Thị Huyền Trang (A/R) | Tuần 5 |
| | | `1.3.3` Thiết kế CSDL SQLite & Bộ dữ liệu mẫu 12 tháng | Nguyễn Thị Huyền Trang (A/R) | Tuần 5 |
| | **1.4 Phát triển sản phẩm & Thuật toán** | `1.4.1` Khởi tạo Database SQLite & Nạp dữ liệu thực nghiệm | Nguyễn Thị Huyền Trang (A/R) | Tuần 6 |
| | | `1.4.2` Phát triển Backend API Thu/Chi & Cảnh báo ngân sách | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Tuần 6 – 7 |
| | | `1.4.3` Cài đặt Module Dự báo (SMA, WMA, EMA, LR) & Bộ tính sai số | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Tuần 7 – 8 |
| | | `1.4.4` Xây dựng Giao diện Web & Biểu đồ trực quan | Ngô Thị Thu Lợi (R), Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Tuần 7 – 8 |
| | **1.5 Kiểm thử & Đánh giá độ chính xác dự báo** | `1.5.1` Kiểm thử chức năng CRUD & Ngưỡng cảnh báo 80% / 100% | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Tuần 9 |
| | | `1.5.2` Thực nghiệm đánh giá MAE, RMSE, MAPE của 4 mô hình | Lê Thúy Hiền (A/R), Nguyễn Thị Huyền Trang (R) | Tuần 9 |
| | | `1.5.3` Thử nghiệm người dùng mẫu (UAT) & Khắc phục lỗi | Ngô Thị Thu Lợi (R), Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Tuần 9 |
| | **1.6 Giám sát, Tài liệu & Bàn giao NCKH** | `1.6.1` Quản lý rủi ro, Họp nhóm & Báo cáo tiến độ EVM | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Tuần 2 – 10 |
| | | `1.6.2` Biên soạn Báo cáo tổng kết đề tài NCKH | Lê Thúy Hiền (A/R), Ngô Thị Thu Lợi (R), Nguyễn Thị Huyền Trang (R) | Tuần 10 |
| | | `1.6.3` Đóng gói kho GitHub & Nghiệm thu sản phẩm | Lê Thúy Hiền (A/R) | Tuần 10 |

---

## 3. Từ Điển WBS (WBS Dictionary)

Bảng dưới đây mô tả chi tiết phạm vi công việc và đầu ra dự kiến cho từng gói công việc cấp 3 (`Work Package`), phục vụ phân công trách nhiệm RACI và kiểm soát tiến độ nghiệm thu.

| Mã WBS | Thành viên phụ trách | Tên gói công việc | Mô tả công việc | Đầu ra dự kiến |
| :---:  | :---: | :---: | :---: | :---: |
| **1.1.1** | Khảo sát nhu cầu chi tiêu sinh viên | Ngô Thị Thu Lợi (R), Lê Thúy Hiền (A) | Thu thập thói quen chi tiêu thực tế của sinh viên lớp `66HTTT1` (nhóm khoản thu: trợ cấp, làm thêm, học bổng; nhóm khoản chi: ăn uống, nhà trọ, đi lại, học tập, giải trí), tần suất ghi chép và nhu cầu nhận cảnh báo ngân sách. | Bảng tổng hợp nhu cầu người dùng & danh mục thu/chi chuẩn hóa. |
| **1.1.2** | Xây dựng Tổng quan, Mục tiêu SMART & Project Charter | Lê Thúy Hiền (A/R) | Xác định bối cảnh, bài toán thực tiễn của đề tài NCKH, thiết lập mục tiêu theo tiêu chí SMART, liệt kê các bên liên quan chính (Stakeholders), các mốc quan trọng và ràng buộc ban đầu của dự án. | Tệp `01_tong_quan_va_muc_tieu.md` và `project_charter.md`. |
| **1.1.3** | Xác định Tuyên bố phạm vi dự án | Ngô Thị Thu Lợi (R), Lê Thúy Hiền (A) | Phân định rõ ranh giới Trong phạm vi (In-Scope: web quản lý thu/chi, cảnh báo 80%/100%, 4 phương pháp dự báo đơn giản) và Ngoài phạm vi (Out-of-Scope: Open Banking, app native, mô hình deep learning), kèm danh mục bàn giao và tiêu chí nghiệm thu. | Tệp `02_tuyen_bo_pham_vi.md` và `scope_statement.md`. |
| **1.2.1** | Xây dựng cây WBS 3 cấp & Từ điển WBS | Lê Thúy Hiền (A/R) | Phân rã toàn bộ phạm vi dự án thành cấu trúc WBS 3 cấp (1 dự án, 6 hạng mục, 19 gói công việc) và mô tả chi tiết từng gói công việc cùng đầu ra tương ứng trong Từ điển WBS. | Tệp `03_wbs_phan_ra_cong_viec.md` và `wbs.md`. |
| **1.2.2** | Lập lịch biểu Gantt & Xác định đường găng | Lê Thúy Hiền (A/R) | Ước lượng thời lượng thực hiện cho 19 gói công việc trong khung 10 tuần, thiết lập mối quan hệ phụ thuộc (Predecessors) và xác định chuỗi đường găng (Critical Path). | Tệp `gantt_chart.md` và bảng tính `gantt_va_ke_hoach.xlsx`. |
| **1.2.3** | Lập ma trận RACI, Kiểm soát phạm vi & Dự toán chi phí | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Ánh xạ vai trò R-A-C-I của 3 thành viên và giảng viên hướng dẫn cho từng gói công việc WBS; xây dựng quy trình tiếp nhận và phê duyệt thay đổi phạm vi (Change Request); ước lượng giờ công (300 giờ) và ngân sách (15.000.000 VNĐ). | Tệp `04_raci_va_kiem_soat_pham_vi.md` và `ke_hoach_chi_phi_nhan_luc.md`. |
| **1.3.1** | Đặc tả yêu cầu nghiệp vụ và chức năng (SRS) | Ngô Thị Thu Lợi (R), Lê Thúy Hiền (A) | Mô tả chi tiết các ca sử dụng (Use Case) và yêu cầu phi chức năng cho 3 phân hệ: Quản lý thu/chi, Cảnh báo vượt ngân sách theo 3 mức (`OK`, `WARNING`, `EXCEEDED`) và Dự báo chi tiêu. | Tài liệu đặc tả yêu cầu (SRS) tổng hợp trong hồ sơ dự án. |
| **1.3.2** | Thiết kế kiến trúc 3 tầng & REST API | Nguyễn Thị Huyền Trang (A/R) | Thiết kế kiến trúc ứng dụng 3 tầng (Frontend Web – Python HTTP REST API – SQLite), định nghĩa các endpoint API (`GET/POST/PUT/DELETE`) cho giao dịch, ngân sách, cảnh báo và dự báo. | Tài liệu thiết kế kiến trúc hệ thống và đặc tả REST API. |
| **1.3.3** | Thiết kế CSDL SQLite & Bộ dữ liệu mẫu 12 tháng | Nguyễn Thị Huyền Trang (A/R) | Thiết kế lược đồ quan hệ 4 bảng (`categories`, `transactions`, `budgets`, `alerts`), ràng buộc khóa ngoại/kiểm tra dữ liệu và xây dựng bộ dữ liệu lịch sử chi tiêu sinh viên 12 tháng phục vụ kiểm thử ngược. | Tệp `schema.sql` và `seed_data.sql`. |
| **1.4.1** | Khởi tạo Database SQLite & Nạp dữ liệu thực nghiệm | Nguyễn Thị Huyền Trang (A/R) | Cài đặt module kết nối CSDL và script tự động tạo bảng, chỉ mục, nạp dữ liệu mẫu 12 tháng trên Python 3 mà không phụ thuộc thư viện ngoài. | Tệp `init_db.py` và `db.py` hoạt động ổn định. |
| **1.4.2** | Phát triển Backend API Thu/Chi & Cảnh báo ngân sách | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Cài đặt HTTP Server, các endpoint CRUD giao dịch, bộ lọc theo tháng/danh mục/từ khóa, thống kê tổng thu/chi và logic đánh giá ngưỡng cảnh báo `80%` (`WARNING`) và `100%` (`EXCEEDED`) theo thời gian thực. | Tệp `server.py` và `budget_service.py`. |
| **1.4.3** | Cài đặt Module Dự báo & Bộ tính chỉ số sai số | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Lập trình 4 thuật toán dự báo chuỗi thời gian đơn giản: `SMA` (`k = 3`), `WMA` (trọng số `[0.2, 0.3, 0.5]`), `EMA` (`alpha = 0.5`), `Linear Regression` (hồi quy tuyến tính đơn) kèm bộ đánh giá `MAE`, `RMSE`, `MAPE` theo phương pháp Walk-forward. | Tệp `forecasting.py` trả về giá trị dự báo, bảng sai số và xếp hạng mô hình tốt nhất. |
| **1.4.4** | Xây dựng Giao diện Web & Biểu đồ trực quan | Ngô Thị Thu Lợi (R), Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Phát triển giao diện Web Responsive cho phép nhập/lọc giao dịch, theo dõi thanh tiến độ ngân sách kèm màu cảnh báo, xem biểu đồ tỷ trọng danh mục và biểu đồ so sánh đường thực tế với 4 đường dự báo. | Giao diện Web Frontend hoàn chỉnh kết nối trực tiếp với Backend API. |
| **1.5.1** | Kiểm thử chức năng CRUD & Ngưỡng cảnh báo | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Xây dựng và thực thi bộ kịch bản kiểm thử tự động (Unit/Integration Test) cho các API giao dịch, thống kê, thiết lập ngân sách và kích hoạt chính xác 3 mức trạng thái cảnh báo (`OK`, `WARNING`, `EXCEEDED`). | Tệp `test_app.py` và biên bản kết quả kiểm thử pass 100% test case. |
| **1.5.2** | Thực nghiệm đánh giá MAE, RMSE, MAPE của 4 mô hình | Lê Thúy Hiền (A/R), Nguyễn Thị Huyền Trang (R) | Chạy thực nghiệm Walk-forward trên chuỗi dữ liệu chi tiêu 12 tháng (tổng chi và theo danh mục), thu thập bảng so sánh `MAE`, `RMSE`, `MAPE` để rút ra kết luận khoa học về phương pháp dự báo phù hợp nhất với đặc thù chi tiêu sinh viên. | Bảng số liệu thực nghiệm và phân tích so sánh độ chính xác 4 phương pháp dự báo. |
| **1.5.3** | Thử nghiệm người dùng mẫu (UAT) & Khắc phục lỗi | Ngô Thị Thu Lợi (R), Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Tổ chức cho sinh viên dùng thử ứng dụng prototype, thu thập phản hồi về tính trực quan của biểu đồ và cảnh báo, rà soát và sửa các lỗi giao diện/nghiệp vụ trước khi đóng gói. | Phiên bản ứng dụng ổn định v1.0 kèm ghi nhận phản hồi UAT. |
| **1.6.1** | Quản lý rủi ro, Họp nhóm & Báo cáo tiến độ EVM | Nguyễn Thị Huyền Trang (R), Lê Thúy Hiền (A) | Nhận diện và theo dõi sổ đăng ký rủi ro (dữ liệu biến động, trễ tiến độ, lỗi công thức), tổ chức họp nhóm định kỳ hàng tuần và đo lường tiến độ bằng chỉ số giá trị thu được (`PV`, `EV`, `AC`, `SPI`, `CPI`). | Bộ tài liệu trong `03_giam_sat_rui_ro/` (`risk_register.md`, `bien_ban_hop.md`, `bao_cao_tien_do.md`). |
| **1.6.2** | Biên soạn Báo cáo tổng kết đề tài NCKH | Lê Thúy Hiền (A/R), Ngô Thị Thu Lợi (R), Nguyễn Thị Huyền Trang (R) | Tổng hợp toàn bộ hồ sơ quản lý dự án, cơ sở lý thuyết 4 thuật toán dự báo, kiến trúc phần mềm và kết quả thực nghiệm đánh giá `MAE`, `RMSE`, `MAPE` thành báo cáo hoàn chỉnh. | Tệp báo cáo tổng kết `baocao_doan.pdf`. |
| **1.6.3** | Đóng gói kho GitHub & Nghiệm thu sản phẩm | Lê Thúy Hiền (A/R) | Kiểm tra tính tuân thủ cấu trúc thư mục `nhom12-66httt1/`, kiểm tra lịch sử commit theo đúng quy chuẩn nhánh nhóm của từng thành viên, loại bỏ tệp rác và thực hiện nộp bài/Pull Request nghiệm thu. | Nhánh `nhom12-66httt1` hoàn chỉnh, sẵn sàng nghiệm thu cùng Giảng viên hướng dẫn. |

---

## 4. Nguyên Tắc Kiểm Soát WBS (Quy Tắc 100%)

1. **Quy tắc 100% (100% Rule):** Tổng hợp 19 gói công việc từ `1.1.1` đến `1.6.3` bao phủ toàn bộ 100% công việc nằm trong phạm vi (`In-Scope`) của đề tài NCKH, bao gồm cả công việc quản lý dự án (`1.1`, `1.2`, `1.6`) và công việc kỹ thuật/nghiên cứu (`1.3`, `1.4`, `1.5`), đồng thời loại trừ hoàn toàn các hạng mục `Out-of-Scope`.
2. **Đơn vị kiểm soát nhỏ nhất:** Mọi công việc phân công theo thành viên, ánh xạ trong ma trận RACI (`04_raci_va_kiem_soat_pham_vi.md`) và theo dõi tiến độ đều phải bám vào đúng mã gói công việc cấp 3 (`1.x.y`) với duy nhất một người giữ vai trò `A` cho mỗi gói.
3. **Cập nhật WBS khi có thay đổi phạm vi:** Mọi đề xuất bổ sung, điều chỉnh hoặc lược bỏ gói công việc sau khi WBS đã được phê duyệt bắt buộc phải đi qua quy trình Yêu cầu thay đổi phạm vi (`Change Request`) trước khi chỉnh sửa tài liệu này và đồng bộ lại các tệp liên quan.
