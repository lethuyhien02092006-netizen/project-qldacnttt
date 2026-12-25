# Quan Hệ Phụ Thuộc Và Thời Lượng Công Việc

## 1. Thông Tin Chung

- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT)
- **Nhóm thực hiện:** `nhom12-66httt1` — Lớp `66HTTT1`
- **Thành viên:** Lê Thúy Hiền (PM), Ngô Thị Thu Lợi (BA), Nguyễn Thị Huyền Trang (Dev/QA)
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường
- **Đề tài:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên, đồng thời đánh giá độ chính xác của SMA, WMA, EMA và Linear Regression.
- **Đường cơ sở lịch:** `02/11/2026 – 10/01/2027`, gồm **10 tuần liên tục**.
- **Cơ sở dữ liệu:** 19 gói công việc WBS cấp 3 và ước lượng PERT từ `03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md`.
- **Đơn vị:** PERT đo bằng giờ công; lịch biểu đo bằng ngày công. Hai loại dữ liệu này không thay thế nhau.

---

## 2. Quy Ước Quan Hệ Và Ngày

| Viết tắt | Quan hệ | Quy ước trong tài liệu |
| :---: | :--- | :--- |
| **FS** | Finish-to-Start | Công việc sau bắt đầu sau ngày kết thúc của công việc trước. Không có Lead. |
| **SS** | Start-to-Start | Hai công việc bắt đầu cùng thời điểm để thực hiện song song. |
| **FF** | Finish-to-Finish | Hai công việc kết thúc cùng thời điểm. |

- Mỗi tuần lịch là 7 ngày, bắt đầu thứ Hai và kết thúc Chủ nhật.
- Ngày bắt đầu dự án là thứ Hai `02/11/2026`.
- Ngày kết thúc dự án là Chủ nhật `10/01/2027`.
- Quan hệ mặc định là **FS**; quan hệ SS/FF chỉ dùng cho công việc giám sát hoặc đầu việc được khởi tạo đồng thời.
- Không cộng giờ công PERT vào lịch tuần. Thời lượng tuần là thời lượng tham gia công việc trên lịch; giờ công PERT phản ánh tổng nỗ lực nhân lực.

---

## 3. Bảng Thời Lượng Và Quan Hệ Chính Thức

| Mã WBS | Công việc | Thời lượng lịch | Ngày bắt đầu | Ngày kết thúc | PERT `E` | Predecessor |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| `1.1.1` | Khảo sát nhu cầu chi tiêu sinh viên | 7 ngày | 02/11/2026 | 08/11/2026 | 8,33 giờ | — |
| `1.1.2` | Xây dựng Tổng quan, mục tiêu SMART và Project Charter | 7 ngày | 02/11/2026 | 08/11/2026 | 8,00 giờ | — |
| `1.1.3` | Xác định Tuyên bố phạm vi dự án | 7 ngày | 09/11/2026 | 15/11/2026 | 8,33 giờ | `1.1.1` FS, `1.1.2` FS |
| `1.2.1` | Xây dựng WBS 3 cấp và Từ điển WBS | 7 ngày | 16/11/2026 | 22/11/2026 | 8,00 giờ | `1.1.3` FS |
| `1.2.2` | Lập lịch biểu Gantt và xác định đường găng | 7 ngày | 23/11/2026 | 29/11/2026 | 8,33 giờ | `1.2.1` FS |
| `1.2.3` | Lập RACI, kiểm soát phạm vi và dự toán chi phí | 7 ngày | 23/11/2026 | 29/11/2026 | 8,00 giờ | `1.2.1` FS |
| `1.3.1` | Đặc tả yêu cầu nghiệp vụ và chức năng | 7 ngày | 23/11/2026 | 29/11/2026 | 14,00 giờ | `1.1.3` FS, `1.2.1` FS |
| `1.3.2` | Thiết kế kiến trúc 3 tầng và REST API | 7 ngày | 30/11/2026 | 06/12/2026 | 12,00 giờ | `1.3.1` FS |
| `1.3.3` | Thiết kế CSDL SQLite và dữ liệu mẫu 12 tháng | 7 ngày | 30/11/2026 | 06/12/2026 | 14,33 giờ | `1.3.1` FS |
| `1.4.1` | Khởi tạo Database SQLite và nạp dữ liệu thực nghiệm | 7 ngày | 07/12/2026 | 13/12/2026 | 8,00 giờ | `1.3.3` FS |
| `1.4.2` | Phát triển Backend API Thu/Chi và cảnh báo ngân sách | 14 ngày | 14/12/2026 | 27/12/2026 | 18,67 giờ | `1.3.2` FS, `1.4.1` FS |
| `1.4.3` | Cài đặt module dự báo và bộ tính sai số | 14 ngày | 14/12/2026 | 27/12/2026 | 22,67 giờ | `1.3.3` FS, `1.4.1` FS |
| `1.4.4` | Xây dựng giao diện Web và biểu đồ trực quan | 14 ngày | 14/12/2026 | 27/12/2026 | 24,33 giờ | `1.3.1` FS, `1.3.2` FS |
| `1.5.1` | Kiểm thử CRUD và ngưỡng cảnh báo 80%/100% | 7 ngày | 28/12/2026 | 03/01/2027 | 10,33 giờ | `1.4.2` FS, `1.4.4` FS |
| `1.5.2` | Thực nghiệm đánh giá MAE, RMSE, MAPE | 7 ngày | 28/12/2026 | 03/01/2027 | 14,33 giờ | `1.4.3` FS |
| `1.5.3` | Thử nghiệm người dùng mẫu (UAT) và khắc phục lỗi | 7 ngày | 28/12/2026 | 03/01/2027 | 12,33 giờ | `1.5.1` SS, `1.5.2` SS |
| `1.6.1` | Quản lý rủi ro, họp nhóm và báo cáo tiến độ EVM | 63 ngày | 09/11/2026 | 10/01/2027 | 15,33 giờ | Bắt đầu sau `1.1.3`; chạy SS với tiến trình |
| `1.6.2` | Biên soạn báo cáo tổng kết NCKH và slide bảo vệ | 7 ngày | 04/01/2027 | 10/01/2027 | 20,67 giờ | `1.5.3` FS |
| `1.6.3` | Đóng gói GitHub và nghiệm thu sản phẩm | 7 ngày | 04/01/2027 | 10/01/2027 | 8,33 giờ | `1.6.2` SS/FF |

**Giải thích quan hệ cuối giai đoạn:** `1.6.3` không thể được đặt sau hoàn thành `1.6.2` theo FS nếu cả hai kết thúc cùng `10/01/2027`. Đường cơ sở dùng SS/FF: biên soạn báo cáo và đóng gói/dọn kho được thực hiện đồng thời, sau đó cùng hoàn tất vào ngày nghiệm thu.

---

## 4. Successor Và Kiểm Tra Thứ Tự

| Công việc | Công việc kế tiếp |
| :--- | :--- |
| `1.1.1`, `1.1.2` | `1.1.3` |
| `1.1.3` | `1.2.1`, `1.3.1` |
| `1.2.1` | `1.2.2`, `1.2.3`, `1.3.1` |
| `1.2.2`, `1.2.3` | Không có successor trong WBS cấp 3 |
| `1.3.1` | `1.3.2`, `1.3.3`, `1.4.4` |
| `1.3.2` | `1.4.2`, `1.4.4` |
| `1.3.3` | `1.4.1`, `1.4.3` |
| `1.4.1` | `1.4.2`, `1.4.3` |
| `1.4.2`, `1.4.4` | `1.5.1` |
| `1.4.3` | `1.5.2` |
| `1.5.1`, `1.5.2` | `1.5.3` |
| `1.5.3` | `1.6.2` |
| `1.6.2` | `1.6.3` (SS/FF) |

---

## 5. Phân Tích Đường Găng

### 5.1. Chuỗi dài nhất theo đường cơ sở

```mermaid
flowchart LR
    A["1.1.1 Khảo sát<br/>02–08/11"] --> C["1.1.3 Phạm vi<br/>09–15/11"]
    C --> D["1.2.1 WBS<br/>16–22/11"]
    D --> E["1.3.1 SRS<br/>23–29/11"]
    E --> G["1.3.3 CSDL<br/>30/11–06/12"]
    G --> H["1.4.1 Nạp DB<br/>07–13/12"]
    H --> I["1.4.3 Dự báo<br/>14–27/12"]
    I --> J["1.5.2 Thực nghiệm<br/>28/12–03/01"]
    J --> K["1.5.3 UAT<br/>28/12–03/01"]
    K --> L["1.6.2 Báo cáo<br/>04–10/01"]
    L --> M["1.6.3 Nghiệm thu<br/>04–10/01"]
```

Chuỗi đường găng điều phối dự án là:

`1.1.1 → 1.1.3 → 1.2.1 → 1.3.1 → 1.3.3 → 1.4.1 → 1.4.3 → 1.5.2 → 1.5.3 → 1.6.2 → 1.6.3`

Chuỗi này xác định ngày kết thúc dự án là `10/01/2027`. Tuy nhiên `1.5.3` bắt đầu song song với các công việc kiểm thử bằng quan hệ SS để giữ UAT trong Tuần 9; kết quả UAT mới được sử dụng cho báo cáo tuần 10.

**Điểm cần kiểm tra:** công việc `1.4.3` có PERT kỳ vọng 22,67 giờ và độ lệch cao, nên mọi trễ quá 1 tuần đều có nguy cơ làm trễ `1.5.2`, `1.5.3`, rồi `1.6.2`.

### 5.2. Phân loại công việc

| Nhóm | Mã WBS |
| :--- | :--- |
| **Đường găng chính** | `1.1.1`, `1.1.2`, `1.1.3`, `1.2.1`, `1.3.1`, `1.3.3`, `1.4.1`, `1.4.3`, `1.5.2`, `1.5.3`, `1.6.2`, `1.6.3` |
| **Có bộ đệm hoặc thực hiện song song** | `1.2.2`, `1.2.3`, `1.3.2`, `1.4.2`, `1.4.4`, `1.5.1`, `1.6.1` |

Trễ `1.3.2` có thể ảnh hưởng hai nhánh `1.4.2` và `1.4.4`, nhưng trong lịch 10 tuần hai nhánh này vẫn kết thúc cùng `27/12/2026` với nhánh dự báo nên trễ phải được khống chế ở mức không làm trễ mốc `03/01/2027`.

---

## 6. Lịch Trình Theo Tuần

| Tuần | Khoảng ngày | Công việc chính |
| :---: | :--- | :--- |
| 1 | 02/11/2026 – 08/11/2026 | `1.1.1`, `1.1.2` |
| 2 | 09/11/2026 – 15/11/2026 | `1.1.3`, bắt đầu `1.6.1` |
| 3 | 16/11/2026 – 22/11/2026 | `1.2.1` |
| 4 | 23/11/2026 – 29/11/2026 | `1.2.2`, `1.2.3`, `1.3.1` |
| 5 | 30/11/2026 – 06/12/2026 | `1.3.2`, `1.3.3` |
| 6 | 07/12/2026 – 13/12/2026 | `1.4.1` |
| 7 | 14/12/2026 – 20/12/2026 | `1.4.2`, `1.4.3`, `1.4.4` |
| 8 | 21/12/2026 – 27/12/2026 | Kết thúc `1.4.2`, `1.4.3`, `1.4.4` |
| 9 | 28/12/2026 – 03/01/2027 | `1.5.1`, `1.5.2`, `1.5.3` |
| 10 | 04/01/2027 – 10/01/2027 | `1.6.2`, `1.6.3`, nghiệm thu |

---

## 7. Kiểm Soát Phụ Thuộc

Mọi thay đổi predecessor, successor, ngày bắt đầu hoặc ngày kết thúc phải được ghi nhận theo quy trình:

1. PM đánh giá công việc bị tác động, Issue GitHub và ngày milestone.
2. Xác định công việc nào rơi vào đường găng và tác động tới SPI/CPI.
3. Ghi Change Request nếu thay đổi phạm vi, thời lượng hoặc thứ tự công việc.
4. Cập nhật đồng bộ tài liệu WBS, Gantt, GitHub Project và bảng mapping Issue.
5. PM phê duyệt trước khi đổi trạng thái hoặc milestone trên GitHub.

Không thay đổi predecessor chỉ để che giấu trễ tiến độ. Mọi thay đổi phải giữ được căn cứ kỹ thuật và đầu ra kiểm chứng.

---

## 8. Checklist Kết Luận

- [x] Bảng 19 gói công việc có thời lượng lịch và PERT riêng biệt.
- [x] Predecessor/successor đã được xác định cho toàn bộ 19 gói.
- [x] Chuỗi đường găng chính đã được tính theo thứ tự kỹ thuật.
- [x] Công việc song song và công việc giám sát xuyên suốt đã được phân biệt.
- [x] Lịch 10 tuần đã khớp với mốc `02/11/2026 – 10/01/2027`.
- [x] Quan hệ cuối giai đoạn đã ghi rõ SS/FF thay vì FS không khả thi.
