# Tôn Chỉ Dự Án (Project Charter)

## 1. Thông Tin Chung Dự Án

| Hạng mục | Nội dung |
| :--- | :--- |
| **Tên dự án** | Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên, đánh giá độ chính xác của các phương pháp dự báo chi tiêu đơn giản |
| **Mã dự án** | QLDACNTT-N12-66HTTT1 |
| **Nhóm thực hiện** | `nhom12-66httt1` (Lớp học phần: `66HTTT1`) |
| **Giảng viên hướng dẫn (Sponsor)** | Thầy Đỗ Oanh Cường |
| **Quản trị dự án (PM)** | Lê Thúy Hiền (MSV: 2451160773) |
| **Thời gian thực hiện** | 10 tuần (Từ tuần 01 đến tuần 10 theo lịch học phần) |
| **Ngân sách dự kiến** | 15.000.000 VNĐ (chi phí quy đổi nhân lực, hạ tầng thử nghiệm và tài liệu) |

---

## 2. Lý Do Hình Thành Dự Án (Business Case)

Sinh viên đại học thường có nguồn thu nhập giới hạn (trợ cấp gia đình, làm thêm, học bổng) nhưng lại phát sinh nhiều khoản chi phân tán (ăn uống, nhà trọ, di chuyển, học tập, giải trí). Việc thiếu công cụ theo dõi trực quan và cơ chế cảnh báo sớm dẫn đến tình trạng "cháy túi" cuối tháng.

Bên cạnh đó, các ứng dụng ghi chép chi tiêu truyền thống thường chỉ dừng ở mức thống kê quá khứ mà chưa hỗ trợ dự báo xu hướng chi tiêu tương lai để người dùng chủ động điều chỉnh hành vi. Do đó, nhóm thực hiện đề tài nhằm:
1. Xây dựng một ứng dụng web gọn nhẹ, thân thiện cho sinh viên ghi chép thu/chi, đặt hạn mức ngân sách theo danh mục và nhận cảnh báo sớm khi tiệm cận hoặc vượt ngân sách.
2. Triển khai và thực nghiệm so sánh 4 phương pháp dự báo chuỗi thời gian đơn giản (Simple Moving Average - SMA, Weighted Moving Average - WMA, Exponential Smoothing - EMA, Linear Regression - Hồi quy tuyến tính) trên dữ liệu chi tiêu sinh viên bằng các chỉ số chuẩn (`MAE`, `RMSE`, `MAPE`).

---

## 3. Mục Tiêu Dự Án (Project Objectives - SMART)

- **Specific (Cụ thể):** Hoàn thành bộ hồ sơ quản lý dự án chuẩn và ứng dụng web prototype đầy đủ 3 tầng (Frontend, Backend REST API, Database SQLite) phục vụ quản lý thu/chi, cảnh báo ngân sách và đánh giá mô hình dự báo.
- **Measurable (Đo lường được):**
  - 100% tính năng cốt lõi trong phạm vi hoạt động ổn định và vượt qua kịch bản kiểm thử chức năng.
  - Cảnh báo vượt ngân sách kích hoạt chính xác theo các ngưỡng cấu hình (ngưỡng cảnh báo sớm 80% và ngưỡng vượt 100%).
  - Đánh giá định lượng được sai số (`MAE`, `RMSE`, `MAPE`) của tối thiểu 4 phương pháp dự báo trên tập dữ liệu chi tiêu nhiều tháng.
- **Achievable (Khả thi):** Sử dụng nền tảng công nghệ nhẹ, ít phụ thuộc (Python 3, SQLite, HTML/CSS/JavaScript), phù hợp với năng lực của 3 thành viên trong 10 tuần.
- **Relevant (Phù hợp):** Gắn liền với nhu cầu thực tế của sinh viên lớp 66HTTT1 và yêu cầu học phần Quản lý Dự án CNTT.
- **Time-bound (Có thời hạn):** Bàn giao đầy đủ tài liệu, mã nguồn và báo cáo tổng kết đúng hạn vào tuần 10.

---

## 4. Các Bên Liên Quan Chính (Key Stakeholders)

| STT | Vai trò / Cá nhân | Trách nhiệm / Mối quan tâm | Mức độ ảnh hưởng |
| :-: | :--- | :--- | :-: |
| 1 | Giảng viên Đỗ Oanh Cường | Phê duyệt đề tài, theo dõi tiến độ, nghiệm thu hồ sơ và sản phẩm | Cao |
| 2 | Lê Thúy Hiền (PM) | Điều phối nhóm, lập kế hoạch WBS/Gantt, giám sát tiến độ, báo cáo | Cao |
| 3 | Ngô Thị Thu Lợi (BA) | Khảo sát nhu cầu sinh viên, đặc tả yêu cầu, quản lý phạm vi | Cao |
| 4 | Nguyễn Thị Huyền Trang (Dev/QA) | Thiết kế CSDL, lập trình backend/frontend, ước lượng chi phí, quản lý rủi ro & kiểm thử | Cao |
| 5 | Sinh viên thử nghiệm (Người dùng mẫu) | Dùng thử prototype và phản hồi tính dễ dùng, mức độ hữu ích của cảnh báo | Trung bình |

---

## 5. Các Mốc Quan Trọng (Milestones)

| Mốc | Nội dung bàn giao | Tuần dự kiến |
| :-: | :--- | :-: |
| **M1** | Phê duyệt Project Charter & Scope Statement | Tuần 2 |
| **M2** | Hoàn thiện WBS, Gantt Chart, Kế hoạch chi phí & nhân lực | Tuần 3 |
| **M3** | Hoàn thành phân tích đặc tả yêu cầu & thiết kế CSDL | Tuần 5 |
| **M4** | Hoàn thành Backend API (thu/chi, cảnh báo, thuật toán dự báo) & Frontend Demo | Tuần 8 |
| **M5** | Hoàn tất kiểm thử, đánh giá độ chính xác các mô hình dự báo & Sổ rủi ro | Tuần 9 |
| **M6** | Nộp báo cáo tổng kết (`baocao_doan.pdf`) và nghiệm thu trên GitHub | Tuần 10 |

---

## 6. Rủi Ro Cấp Cao Và Ràng Buộc Ban Đầu

- **Ràng buộc thời gian:** Quỹ thời gian 10 tuần song song với các môn học khác nên cần chia nhỏ gói công việc theo tuần.
- **Ràng buộc dữ liệu:** Dữ liệu chi tiêu thực tế của sinh viên có tính biến động cao (đầu tháng chi nhiều cho tiền trọ/học phí, cuối tháng giảm dần), dễ làm tăng sai số `MAPE` nếu không chuẩn hóa danh mục chi cố định và chi biến đổi.
- **Rủi ro kỹ thuật:** Lệch tiến độ giữa tài liệu quản lý dự án và mã nguồn demo; được kiểm soát qua họp định kỳ hàng tuần và kiểm tra chéo.

---

## 7. Phê Duyệt Tôn Chỉ Dự Án

| Vai trò | Họ và tên | Ngày xác nhận | Trạng thái |
| :--- | :--- | :---: | :---: |
| Quản trị dự án (PM) | Lê Thúy Hiền | Tuần 01 | Đã ký xác nhận |
| Phân tích nghiệp vụ (BA) | Ngô Thị Thu Lợi | Tuần 01 | Đã ký xác nhận |
| Phát triển & Kiểm thử (Dev/QA) | Nguyễn Thị Huyền Trang | Tuần 01 | Đã ký xác nhận |
