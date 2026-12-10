# ĐÁNH GIÁ, CÂN BẰNG NGUỒN LỰC VÀ QUẢN LÝ ĐIỂM NGHẼN (RESOURCE LEVELING & BALANCING)

## 1. Mục Đích Và Phương Pháp Đánh Giá
- **Đề tài NCKH:** Xây dựng ứng dụng quản lý chi tiêu & cảnh báo vượt ngân sách cho sinh viên, đánh giá độ chính xác của các phương pháp dự báo chi tiêu đơn giản.
- **Nhóm thực hiện:** `nhom12-66httt1` (Lớp học phần: `66HTTT1`)
- **Thành viên:** Lê Thúy Hiền (PM), Ngô Thị Thu Lợi (BA), Nguyễn Thị Huyền Trang (Dev/QA).
- **Mục tiêu tệp:** Đối chiếu Nhu cầu công việc (`Demand`) từ bảng ước lượng PERT (tệp `02`) với Quỹ giờ khả dụng thực tế (`Capacity`) (tệp `01`), nhận diện điểm nghẽn, rủi ro điểm đơn (SPOF) và đề xuất giải pháp san bằng nguồn lực (`Resource Leveling` & `Resource Smoothing`) trong 10 tuần.

---

## 2. Đối Chiếu Cung - Cầu Theo Tuần (Demand vs. Capacity Analysis)
- **Tổng nỗ lực cơ sở (Demand):** `244.31 giờ` + Quỹ dự phòng `15%` (`36.65 giờ`) = Tổng nhu cầu dự kiến `~280.96 giờ`.
- **Quỹ giờ khả dụng thực tế (Capacity):** `307.50 giờ` (đã trừ lịch học và Tuần 5, Tuần 10 thi cử, áp dụng Focus Factor = 0.75).
- **Tỷ lệ sử dụng trung bình:** `97.9%` — Cân bằng tuyệt đối so với ràng buộc định mức `300 giờ công` của dự án.
- **Các tuần quá tải & Giải pháp:**
  - Tuần 5 (Thi giữa kỳ) & Tuần 10 (Thi cuối kỳ): Tải công việc cao kết hợp lịch thi. Đã áp dụng nguyên tắc *Fast-Tracking* (làm trước tiến độ) và phân rã báo cáo NCKH rải đều từ Tuần 2 đến Tuần 9.
  - Tuần 7–8 (Cao điểm Backend & Thuật toán dự báo): Áp dụng hỗ trợ chéo (PM & BA hỗ trợ test và tài liệu hóa cho Dev).

---

## 3. Phân Tích Điểm Nghẽn & Rủi Ro Điểm Đơn (SPOF)
1. **Rủi ro điểm đơn về nhân sự (SPOF):** 
   - Chỉ có thành viên **Nguyễn Thị Huyền Trang** (Dev/QA) đạt mức độ chuyên sâu về lập trình Python Backend và SQLite (`SK-03`, `SK-04`).
   - *Biện pháp giảm thiểu:* Thực hiện *Pair Programming* và *Code Review* định kỳ hàng tuần cùng PM và BA; chuẩn hóa tài liệu thiết kế API và CSDL để mọi thành viên có thể đọc hiểu và hỗ trợ khi cần thiết.
2. **Điểm nghẽn thời gian:**
   - Trùng lặp giữa lịch thi cử và các mốc bàn giao kỹ thuật (Tuần 5 và Tuần 10).
   - *Biện pháp giảm thiểu:* Tận dụng quỹ dự phòng thời gian và đẩy nhanh các công việc phân tích, thiết kế ở Tuần 4.

---

## 4. Giải Pháp Cân Bằng Nguồn Lực (`Resource Leveling & Smoothing`)
- **San bằng nguồn lực (Resource Smoothing):** Dịch chuyển các gói công việc linh hoạt sang các tuần có tỷ lệ tải thấp.
- **Sử dụng quỹ dự phòng (Contingency Reserve):** Phân bổ hợp lý quỹ dự phòng 15% nỗ lực cho các module thuật toán dự báo phức tạp (`1.4.3`).
- **Hỗ trợ chéo (Cross-Functional Support):** PM và BA tham gia hỗ trợ kiểm thử tự động và chuẩn hóa dữ liệu mẫu `seed_data.sql`.

---

## 5. Kết Luận
Kế hoạch nguồn lực của nhóm `nhom12-66httt1` hoàn toàn khả thi, kiểm soát chặt chẽ các điểm nghẽn và rủi ro SPOF, đảm bảo hoàn thành xuất sắc đề tài NCKH đúng hạn trong 10 tuần.
