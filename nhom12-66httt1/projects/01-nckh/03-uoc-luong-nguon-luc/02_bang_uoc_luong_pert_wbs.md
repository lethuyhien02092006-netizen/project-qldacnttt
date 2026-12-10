# BẢNG ƯỚC LƯỢNG PERT CHO WBS CẤP 3, TỔNG HỢP BOTTOM-UP VÀ DỰ TOÁN NGUỒN LỰC

## 1. Thông Tin Chung Và Phương Pháp Áp Dụng

- **Đề tài NCKH:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên, đánh giá độ chính xác của các phương pháp dự báo chi tiêu đơn giản.
- **Nhóm thực hiện:** `nhom12-66httt1` — Lớp học phần: `66HTTT1`
- **Người thực hiện chính (R):** Nguyễn Thị Huyền Trang (MSV: `2451160839`) — Dev/QA
- **Người phê duyệt (A):** Lê Thúy Hiền (MSV: `2451160773`) — Nhóm trưởng (PM)
- **Tham vấn (C):** Ngô Thị Thu Lợi (MSV: `2451160806`) — Phân tích nghiệp vụ (BA)
- **Phạm vi áp dụng:** 100% gói công việc `In-Scope` ở WBS Cấp 3 (`1.1.1` – `1.6.3`, tổng 19 gói việc), loại trừ hoàn toàn các hạng mục `Out-of-Scope`.
- **Công thức PERT 3 điểm (đơn vị: giờ công / `person-hours`):**
  - Giá trị kỳ vọng: `E = (O + 4*M + P) / 6` (thỏa mãn ràng buộc `O <= M <= P`).
  - Độ lệch chuẩn (mức độ bất định): `sigma = (P - O) / 6`.
  - Ngưỡng cảnh báo rủi ro tiến độ: các gói có `sigma >= 2.00` (hoặc chênh lệch `P - O` lớn) được gắn cờ **Cao** để ưu tiên theo dõi và dự phòng.

---

## 2. Bảng Ước Lượng PERT Cho 100% Gói Công Việc WBS Cấp 3 (Khớp 1-1 GitHub Issues)

| Mã WBS / `#Issue` | Gói công việc (Work Package) | Người phụ trách (`R/A`) | `O` (giờ) | `M` (giờ) | `P` (giờ) | `E` (giờ) | `sigma` (giờ) | Cơ sở ước lượng (Basis of Estimates) | Cảnh báo rủi ro |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| `1.1.1` (`#1`) | Khảo sát nhu cầu chi tiêu sinh viên | Lợi (`R`) / Hiền (`A`) | 6 | 8 | 12 | **8.33** | 1.00 | Soạn Google Form khảo sát, thu thập & làm sạch dữ liệu phản hồi lớp `66HTTT1` | Bình thường |
| `1.1.2` (`#2`) | Xây dựng Tổng quan, Mục tiêu SMART & Project Charter | Hiền (`A/R`) | 6 | 8 | 10 | **8.00** | 0.67 | Soạn 2 tài liệu khởi tạo, rà soát 5 tiêu chí SMART và 6 bên liên quan | Bình thường |
| `1.1.3` (`#3`) | Xác định Tuyên bố phạm vi dự án (`In/Out-of-Scope`) | Lợi (`R`) / Hiền (`A`) | 6 | 8 | 12 | **8.33** | 1.00 | Phân định 6 nhóm In-Scope, 5 Out-of-Scope, ràng buộc & tiêu chí nghiệm thu | Bình thường |
| `1.2.1` | Xây dựng cây WBS 3 cấp & Từ điển WBS | Hiền (`A/R`) | 6 | 8 | 10 | **8.00** | 0.67 | Phân rã 6 giai đoạn, 19 gói việc cấp 3 (Quy tắc 100%) và viết Từ điển WBS | Bình thường |
| `1.2.2` (`#4`) | Lập lịch biểu Gantt & Xác định đường găng | Hiền (`A/R`) | 6 | 8 | 12 | **8.33** | 1.00 | Xác định phụ thuộc 19 gói việc trong khung 10 tuần trên Markdown & Excel | Bình thường |
| `1.2.3` (`#5`) | Lập RACI, Kiểm soát phạm vi & Dự toán chi phí | Trang (`R`) / Hiền (`A`) | 6 | 8 | 10 | **8.00** | 0.67 | Ánh xạ RACI 19 gói việc, quy trình Change Request 5 bước & dự toán 15 triệu | Bình thường |
| `1.3.1` (`#6`) | Đặc tả yêu cầu nghiệp vụ và chức năng (`SRS`) | Lợi (`R`) / Hiền (`A`) | 10 | 14 | 18 | **14.00** | 1.33 | Mô tả chi tiết Use Case cho 3 phân hệ: Thu/Chi, Cảnh báo `80%`/`100%`, Dự báo | Bình thường |
| `1.3.2` (`#7`) | Thiết kế kiến trúc 3 tầng & REST API | Trang (`A/R`) | 8 | 12 | 16 | **12.00** | 1.33 | Thiết kế kiến trúc Web–Python–SQLite và đặc tả các endpoint CRUD/Cảnh báo/Dự báo | Bình thường |
| `1.3.3` (`#8`) | Thiết kế CSDL SQLite & Bộ dữ liệu mẫu 12 tháng | Trang (`A/R`) | 10 | 14 | 20 | **14.33** | 1.67 | Thiết kế 4 bảng (`schema.sql`) và chuẩn hóa/làm sạch dữ liệu thu-chi 12 tháng | Trung bình |
| `1.4.1` (`#9`) | Khởi tạo Database SQLite & Nạp dữ liệu thực nghiệm | Trang (`A/R`) | 6 | 8 | 10 | **8.00** | 0.67 | Viết `init_db.py`, `db.py` và kiểm tra toàn vẹn khóa ngoại/dữ liệu 12 tháng | Bình thường |
| `1.4.2` | Phát triển Backend API Thu/Chi & Cảnh báo ngân sách | Trang (`R`) / Hiền (`A`) | 14 | 18 | 26 | **18.67** | 2.00 | Cài đặt `server.py`, `budget_service.py`, bộ lọc và 3 mức `OK`/`WARNING`/`EXCEEDED` | **Cao** |
| `1.4.3` | Cài đặt Module Dự báo (`SMA`, `WMA`, `EMA`, `LR`) & Sai số | Trang (`R`) / Hiền (`A`) | 16 | 22 | 32 | **22.67** | 2.67 | Lập trình 4 thuật toán + Walk-forward (`MAE`, `RMSE`, `MAPE`) theo tổng & danh mục | **Cao** |
| `1.4.4` | Xây dựng Giao diện Web & Biểu đồ trực quan | Lợi (`R`), Trang (`R`) / Hiền (`A`) | 18 | 24 | 32 | **24.33** | 2.33 | Dựng giao diện Web Responsive, thanh tiến độ ngân sách & biểu đồ so sánh 4 mô hình | **Cao** |
| `1.5.1` | Kiểm thử chức năng CRUD & Ngưỡng cảnh báo `80%`/`100%` | Trang (`R`) / Hiền (`A`) | 8 | 10 | 14 | **10.33** | 1.00 | Viết kịch bản tự động `test_app.py` (100% pass) và sửa lỗi (bug fixing) API | Bình thường |
| `1.5.2` | Thực nghiệm đánh giá `MAE`, `RMSE`, `MAPE` của 4 mô hình | Hiền (`A/R`), Trang (`R`) | 10 | 14 | 20 | **14.33** | 1.67 | Chạy Walk-forward trên chuỗi 12 tháng, xuất bảng xếp hạng và phân tích kết quả | Trung bình |
| `1.5.3` | Thử nghiệm người dùng mẫu (`UAT`) & Khắc phục lỗi | Lợi (`R`), Trang (`R`) / Hiền (`A`) | 8 | 12 | 18 | **12.33** | 1.67 | Cho sinh viên `66HTTT1` dùng thử, tổng hợp phản hồi và sửa lỗi (bug fixing) UI | Trung bình |
| `1.6.1` | Quản lý rủi ro, Họp nhóm & Báo cáo tiến độ EVM | Trang (`R`), Hiền (`A`) | 12 | 15 | 20 | **15.33** | 1.33 | Công việc xuyên suốt: họp nhóm 10 tuần (`1.5h/tuần`), cập nhật rủi ro & `PV/EV/AC/SPI/CPI` | Bình thường |
| `1.6.2` | Biên soạn Báo cáo tổng kết NCKH & Slide bảo vệ | Hiền (`A/R`), Lợi (`R`), Trang (`R`) | 16 | 20 | 28 | **20.67** | 2.00 | Tổng hợp hồ sơ QLDA, cơ sở lý thuyết, kết quả thực nghiệm (`baocao_doan.pdf`) & slide | **Cao** |
| `1.6.3` | Đóng gói kho GitHub & Nghiệm thu sản phẩm | Hiền (`A/R`) | 6 | 8 | 12 | **8.33** | 1.00 | Kiểm tra cấu trúc thư mục `nhom12-66httt1`, lịch sử commit, dọn tệp rác & nộp bài | Bình thường |

---

## 3. Tổng Hợp Nỗ Lực Từ Dưới Lên (Bottom-Up Rollup Theo Milestone)

| Mã WBS Cấp 2 | Giai đoạn / Milestone | Số gói việc | Tổng `E` (giờ công) | Tỷ trọng (%) |
| :---: | :--- | :---: | :---: | :---: |
| `1.1` | Khởi tạo & Xác định phạm vi | 3 | **24.66** | 10.1% |
| `1.2` | Lập kế hoạch quản lý dự án | 3 | **24.33** | 10.0% |
| `1.3` | Phân tích & Thiết kế hệ thống | 3 | **40.33** | 16.5% |
| `1.4` | Phát triển sản phẩm & Thuật toán | 4 | **73.67** | 30.2% |
| `1.5` | Kiểm thử & Đánh giá độ chính xác dự báo | 3 | **36.99** | 15.1% |
| `1.6` | Giám sát, Tài liệu & Bàn giao NCKH | 3 | **44.33** | 18.1% |
| | **TỔNG NỖ LỰC KỲ VỌNG CƠ SỞ (`Tổng E`)** | **19** | **244.31** | **100.0%** |
| | **Quỹ dự phòng rủi ro (`Contingency Reserve` — 15% tổng `E`)** | — | **36.65** | — |
| | **TỔNG NỖ LỰC DỰ KIẾN TOÀN DỰ ÁN** | **19** | **280.96** | *(Đối chiếu với quỹ giờ khả dụng **307.50 giờ** tại tệp `01_co_cau_va_nang_luc_nguon_luc.md`)* |

---

## 4. Ước Lượng Tài Nguyên Phi Nhân Sự & Dự Toán Ngân Sách (RBS Nhóm 1, 2, 3, 4)

| Nhóm RBS | Hạng mục cụ thể | Định mức / Số lượng | Đơn giá quy đổi | Thành tiền (VNĐ) | Ghi chú |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **RBS 1 — Nhân lực (quy đổi giả định)** | Giờ công thực hiện theo tổng `E` (Hiền, Lợi, Trang) | `244.31 giờ` | `52.000 VNĐ/giờ` | **12.704.120** | Quy đổi phục vụ thực hành lập dự toán CNTT |
| **RBS 2 — Hạ tầng tính toán** | 03 Laptop cá nhân (CPU đa nhân, RAM 8–16 GB), chạy cục bộ | `03 máy` / `10 tuần` | `0 VNĐ` | **0** | Không thuê Cloud/GPU do thuật toán nhẹ |
| **RBS 3 — Phần mềm & Dữ liệu** | Python 3, SQLite, VS Code, Git/GitHub Projects, bộ dữ liệu 12 tháng | `03 bộ` + `01 repo` + `01 dataset` | `0 VNĐ` | **0** | 100% phần mềm miễn phí / mã nguồn mở |
| **RBS 4 — Chi phí trực tiếp** | In ấn phiếu khảo sát, tài liệu họp/UAT & đóng quyển `baocao_doan.pdf` | Trọn gói 10 tuần | `200.000 VNĐ` | **200.000** | Chi phí tiền mặt thực tế của nhóm |
| | **Tổng chi phí cơ sở (trước dự phòng)** | | | **12.904.120** | |
| **RBS 4 — Quỹ dự phòng (15%)** | Dự phòng rủi ro kỹ thuật, trượt tiến độ & phát sinh kiểm thử (`15%`) | `15%` × `12.904.120` | — | **1.935.618** | Tách riêng, chỉ giải ngân khi có CR hoặc rủi ro |
| | **TỔNG DỰ TOÁN NGÂN SÁCH DỰ ÁN** | | | **14.839.738** | *(Đạt chuẩn trần `15.000.000 VNĐ`)* |