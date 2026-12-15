# Tuyên Bố Phạm Vi Dự Án (Scope Statement)

## 1. Mục Đích Tài Liệu
Tài liệu này xác định ranh giới phạm vi sản phẩm (Product Scope) và phạm vi công việc (Project Scope) cho dự án **"Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên, đánh giá độ chính xác của các phương pháp dự báo chi tiêu đơn giản"**, nhằm tránh hiện tượng phình phạm vi (Scope Creep) trong 10 tuần triển khai.

---

## 2. Phạm Vi Sản Phẩm (In-Scope)

### 2.1. Phân hệ Quản lý thu chi sinh viên
- Ghi nhận giao dịch thu nhập (tiền trợ cấp, lương làm thêm, học bổng...) và chi tiêu (ăn uống, nhà trọ, đi lại, học tập, giải trí, khác).
- Thêm, sửa, xóa và lọc giao dịch theo tháng, danh mục, loại giao dịch hoặc từ khóa mô tả.
- Thống kê tổng thu, tổng chi, số dư hiện tại và tỷ trọng chi tiêu theo từng danh mục.

### 2.2. Phân hệ Thiết lập & Cảnh báo vượt ngân sách
- Cho phép thiết lập hạn mức ngân sách hàng tháng cho từng danh mục chi tiêu và ngân sách tổng.
- Tự động tính toán phần trăm đã sử dụng theo thời gian thực ngay khi phát sinh giao dịch mới.
- Hiển thị trạng thái cảnh báo 3 mức:
  - **An toàn (`OK`):** Chi tiêu < 80% hạn mức.
  - **Cảnh báo sớm (`WARNING`):** Chi tiêu từ 80% đến < 100% hạn mức.
  - **Vượt ngân sách (`EXCEEDED`):** Chi tiêu >= 100% hạn mức.
- Ghi nhận lịch sử cảnh báo trong hệ thống để người dùng theo dõi.

### 2.3. Phân hệ Dự báo & Đánh giá độ chính xác phương pháp dự báo
- Triển khai 4 phương pháp dự báo chuỗi thời gian đơn giản trên dữ liệu chi tiêu lịch sử theo tháng (và theo danh mục):
  1. **SMA (Simple Moving Average - Trung bình trượt đơn giản, k = 3 tháng).**
  2. **WMA (Weighted Moving Average - Trung bình trượt có trọng số, trọng số [0.2, 0.3, 0.5]).**
  3. **EMA (Exponential Smoothing - San bằng mũ đơn giản, alpha = 0.5).**
  4. **Linear Regression (Hồi quy tuyến tính đơn theo xu hướng thời gian).**
- Thực hiện kiểm thử ngược (Backtesting / Walk-forward validation) trên chuỗi dữ liệu lịch sử để tính toán 3 chỉ số đo lường độ chính xác:
  - **MAE** (Mean Absolute Error - Sai số tuyệt đối trung bình, đơn vị VNĐ).
  - **RMSE** (Root Mean Squared Error - Căn bậc hai sai số bình phương trung bình, đơn vị VNĐ).
  - **MAPE** (Mean Absolute Percentage Error - Phần trăm sai số tuyệt đối trung bình, đơn vị %).
- Tự động xếp hạng phương pháp có độ chính xác tốt nhất (dựa trên MAPE/MAE thấp nhất) và trực quan hóa đường thực tế so với đường dự báo.

### 2.4. Bộ hồ sơ Quản lý dự án CNTT
- Project Charter & Scope Statement (`01_project_charter/`).
- Sơ đồ WBS, Biểu đồ Gantt (`.xlsx` và `.md`), Kế hoạch chi phí và nhân lực (`02_ke_hoach/`).
- Sổ đăng ký rủi ro, Biên bản họp nhóm, Báo cáo tiến độ (`03_giam_sat_rui_ro/`).
- Báo cáo tổng kết đồ án (`baocao_doan.pdf`).

---

## 3. Ngoài Phạm Vi (Out-of-Scope)
- Không tích hợp kết nối trực tiếp API ngân hàng thật (Open Banking / VietQR tự động đồng bộ sao kê).
- Không triển khai ứng dụng di động native (Android/iOS); chỉ cung cấp ứng dụng Web Responsive chạy trên trình duyệt máy tính và điện thoại.
- Không sử dụng các mô hình học sâu (LSTM, Transformer) vì vượt quá định hướng "các phương pháp dự báo chi tiêu đơn giản" của đề tài.
- Không triển khai hệ thống phân quyền đa doanh nghiệp hoặc cổng thanh toán trực tuyến.

---

## 4. Sản Phẩm Bàn Giao (Deliverables)

| Mã | Sản phẩm bàn giao | Định dạng | Người phụ trách |
| :-: | :--- | :--- | :--- |
| D1 | Tôn chỉ dự án & Tuyên bố phạm vi | Markdown (`.md`) | Lê Thúy Hiền, Ngô Thị Thu Lợi |
| D2 | Sơ đồ phân rã công việc (WBS) & Lịch biểu Gantt | Markdown (`.md`), Excel (`.xlsx`) | Lê Thúy Hiền |
| D3 | Kế hoạch chi phí, nhân lực & RACI | Markdown (`.md`), Excel (`.xlsx`) | Nguyễn Thị Huyền Trang |
| D4 | Sổ đăng ký rủi ro, Biên bản họp & Báo cáo tiến độ | Markdown (`.md`) | Nguyễn Thị Huyền Trang, Lê Thúy Hiền |
| D5 | Cơ sở dữ liệu & Dữ liệu mẫu chi tiêu 12 tháng | SQL / Python (`.sql`, `.py`) | Nguyễn Thị Huyền Trang |
| D6 | Mã nguồn Backend API & Module dự báo | Python 3 (`.py`) | Nguyễn Thị Huyền Trang |
| D7 | Giao diện Web Demo & Biểu đồ trực quan | HTML / CSS / JS | Ngô Thị Thu Lợi, Nguyễn Thị Huyền Trang |
| D8 | Báo cáo tổng kết đồ án | PDF (`baocao_doan.pdf`) | Cả nhóm |

---

## 5. Tiêu Chí Nghiệm Thu (Acceptance Criteria)
1. Cấu trúc thư mục `nhom12-66httt1/` tuân thủ đúng quy chuẩn của kho lưu trữ học phần.
2. Toàn bộ tài liệu quản lý dự án đầy đủ, logic nhất quán giữa WBS, Gantt, chi phí, nhân lực và rủi ro.
3. Ứng dụng demo khởi chạy được bằng một lệnh đơn giản trên môi trường Python 3 chuẩn mà không lỗi.
4. Kết quả đánh giá 4 phương pháp dự báo hiển thị đầy đủ giá trị `MAE`, `RMSE`, `MAPE` và biểu đồ so sánh rõ ràng.
5. CRUD thu/chi, lọc dữ liệu theo tháng/danh mục/từ khóa hoạt động chính xác.
6. Giao diện responsive hiển thị đầy đủ trên máy tính và điện thoại.
7. Walk-forward validation được thực hiện với dữ liệu 12 tháng; MAPE được xử lý hợp lý khi giá trị thực tế bằng 0.
