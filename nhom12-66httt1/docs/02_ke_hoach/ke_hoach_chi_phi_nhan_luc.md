# Kế Hoạch Chi Phí, Nhân Lực Và Ma Trận RACI

## 1. Kế Hoạch Nhân Lực & Phân Bổ Giờ Công

Dự án được thực hiện bởi **3 thành viên** lớp `66HTTT1` trong thời gian **10 tuần**, mỗi thành viên đóng góp trung bình **10 giờ/tuần** (tổng cộng **300 giờ công**).

| STT | Họ và tên | Mã SV | Vai trò | Số giờ dự kiến | Đơn giá quy đổi (VNĐ/giờ) | Thành tiền (VNĐ) |
| :-: | :--- | :---: | :--- | :---: | :---: | :---: |
| 1 | Lê Thúy Hiền | 2451160773 | Nhóm trưởng (PM) | 100 giờ | 45.000 | 4.500.000 |
| 2 | Ngô Thị Thu Lợi | 2451160806 | Phân tích nghiệp vụ (BA) | 100 giờ | 45.000 | 4.500.000 |
| 3 | Nguyễn Thị Huyền Trang | 2451160839 | Lập trình & Kiểm thử (Dev/QA) | 100 giờ | 45.000 | 4.500.000 |
| **Tổng** | | | **3 nhân sự** | **300 giờ** | | **13.500.000** |

---

## 2. Dự Toán Chi Phí Dự Án (Cost Baseline & Contingency)

| Mã hạng mục | Hạng mục chi phí | Diễn giải | Chi phí dự kiến (VNĐ) | Tỷ trọng |
| :-: | :--- | :--- | :---: | :---: |
| **C1** | Chi phí nhân lực thực hiện | 300 giờ công x 45.000 VNĐ/giờ | 13.500.000 | 90,0% |
| **C2** | Hạ tầng công cụ & phần mềm | Python/SQLite/GitHub/VS Code (mã nguồn mở: 0đ) + chi phí điện/internet thử nghiệm | 500.000 | 3,3% |
| **C3** | In ấn, tài liệu & khảo sát | In báo cáo dự phòng, tài liệu thuyết trình | 250.000 | 1,7% |
| **C4** | Quỹ dự phòng rủi ro (Contingency) | ~5% tổng chi phí trực tiếp để xử lý phát sinh | 750.000 | 5,0% |
| **BAC** | **Tổng ngân sách dự án (Budget at Completion)** | **Tổng cộng toàn dự án** | **15.000.000** | **100%** |

---

## 3. Phân Bổ Ngân Sách Theo Giai Đoạn (Planned Value - PV)

| Tuần | Giai đoạn trọng tâm | Chi phí kế hoạch tuần (VNĐ) | PV Tích lũy (VNĐ) | Tỷ lệ tích lũy |
| :---: | :--- | :---: | :---: | :---: |
| Tuần 1 | Khởi tạo & Khảo sát nhu cầu | 1.100.000 | 1.100.000 | 7,3% |
| Tuần 2 | Phê duyệt Charter & Scope | 1.200.000 | 2.300.000 | 15,3% |
| Tuần 3 | WBS, Gantt, Chi phí & RACI | 1.400.000 | 3.700.000 | 24,7% |
| Tuần 4 | Đặc tả yêu cầu SRS | 1.400.000 | 5.100.000 | 34,0% |
| Tuần 5 | Thiết kế kiến trúc, API & CSDL | 1.600.000 | 6.700.000 | 44,7% |
| Tuần 6 | Xây dựng CSDL & Backend lõi | 1.800.000 | 8.500.000 | 56,7% |
| Tuần 7 | Hoàn thiện Backend & Module dự báo | 1.900.000 | 10.400.000 | 69,3% |
| Tuần 8 | Giao diện Web & Tích hợp biểu đồ | 1.800.000 | 12.200.000 | 81,3% |
| Tuần 9 | Kiểm thử, đánh giá mô hình & UAT | 1.500.000 | 13.700.000 | 91,3% |
| Tuần 10 | Tài liệu báo cáo PDF & Nghiệm thu | 1.300.000 | 15.000.000 | 100,0% |

---

## 4. Ma Trận Phân Công Trách Nhiệm (RACI Matrix)

Quy ước: **R** = Responsible (Thực hiện chính), **A** = Accountable (Chịu trách nhiệm phê duyệt), **C** = Consulted (Tham vấn), **I** = Informed (Được thông báo).

| Gói công việc | Lê Thúy Hiền (PM) | Ngô Thị Thu Lợi (BA) | Nguyễn Thị Huyền Trang (Dev/QA) | GV Đỗ Oanh Cường (Sponsor) |
| :--- | :---: | :---: | :---: | :---: |
| Khởi tạo & Project Charter | **A / R** | C | C | I / Phê duyệt |
| Phân tích yêu cầu & Scope | A | **R** | C | I |
| Lập WBS & Biểu đồ Gantt | **A / R** | C | C | I |
| Ước lượng chi phí & Rủi ro | A | C | **R** | I |
| Thiết kế CSDL & Backend API | I | C | **A / R** | I |
| Thuật toán dự báo & Đánh giá | C | C | **A / R** | I |
| Thiết kế UI & Frontend Demo | A | **R** | **R** | I |
| Kiểm thử chức năng & UAT | A | C | **R** | I |
| Báo cáo tổng kết & Nộp GitHub | **A / R** | **R** | **R** | Nghiệm thu |
