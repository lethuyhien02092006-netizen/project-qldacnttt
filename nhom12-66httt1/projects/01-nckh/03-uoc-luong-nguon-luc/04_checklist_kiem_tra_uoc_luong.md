# CHECKLIST KIỂM TRA ĐỘ TIN CẬY ƯỚC LƯỢNG & SẴN SÀNG QUẢN TRỊ DỰ ÁN

## 1. Mục Đích & Nguyên Tắc Checklist

* **Đề tài NCKH:** Xây dựng ứng dụng quản lý chi tiêu & cảnh báo vượt ngân sách cho sinh viên, đánh giá độ chính xác của các phương pháp dự báo chi tiêu đơn giản.
* **Nhóm thực hiện:** `nhom12-66httt1` (Lớp học phần: `66HTTT1`)
* **Mục đích:** Bộ checklist kiểm tra (`Estimation Quality Checklist`) nhằm rà soát tính hợp lý, khoa học và khả thi của toàn bộ các ước lượng nỗ lực (PERT), ngân sách, phân bổ nhân sự và quản trị rủi ro trước khi đưa vào thực thi chính thức. Giúp nhóm tránh lỗi **lạc quan tếu (Optimism Bias)** và đảm bảo bám sát các ràng buộc dự án (10 tuần, 3 thành viên, 300 giờ công, 15 triệu VNĐ).

---

## 2. Bảng Checklist Kiểm Tra Độ Tin Cậy Ước Lượng (5 Nhóm Tiêu Chí)

| STT | Nhóm tiêu chí kiểm tra | Nội dung kiểm tra chi tiết | Trạng thái | Ghi chú & Đối chiếu thực tế |
| :---: | :--- | :--- | :---: | :--- |
| **I** | **Phạm vi & WBS (Scope & WBS Alignment)** | | | |
| 1.1 | Quy tắc 100% WBS | Toàn bộ 19 gói công việc (`1.1.1` – `1.6.3`) đã bao phủ 100% phạm vi NCKH chưa? | **Đạt** | Khớp 1-1 với Từ điển WBS và các tệp trong `01-pham-vi-du-an/`. |
| 1.2 | Phân rã gói công việc | Các gói việc có đủ nhỏ để giao việc, ước lượng và nghiệm thu độc lập không? | **Đạt** | Thời lượng mỗi gói dao động từ 8 đến 24 giờ công, phù hợp với sprint/tuần. |
| 1.3 | Loại trừ Out-of-Scope | Đã loại bỏ hoàn toàn các hạng mục ngoài phạm vi (Open Banking, Deep Learning...) khỏi ước lượng chưa? | **Đạt** | Không tính nỗ lực cho các hạng mục Out-of-Scope. |
| **II** | **Phương pháp ước lượng PERT & Nỗ lực (Effort & PERT Estimates)** | | | |
| 2.1 | Công thức 3 điểm PERT | Đã áp dụng đúng công thức $E = (O + 4M + P)/6$ cho tất cả 19 gói việc chưa? | **Đạt** | Kiểm chứng toàn bộ giá trị kỳ vọng $E$ tại tệp `02_bang_uoc_luong_pert_wbs.md`. |
| 2.2 | Ràng buộc cận PERT | Các giá trị Lạc quan ($O$), Có khả năng nhất ($M$), Bi quan ($P$) thỏa mãn $O \le M \le P$ không? | **Đạt** | 100% gói việc tuân thủ ràng buộc kỹ thuật. |
| 2.3 | Độ lệch chuẩn & Cờ rủi ro | Đã nhận diện đúng các gói việc có $\sigma \ge 2.0$ (gói backend, thuật toán, báo cáo) để gán cờ rủi ro Cao chưa? | **Đạt** | Đã gắn cờ và lập phương án dự phòng thời gian tại tệp `02`. |
| 2.4 | Tổng hợp Bottom-Up | Tổng nỗ lực kỳ vọng toàn dự án (`244.31 giờ`) đã được cộng dồn chính xác từ dưới lên chưa? | **Đạt** | Khớp tuyệt đối với số liệu tổng hợp giai đoạn. |

