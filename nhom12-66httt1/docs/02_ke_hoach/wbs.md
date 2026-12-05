# Sơ Đồ Phân Rã Công Việc (Work Breakdown Structure - WBS)

## 1. Sơ Đồ Cây WBS Tổng Thể

```mermaid
flowchart TD
    Root["1.0 Dự án Quản lý Chi tiêu & Dự báo Sinh viên"]
    Root --> W1["1.1 Khởi tạo & Phạm vi"]
    Root --> W2["1.2 Lập kế hoạch dự án"]
    Root --> W3["1.3 Phân tích & Thiết kế hệ thống"]
    Root --> W4["1.4 Phát triển sản phẩm & Thuật toán"]
    Root --> W5["1.5 Kiểm thử & Đánh giá dự báo"]
    Root --> W6["1.6 Giám sát, Tài liệu & Bàn giao"]

    W1 --> W11["1.1.1 Khảo sát nhu cầu sinh viên"]
    W1 --> W12["1.1.2 Lập Project Charter"]
    W1 --> W13["1.1.3 Xác định Scope Statement"]

    W2 --> W21["1.2.1 Xây dựng WBS & Từ điển WBS"]
    W2 --> W22["1.2.2 Lập lịch biểu Gantt & Đường găng"]
    W2 --> W23["1.2.3 Ước lượng chi phí & Nhân lực RACI"]

    W3 --> W31["1.3.1 Đặc tả yêu cầu SRS"]
    W3 --> W32["1.3.2 Thiết kế kiến trúc & API"]
    W3 --> W33["1.3.3 Thiết kế CSDL & Dữ liệu mẫu 12 tháng"]

    W4 --> W41["1.4.1 Xây dựng Database SQLite"]
    W4 --> W42["1.4.2 Backend API Thu/Chi & Cảnh báo"]
    W4 --> W43["1.4.3 Module Dự báo (SMA, WMA, EMA, LR)"]
    W4 --> W44["1.4.4 Giao diện Web Frontend & Biểu đồ"]

    W5 --> W51["1.5.1 Kiểm thử chức năng & Cảnh báo"]
    W5 --> W52["1.5.2 Đánh giá MAE, RMSE, MAPE"]
    W5 --> W53["1.5.3 Thử nghiệm người dùng & Sửa lỗi"]

    W6 --> W61["1.6.1 Sổ rủi ro & Báo cáo tiến độ"]
    W6 --> W62["1.6.2 Viết Báo cáo tổng kết PDF"]
    W6 --> W63["1.6.3 Đóng gói GitHub & Nghiệm thu"]
```

---

## 2. Từ Điển WBS (WBS Dictionary)

| Mã WBS | Gói công việc | Mô tả chi tiết công việc | Sản phẩm đầu ra | Người phụ trách | Thời lượng |
| :---: | :--- | :--- | :--- | :--- | :---: |
| **1.1.1** | Khảo sát nhu cầu sinh viên | Thu thập thói quen chi tiêu, danh mục phổ biến và nhu cầu cảnh báo của sinh viên 66HTTT1 | Bảng tổng hợp nhu cầu | Ngô Thị Thu Lợi (BA) | 1 tuần |
| **1.1.2** | Lập Project Charter | Xác định mục tiêu SMART, các bên liên quan, mốc quan trọng và phê duyệt dự án | `project_charter.md` | Lê Thúy Hiền (PM) | 1 tuần |
| **1.1.3** | Xác định Scope Statement | Làm rõ phạm vi trong/ngoài hệ thống, tiêu chí nghiệm thu | `scope_statement.md` | Ngô Thị Thu Lợi (BA) | 1 tuần |
| **1.2.1** | Xây dựng WBS | Phân rã cấu trúc công việc thành 6 nhóm và 19 gói công việc | `wbs.md` | Lê Thúy Hiền (PM) | 0.5 tuần |
| **1.2.2** | Lập lịch biểu Gantt | Ước lượng thời gian, thiết lập quan hệ phụ thuộc và xác định đường găng | `gantt_chart.md`, `gantt_va_ke_hoach.xlsx` | Lê Thúy Hiền (PM) | 0.5 tuần |
| **1.2.3** | Kế hoạch chi phí & nhân lực | Lập ngân sách dự kiến, phân bổ giờ công và ma trận RACI | `ke_hoach_chi_phi_nhan_luc.md` | Nguyễn Thị Huyền Trang | 1 tuần |
| **1.3.1** | Đặc tả yêu cầu (SRS) | Mô tả chi tiết Use Case: quản lý thu chi, cảnh báo 80%/100%, dự báo | Tài liệu đặc tả trong báo cáo | Ngô Thị Thu Lợi (BA) | 1 tuần |
| **1.3.2** | Thiết kế kiến trúc & API | Thiết kế luồng 3 tầng, các endpoint REST API và công thức thuật toán | Thiết kế API & mô hình | Nguyễn Thị Huyền Trang | 1 tuần |
| **1.3.3** | Thiết kế CSDL & Dữ liệu mẫu | Thiết kế bảng `categories`, `transactions`, `budgets`, `alerts` và bộ dữ liệu 12 tháng | `schema.sql`, `seed_data.sql` | Nguyễn Thị Huyền Trang | 1 tuần |
| **1.4.1** | Xây dựng Database SQLite | Tạo script khởi tạo CSDL và nạp dữ liệu thực nghiệm chi tiêu sinh viên | `init_db.py` | Nguyễn Thị Huyền Trang | 0.5 tuần |
| **1.4.2** | Backend API Thu/Chi & Cảnh báo | Cài đặt API CRUD giao dịch, ngân sách và logic phát hiện vượt ngưỡng 80%/100% | `server.py`, `budget_service.py` | Nguyễn Thị Huyền Trang | 1.5 tuần |
| **1.4.3** | Module Dự báo chi tiêu | Cài đặt SMA, WMA, EMA, Linear Regression và bộ tính MAE, RMSE, MAPE | `forecasting.py` | Nguyễn Thị Huyền Trang | 1.5 tuần |
| **1.4.4** | Giao diện Web Frontend | Thiết kế dashboard trực quan, biểu đồ tỷ trọng, thanh tiến độ ngân sách và biểu đồ dự báo | `index.html`, `styles.css`, `app.js` | Ngô Thị Thu Lợi & Trang | 2 tuần |
| **1.5.1** | Kiểm thử chức năng & Cảnh báo | Viết test case cho CRUD, bộ lọc và kiểm tra ngưỡng cảnh báo 80%, 100% | `test_app.py` & biên bản test | Nguyễn Thị Huyền Trang | 1 tuần |
| **1.5.2** | Đánh giá độ chính xác dự báo | Chạy thực nghiệm Walk-forward trên dữ liệu 12 tháng, so sánh sai số giữa 4 mô hình | Bảng kết quả thực nghiệm | Lê Thúy Hiền & Trang | 1 tuần |
| **1.5.3** | Thử nghiệm người dùng & Sửa lỗi | Cho sinh viên dùng thử prototype, tinh chỉnh UX và sửa các lỗi phát sinh | Phiên bản ổn định v1.0 | Cả nhóm | 0.5 tuần |
| **1.6.1** | Sổ rủi ro & Báo cáo tiến độ | Theo dõi 8 rủi ro trọng yếu, ghi biên bản họp hàng tuần và báo cáo EVM | `03_giam_sat_rui_ro/` | Nguyễn Thị Huyền Trang | Xuyên suốt |
| **1.6.2** | Viết Báo cáo tổng kết PDF | Tổng hợp hồ sơ QLDA, kiến trúc sản phẩm và kết quả đánh giá dự báo | `baocao_doan.pdf` | Cả nhóm | 1 tuần |
| **1.6.3** | Đóng gói GitHub & Nghiệm thu | Kiểm tra quy chuẩn nhánh `nhom12-66httt1`, rà soát checklist và nộp bài | Pull Request hoàn chỉnh | Lê Thúy Hiền (PM) | 0.5 tuần |
