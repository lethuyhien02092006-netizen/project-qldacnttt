# Tổng Hợp Biên Bản Họp Nhóm (Meeting Minutes)

## Biên Bản Số 01 — Khởi Động Dự Án & Chốt Phạm Vi (Tuần 01)
- **Thời gian:** 20:00 – 21:15, Tuần 01
- **Hình thức:** Họp trực tiếp kết hợp Google Meet
- **Thành phần tham dự:** Lê Thúy Hiền (PM), Ngô Thị Thu Lợi (BA), Nguyễn Thị Huyền Trang (Dev/QA) — *Đủ 3/3*
- **Nội dung chính:**
  1. Thống nhất tên đề tài và mục tiêu SMART theo hướng dẫn của giảng viên Đỗ Oanh Cường.
  2. Phân công vai trò: Hiền (PM), Lợi (BA), Trang (Dev/QA).
  3. Thống nhất kiến trúc nhẹ (Python 3 + SQLite + Web thuần) để tránh rủi ro cài đặt môi trường.
- **Quyết định & Hành động:**
  - Hiền hoàn thành `project_charter.md` và tạo nhánh `nhom12-66httt1` trước cuối tuần 2.
  - Lợi khảo sát nhanh 15 sinh viên 66HTTT1 về thói quen chi tiêu.

---

## Biên Bản Số 02 — Rà Soát WBS, Gantt & Thiết Kế Dữ Liệu (Tuần 03)
- **Thời gian:** 20:00 – 21:30, Tuần 03
- **Thành phần tham dự:** Đủ 3/3 thành viên
- **Nội dung chính:**
  1. Thông qua sơ đồ WBS 6 nhánh (19 gói công việc) và đường găng 10 tuần.
  2. Chốt ngân sách quy đổi 15.000.000 VNĐ (300 giờ công + dự phòng 5%).
  3. Thống nhất bộ 6 danh mục chi tiêu chuẩn của sinh viên: *Ăn uống, Nhà trọ & Điện nước, Đi lại, Học tập, Giải trí & Mua sắm, Y tế & Khác*.
  4. Chốt 4 thuật toán dự báo đánh giá: `SMA (k=3)`, `WMA`, `EMA (alpha=0.5)`, `Linear Regression`.
- **Quyết định & Hành động:**
  - Trang chuẩn bị bộ dữ liệu chi tiêu mô phỏng thực tế 12 tháng (tối thiểu 180 giao dịch) để đủ mẫu kiểm thử walk-forward.

---

## Biên Bản Số 03 — Kiểm Tra Tiến Độ Giữa Kỳ & Tích Hợp Demo (Tuần 07)
- **Thời gian:** 19:30 – 21:00, Tuần 07
- **Thành phần tham dự:** Đủ 3/3 thành viên
- **Nội dung chính:**
  1. Nghiệm thu nội bộ Database SQLite và các REST API CRUD giao dịch, ngân sách.
  2. Thảo luận xử lý rủi ro **R02** (sai số MAPE tăng ở tháng đóng học phí/tiền trọ): thống nhất bổ sung bộ lọc theo từng danh mục trong màn hình Dự báo để sinh viên đánh giá riêng chi phí biến đổi như *Ăn uống* hoặc *Đi lại*.
  3. Rà soát trạng thái cảnh báo 3 mức: `<80%` (An toàn), `80%–<100%` (Cảnh báo sớm), `>=100%` (Vượt ngân sách).
- **Quyết định & Hành động:**
  - Lợi và Trang ghép giao diện Frontend với API trong tuần 8.
  - Hiền cập nhật báo cáo EVM tuần 7.

---

## Biên Bản Số 04 — Nghiệm Thu Kiểm Thử, Kết Quả Dự Báo & Chốt Hồ Sơ (Tuần 09)
- **Thời gian:** 20:00 – 21:45, Tuần 09
- **Thành phần tham dự:** Đủ 3/3 thành viên
- **Nội dung chính:**
  1. Chạy toàn bộ bộ kiểm thử tự động cho CRUD, tính toán cảnh báo ngân sách và công thức `MAE`, `RMSE`, `MAPE`.
  2. Phân tích kết quả thực nghiệm dự báo trên 12 tháng dữ liệu mẫu: nhận xét ưu/nhược điểm từng phương pháp khi chi tiêu có xu hướng tăng nhẹ đầu năm học và biến động theo kỳ.
  3. Rà soát cấu trúc thư mục `nhom12-66httt1/` đối chiếu 100% với `README.md` của kho lưu trữ.
- **Quyết định & Hành động:**
  - Cả nhóm hoàn thiện `baocao_doan.pdf` và kiểm tra lần cuối trước khi mở Pull Request nộp bài ở tuần 10.
