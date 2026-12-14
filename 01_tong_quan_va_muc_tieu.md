# 01. Tổng Quan Dự Án Và Mục Tiêu (NCKH)

## 1. Thông Tin Chung Về Đề Tài

- **Tên đề tài NCKH:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên, đánh giá độ chính xác của các phương pháp dự báo chi tiêu đơn giản.
- **Nhóm thực hiện:** `nhom12-66httt1` — Lớp học phần: `66HTTT1`
- **Giảng viên hướng dẫn:** Thầy Đỗ Oanh Cường
- **Thành viên tham gia:**
  - Lê Thúy Hiền (MSV: `2451160773`) — Nhóm trưởng (PM)
  - Ngô Thị Thu Lợi (MSV: `2451160806`) — Phân tích nghiệp vụ (BA)
  - Nguyễn Thị Huyền Trang (MSV: `2451160839`) — Lập trình & Kiểm thử (Dev/QA)

---

## 2. Bối Cảnh Và Bài Toán Thực Tiễn Cần Giải Quyết

### 2.1. Bối cảnh thực tế
Đối với sinh viên đại học (đặc biệt là sinh viên sống xa nhà), nguồn thu nhập hàng tháng thường có giới hạn và đến từ trợ cấp gia đình, việc làm thêm bán thời gian hoặc học bổng. Trong khi đó, các khoản chi lại phát sinh liên tục và phân tán như: tiền nhà trọ, điện nước, ăn uống hằng ngày, đi lại, tài liệu học tập và sinh hoạt cá nhân.

Qua thực tế quan sát trong sinh viên lớp `66HTTT1`, đa số bạn trẻ gặp phải các vấn đề:
- Ghi chép chi tiêu rời rạc bằng trí nhớ hoặc ghi chú điện thoại nên không nhìn được bức tranh tổng thể mỗi tháng.
- Thiếu cơ chế nhắc nhở kịp thời khi chi tiêu sắp chạm ngưỡng dự kiến, dẫn đến tình trạng thiếu hụt tài chính vào cuối tháng.
- Các ứng dụng ghi chép phổ biến hiện nay chủ yếu dừng lại ở việc **thống kê lại quá khứ** (đã tiêu bao nhiêu), chưa hỗ trợ **ước lượng/dự báo** mức chi tiêu tháng tiếp theo để sinh viên chủ động điều chỉnh kế hoạch.

### 2.2. Bài toán thực tiễn và hướng nghiên cứu của đề tài
Từ nhu cầu đó, nhóm đặt ra bài toán gồm hai trọng tâm gắn kết chặt chẽ:
1. **Bài toán ứng dụng:** Xây dựng một ứng dụng web gọn nhẹ, dễ sử dụng giúp sinh viên ghi nhận thu/chi theo danh mục, thiết lập hạn mức ngân sách tháng và nhận cảnh báo tự động khi sắp vượt hoặc đã vượt hạn mức.
2. **Bài toán nghiên cứu (NCKH):** Cài đặt và thử nghiệm một số **phương pháp dự báo chuỗi thời gian đơn giản** — phù hợp với dữ liệu chi tiêu ít điểm mẫu của sinh viên — gồm:
   - Trung bình trượt đơn giản (*Simple Moving Average - SMA*)
   - Trung bình trượt có trọng số (*Weighted Moving Average - WMA*)
   - San bằng mũ đơn giản (*Exponential Smoothing - EMA*)
   - Hồi quy tuyến tính đơn (*Linear Regression*)
   
   Sau đó dùng các thước đo sai số phổ biến (`MAE`, `RMSE`, `MAPE`) để so sánh và kết luận phương pháp nào cho kết quả dự báo sát thực tế nhất đối với thói quen chi tiêu của sinh viên.

---

## 3. Mục Tiêu Dự Án Theo Tiêu Chí SMART

Mục tiêu tổng quát của dự án là hoàn thiện một ứng dụng prototype chạy ổn định kèm báo cáo đánh giá các mô hình dự báo chi tiêu đơn giản. Cụ thể theo 5 tiêu chí **SMART**:

| Tiêu chí | Diễn giải áp dụng cho đề tài |
| :--- | :--- |
| **S — Specific (Cụ thể)** | Xây dựng ứng dụng web quản lý thu/chi cá nhân cho sinh viên với 3 chức năng cốt lõi: *(1)* Quản lý giao dịch thu chi, *(2)* Thiết lập ngân sách và cảnh báo tự động theo ngưỡng, *(3)* Dự báo chi tiêu tháng tiếp theo và so sánh độ chính xác giữa 4 phương pháp (SMA, WMA, EMA, Hồi quy tuyến tính). |
| **M — Measurable (Đo lường được)** | - Hoàn thành 100% các chức năng cốt lõi đã cam kết trong phạm vi.<br>- Hệ thống cảnh báo phân loại chính xác 3 trạng thái: An toàn (`< 80%`), Cảnh báo sớm (`80% – < 100%`), Vượt ngân sách (`>= 100%`).<br>- Thực nghiệm tính toán được đầy đủ 3 chỉ số sai số (`MAE`, `RMSE`, `MAPE`) cho cả 4 phương pháp trên bộ dữ liệu chi tiêu tối thiểu **12 tháng**. |
| **A — Achievable (Khả thi)** | Lựa chọn công nghệ vừa sức với sinh viên năm 3 ngành Hệ thống thông tin (Python/Web cơ bản, cơ sở dữ liệu SQLite, các công thức thống kê & dự báo đơn giản không cần AI phức tạp), phù hợp năng lực của 3 thành viên trong nhóm. |
| **R — Relevant (Phù hợp & Thực tiễn)** | Giải quyết trực tiếp khó khăn quản lý tài chính cá nhân của sinh viên hiện nay, đồng thời đáp ứng đúng yêu cầu gắn kết giữa phát triển phần mềm và nghiên cứu khoa học trong học phần. |
| **T — Time-bound (Có thời hạn)** | Hoàn thành toàn bộ dự án trong **10 tuần** theo các mốc chính:<br>- Tuần 1–2: Xác định phạm vi, khảo sát nhu cầu sinh viên.<br>- Tuần 3–5: Lập kế hoạch, thiết kế hệ thống, chuẩn bị dữ liệu mẫu 12 tháng.<br>- Tuần 6–8: Lập trình ứng dụng và cài đặt 4 thuật toán dự báo.<br>- Tuần 9–10: Kiểm thử, đánh giá sai số dự báo và hoàn thiện báo cáo NCKH. |

---

## 4. Sản Phẩm Cốt Lõi Dự Kiến

Khi kết thúc dự án, nhóm dự kiến bàn giao các sản phẩm cốt lõi sau:

1. **Ứng dụng Web Prototype "Quản lý Chi tiêu & Dự báo Sinh viên":**
   - Phân hệ **Quản lý Thu/Chi:** Thêm, sửa, xóa, tìm kiếm giao dịch theo tháng và danh mục; hiển thị biểu đồ tổng quan thu – chi – số dư.
   - Phân hệ **Ngân sách & Cảnh báo:** Đặt hạn mức theo từng danh mục (Ăn uống, Nhà trọ, Đi lại, Học tập, Giải trí, Khác) và tổng tháng; tự động hiện cảnh báo khi chạm mốc `80%` và `100%`.
   - Phân hệ **Dự báo & So sánh:** Hiển thị đường chi tiêu thực tế so với giá trị dự báo của 4 phương pháp, bảng xếp hạng độ chính xác theo `MAE`, `RMSE`, `MAPE` và mức chi dự kiến tháng kế tiếp.
2. **Bộ dữ liệu thực nghiệm chi tiêu sinh viên (12 tháng):** Gồm dữ liệu thu/chi phân loại rõ ràng phục vụ chạy kiểm thử hệ thống và đối chiếu thuật toán.
3. **Bộ tài liệu Quản lý dự án & Báo cáo đánh giá NCKH:** Gồm tuyên bố phạm vi, WBS, ma trận RACI, quy trình kiểm soát thay đổi và báo cáo phân tích kết quả so sánh các phương pháp dự báo.

---

## 5. Danh Sách Các Bên Liên Quan Chính (Stakeholders)

| STT | Bên liên quan | Vai trò trong dự án | Nhu cầu / Mối quan tâm chính | Mức độ ảnh hưởng |
| :-: | :--- | :--- | :--- | :---: |
| 1 | **Giảng viên Đỗ Oanh Cường** | Giảng viên hướng dẫn & Người nghiệm thu | Định hướng phương pháp NCKH đúng trọng tâm, kiểm tra tiến độ, đánh giá chất lượng tài liệu và sản phẩm demo. | Cao |
| 2 | **Lê Thúy Hiền** | Nhóm trưởng (PM) | Đảm bảo cả nhóm phối hợp đúng tiến độ 10 tuần, không trễ hạn các mốc bàn giao và tuân thủ quy chuẩn GitHub. | Cao |
| 3 | **Ngô Thị Thu Lợi** | Phân tích nghiệp vụ (BA) | Hiểu đúng nhu cầu của sinh viên để mô tả chức năng rõ ràng, dễ dùng và kiểm soát không bị phát sinh ngoài phạm vi. | Cao |
| 4 | **Nguyễn Thị Huyền Trang** | Lập trình & Kiểm thử (Dev/QA) | Thiết kế CSDL gọn nhẹ, cài đặt chính xác logic cảnh báo ngân sách, 4 thuật toán dự báo và kiểm thử không lỗi. | Cao |
| 5 | **Sinh viên lớp 66HTTT1 (Nhóm khảo sát / Dùng thử)** | Người dùng mục tiêu (End-users) | Giao diện trực quan, thao tác ghi chép nhanh, cảnh báo dễ nhận biết và gợi ý dự báo sát thực tế chi tiêu sinh viên. | Trung bình |
| 6 | **Khoa / Hội đồng đánh giá NCKH** | Đơn vị đánh giá học thuật | Tính khoa học của phép so sánh các phương pháp dự báo, số liệu minh bạch và khả năng ứng dụng thực tế cho sinh viên. | Trung bình |
