# Sổ Đăng Ký Rủi Ro (Risk Register)

## 1. Thang Đánh Giá Rủi Ro (Risk Matrix)

- **Xác suất xảy ra (Probability - P):** `1` (Rất thấp < 15%), `2` (Thấp 15-30%), `3` (Trung bình 30-50%), `4` (Cao 50-75%), `5` (Rất cao > 75%).
- **Mức độ tác động (Impact - I):** `1` (Không đáng kể), `2` (Nhẹ), `3` (Trung bình), `4` (Nghiêm trọng), `5` (Rất nghiêm trọng).
- **Điểm rủi ro (Risk Score = P × I):**
  - `1 - 4`: **Thấp (Low)** — Theo dõi định kỳ.
  - `5 - 10`: **Trung bình (Medium)** — Có kế hoạch giảm thiểu chủ động.
  - `12 - 25`: **Cao / Nghiêm trọng (High)** — Ưu tiên xử lý ngay và có phương án dự phòng.

---

## 2. Danh Sách Rủi Ro Dự Án

| Mã | Nhóm rủi ro | Mô tả rủi ro | Nguyên nhân | Tác động | P | I | Điểm (P×I) | Mức độ | Chiến lược & Kế hoạch ứng phó | Chủ sở hữu | Trạng thái |
| :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :---: | :--- | :--- | :---: |
| **R01** | Tiến độ | Trùng lịch thi giữa kỳ các môn khác làm chậm tiến độ code tuần 7-8 | Nhóm chỉ có 3 thành viên kiêm nhiệm nhiều môn học | Ảnh hưởng trực tiếp đường găng (1.4.2, 1.4.4) | 4 | 4 | **16** | Cao | **Giảm thiểu:** Chia nhỏ sprint 1 tuần, đẩy phần thiết kế CSDL & dữ liệu mẫu lên tuần 5; dự phòng 3 ngày đệm ở tuần 9 | Lê Thúy Hiền (PM) | Đã kiểm soát |
| **R02** | Dữ liệu & Thuật toán | Sai số `MAPE` của các phương pháp dự báo cao bất thường do khoản chi đột biến | Sinh viên có các khoản chi bất thường (học phí, sửa xe, về quê) | Làm méo kết quả so sánh độ chính xác giữa SMA, WMA, EMA, LR | 4 | 3 | **12** | Cao | **Giảm thiểu:** Tách rõ chi phí cố định (nhà trọ) và chi phí biến đổi; hỗ trợ phân tích cả cấp tổng tháng lẫn từng danh mục | Nguyễn Thị Huyền Trang | Đã xử lý |
| **R03** | Phạm vi | Phát sinh thêm tính năng ngoài kế hoạch (đăng nhập phức tạp, OCR hóa đơn) | Thành viên muốn bổ sung thêm tính năng khi thấy demo chạy tốt | Quá tải 300 giờ công, vỡ kế hoạch tuần 9-10 | 3 | 4 | **12** | Cao | **Né tránh:** Áp dụng chặt `scope_statement.md`; mọi yêu cầu mới đưa vào mục "Hướng phát triển" trong báo cáo | Ngô Thị Thu Lợi (BA) | Đã kiểm soát |
| **R04** | Kỹ thuật | Xung đột môi trường cài đặt thư viện khi chạy demo trên máy giảng viên | Mỗi máy sinh viên dùng phiên bản Python/Node/DB khác nhau | Không chạy được prototype khi nghiệm thu | 3 | 4 | **12** | Cao | **Né tránh:** Xây dựng hoàn toàn trên Python 3 chuẩn + SQLite tích hợp sẵn, không phụ thuộc gói bên thứ ba | Nguyễn Thị Huyền Trang | Đã xử lý |
| **R05** | Cảnh báo | Cảnh báo vượt ngân sách kích hoạt sai hoặc trễ khi sửa/xóa giao dịch | Logic cộng dồn không tính lại theo tháng và danh mục khi cập nhật | Người dùng nhận cảnh báo sai hạn mức | 2 | 4 | **8** | Trung bình | **Giảm thiểu:** Tính toán trực tiếp bằng truy vấn tổng hợp trên SQLite và viết unit test riêng cho ngưỡng 79%, 80%, 100% | Nguyễn Thị Huyền Trang | Đã kiểm soát |
| **R06** | Git/GitHub | Lỡ commit nhầm vào nhánh `main` hoặc đưa tệp rác (`__pycache__`, `.db` tạm) lên repo | Chưa quen quy trình Fork & Branching | Vi phạm quy chuẩn nộp bài học phần | 2 | 4 | **8** | Trung bình | **Giảm thiểu:** Chỉ định rõ `git add nhom12-66httt1/`, kiểm tra `git status` trước khi commit, cấu hình `.gitignore` chuẩn | Lê Thúy Hiền (PM) | Đang theo dõi |
| **R07** | Giao tiếp | Chậm đồng bộ giữa tài liệu đặc tả BA và giao diện Frontend | Cập nhật API hoặc trường dữ liệu nhưng không báo kịp | Phải sửa lại UI ở tuần 8 | 2 | 3 | **6** | Trung bình | **Giảm thiểu:** Họp đồng bộ hàng tuần, chốt hợp đồng JSON API từ tuần 5 | Ngô Thị Thu Lợi (BA) | Đã đóng |
| **R08** | Nhân sự | Một thành viên bị ốm hoặc mất kết nối đột xuất trong giai đoạn nước rút | Thời tiết, sức khỏe cá nhân | Thiếu người rà soát báo cáo tuần 10 | 1 | 4 | **4** | Thấp | **Chấp nhận & Dự phòng:** Tài liệu lưu trên GitHub và Google Drive chung; các thành viên nắm chéo đầu việc của nhau | Lê Thúy Hiền (PM) | Đang theo dõi |
| **R09** | Nhân lực & Tải công việc | Điểm đơn rủi ro (SPOF) và quá tải Dev/QA (`141.72 giờ` / `105.0 giờ` khả dụng) ở giai đoạn `1.4` | Chỉ 1 thành viên thành thạo Python Backend & SQLite (`SK-03`, `SK-04`) và gánh 12 gói R | Nguy cơ tắc nghẽn API, module dự báo và trễ đường găng tuần 6–8 | 4 | 4 | **16** | Cao | **Giảm thiểu & Hỗ trợ chéo:** Giữ nguyên RACI, phân bổ BA/PM hỗ trợ `37.00 giờ` ở `1.3.3`, `1.4.4`, `1.5.1–1.5.3`, `1.6.1–1.6.2` để đưa tải thực tế về `104.72 giờ` | Nguyễn Thị Huyền Trang | Đang theo dõi |