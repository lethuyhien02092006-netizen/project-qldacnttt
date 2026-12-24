# Quan Hệ Phụ Thuộc Và Thời Lượng Công Việc

## 1. Thông Tin Chung

- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT)
- **Nhóm thực hiện:** `nhom12-66httt1` — Lớp `66HTTT1`
- **Thành viên:** Lê Thúy Hiền (PM), Ngô Thị Thu Lợi (BA), Nguyễn Thị Huyền Trang (Dev/QA)
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường
- **Đề tài:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên, đồng thời đánh giá độ chính xác của SMA, WMA, EMA và Linear Regression.
- **Tổng thời gian kế hoạch:** 10 tuần (70 ngày làm việc, quy ước 7 ngày/tuần)
- **Cơ sở dữ liệu:** 19 gói công việc WBS cấp 3 và ước lượng PERT từ `02_bang_uoc_luong_pert_wbs.md`.

---

## 2. Quy Ước Quan Hệ Phụ Thuộc

| Viết tắt | Quan hệ | Ý nghĩa |
| :---: | :--- | :--- |
| **FS** | Finish-to-Start | Công việc sau bắt đầu sau khi công việc trước kết thúc |
| **SS** | Start-to-Start | Hai công việc có thể bắt đầu cùng thời điểm |
| **FF** | Finish-to-Finish | Hai công việc cần kết thúc gần cùng thời điểm |
| **Lag** | Độ trễ | Thời gian chờ sau khi điều kiện trước đã đáp ứng |
| **Lead** | Độ rút ngắn | Công việc sau được phép bắt đầu sớm trước khi công việc trước kết thúc |

Trong lịch này, quan hệ mặc định là **FS**, không sử dụng lead và lag, trừ công việc giám sát xuyên suốt.

---

## 3. Bảng Thời Lượng Và Quan Hệ Phụ Thuộc

| Mã WBS | Công việc | Tuần | Thời lượng dự kiến | Predecessors | Quan hệ |
| :---: | :--- | :---: | :---: | :--- | :--- |
| `1.1.1` | Khảo sát nhu cầu chi tiêu sinh viên | 1 | 1 tuần | — | — |
| `1.1.2` | Xây dựng Tổng quan, mục tiêu SMART và Project Charter | 1 | 1 tuần | — | — |
| `1.1.3` | Xác định Tuyên bố phạm vi dự án | 2 | 1 tuần | `1.1.1`, `1.1.2` | `FS` |
| `1.2.1` | Xây dựng WBS 3 cấp và Từ điển WBS | 3 | 1 tuần | `1.1.3` | `FS` |
| `1.2.2` | Lập lịch biểu Gantt và xác định đường găng | 3 | 1 tuần | `1.2.1` | `FS` |
| `1.2.3` | Lập RACI, kiểm soát phạm vi và dự toán chi phí | 3 | 1 tuần | `1.2.1` | `FS` |
| `1.3.1` | Đặc tả yêu cầu nghiệp vụ và chức năng (SRS) | 4 | 1 tuần | `1.1.3`, `1.2.1` | `FS` |
| `1.3.2` | Thiết kế kiến trúc 3 tầng và REST API | 5 | 1 tuần | `1.3.1` | `FS` |
| `1.3.3` | Thiết kế CSDL SQLite và dữ liệu mẫu 12 tháng | 5 | 1 tuần | `1.3.1` | `FS` |
| `1.4.1` | Khởi tạo Database SQLite và nạp dữ liệu thực nghiệm | 6 | 1 tuần | `1.3.3` | `FS` |
| `1.4.2` | Phát triển Backend API Thu/Chi và cảnh báo ngân sách | 6–7 | 2 tuần | `1.3.2`, `1.4.1` | `FS` |
| `1.4.3` | Cài đặt module dự báo và bộ tính sai số | 7–8 | 2 tuần | `1.3.3`, `1.4.1` | `FS` |
| `1.4.4` | Xây dựng giao diện Web và biểu đồ trực quan | 7–8 | 2 tuần | `1.3.1`, `1.3.2` | `FS` |
| `1.5.1` | Kiểm thử CRUD và ngưỡng cảnh báo 80%/100% | 9 | 1 tuần | `1.4.2`, `1.4.4` | `FS` |
| `1.5.2` | Thực nghiệm đánh giá MAE, RMSE, MAPE | 9 | 1 tuần | `1.4.3` | `FS` |
| `1.5.3` | Thử nghiệm người dùng mẫu (UAT) và khắc phục lỗi | 9 | 1 tuần | `1.5.1`, `1.5.2` | `FS` |
| `1.6.1` | Quản lý rủi ro, họp nhóm và báo cáo tiến độ EVM | 2–10 | 9 tuần | `1.1.3` | `SS` với tiến trình; `FF` cuối giai đoạn bàn giao |
| `1.6.2` | Biên soạn báo cáo tổng kết NCKH và slide bảo vệ | 10 | 1 tuần | `1.5.3` | `FS` |
| `1.6.3` | Đóng gói GitHub và nghiệm thu sản phẩm | 10 | 1 tuần | `1.6.2` | `FS` |

**Lưu ý:** Dữ liệu PERT ước lượng tổng nỗ lực 244,33 giờ. Thời lượng trên là thời lượng lịch; chúng không bằng giờ công vì công việc có thể thực hiện song song và bởi nhiều thành viên.

---

## 4. Phân Tích Đường Găng

### 4.1. Chuỗi đường găng chính

```mermaid
flowchart LR
    A["1.1.1 Khảo sát"] --> C["1.1.3 Xác định phạm vi"]
    C --> D["1.2.1 WBS"]
    D --> E["1.3.1 SRS"]
    E --> F["1.3.2 Kiến trúc/API"]
    F --> G["1.4.2 Backend"]
    G --> H["1.4.4 Giao diện"]
    H --> I["1.5.1 Kiểm thử"]
    I --> J["1.5.3 UAT"]
    J --> K["1.6.2 Báo cáo"]
    K --> L["1.6.3 Nghiệm thu"]
```

Chuỗi đường găng chính là:

`1.1.1 → 1.1.3 → 1.2.1 → 1.3.1 → 1.3.2 → 1.4.2 → 1.4.4 → 1.5.1 → 1.5.3 → 1.6.2 → 1.6.3`

Trong lịch kế hoạch 10 tuần, chuỗi trên có tổng thời lượng 10 tuần. Mọi thay đổi làm trễ công việc thuộc chuỗi này đều làm trễ trực tiếp ngày nghiệm thu nếu không tăng nguồn lực hoặc tái lập kế hoạch.

### 4.2. Công việc có đường găng và công việc có bộ đệm

| Nhóm | Mã WBS |
| :--- | :--- |
| **Thuộc đường găng** | `1.1.1`, `1.1.3`, `1.2.1`, `1.3.1`, `1.3.2`, `1.4.2`, `1.4.4`, `1.5.1`, `1.5.3`, `1.6.2`, `1.6.3` |
| **Cơ hội hoàn thành song song** | `1.1.2`, `1.2.3`, `1.3.3`, `1.4.1`, `1.4.3`, `1.5.2`, `1.6.1` |

Một số công việc ghi là không thuộc đường găng vẫn có rủi ro cao:

- `1.4.3` có độ lệch PERT lớn; trễ tính toán có thể làm trễ `1.5.2`.
- `1.4.1` là đầu vào của cả backend và module dự báo; sự cố CSDL ảnh hưởng nhiều gói công việc.
- `1.5.2` kết thúc muộn có thể khiến UAT (`1.5.3`) không thể hoàn tất đầu vào đánh giá.

---

## 5. Lịch Trình Theo Ngày Làm Việc

Quy ước dự án bắt đầu ngày `02/11/2026` và kết thúc `10/01/2027`, tương ứng 10 tuần theo bảng tiến độ đã lập.

| Tuần | Khoảng ngày | Công việc chính |
| :---: | :--- | :--- |
| 1 | 02/11/2026 – 08/11/2026 | `1.1.1`, `1.1.2` |
| 2 | 09/11/2026 – 15/11/2026 | `1.1.3`, bắt đầu `1.6.1` |
| 3 | 16/11/2026 – 22/11/2026 | `1.2.1`, `1.2.2`, `1.2.3` |
| 4 | 23/11/2026 – 29/11/2026 | `1.3.1` |
| 5 | 30/11/2026 – 06/12/2026 | `1.3.2`, `1.3.3` |
| 6 | 07/12/2026 – 13/12/2026 | `1.4.1`, bắt đầu `1.4.2` |
| 7 | 14/12/2026 – 20/12/2026 | `1.4.2`, bắt đầu `1.4.3`, `1.4.4` |
| 8 | 21/12/2026 – 27/12/2026 | Kết thúc `1.4.3`, `1.4.4` |
| 9 | 28/12/2026 – 03/01/2027 | `1.5.1`, `1.5.2`, `1.5.3` |
| 10 | 04/01/2027 – 10/01/2027 | `1.6.2`, `1.6.3`, nghiệm thu |

Lịch ngày là lịch quy ước để ánh xạ tài liệu WBS/Gantt; trước khi triển khai phải đối chiếu ngày thực tế với GitHub Project và lịch nhóm.

---

## 6. Biểu Đồ Gantt Cấp Tóm Tắt

```mermaid
gantt
    title Lịch Trình Quan Hệ Phụ Thuộc - 10 Tuần
    dateFormat YYYY-MM-DD
    axisFormat %d/%m

    section 1.1 Khởi tạo & phạm vi
    Khảo sát nhu cầu              :a1, 2026-11-02, 7d
    Project Charter               :a2, 2026-11-02, 7d
    Scope Statement               :crit,a3,after a1,7d

    section 1.2 Lập kế hoạch
    WBS & Từ điển WBS             :crit,a4,2026-11-16,7d
    Gantt & Đường găng            :crit,a5,after a4,7d
    RACI & Chi phí                :a6,after a4,7d

    section 1.3 Phân tích & thiết kế
    SRS                           :crit,a7,2026-11-23,7d
    Kiến trúc & REST API          :crit,a8,after a7,7d
    CSDL & dữ liệu mẫu            :a9,after a7,7d

    section 1.4 Phát triển
    Khởi tạo Database             :a10,after a9,7d
    Backend Thu/Chi & Cảnh báo    :crit,a11,after a10,14d
    Module dự báo                 :a12,after a10,14d
    Giao diện & biểu đồ           :crit,a13,after a8,14d

    section 1.5 Kiểm thử & đánh giá
    Kiểm thử chức năng            :crit,a14,after a11,7d
    Đánh giá mô hình dự báo       :a15,after a12,7d
    UAT & khắc phục lỗi           :crit,a16,after a14,7d

    section 1.6 Giám sát & bàn giao
    Quản lý rủi ro & EVM          :a17,2026-11-09,63d
    Báo cáo tổng kết              :crit,a18,after a16,7d
    Đóng gói & nghiệm thu         :crit,a19,after a18,7d
```

---

## 7. Kiểm Soát Thay Đổi Phụ Thuộc

Mọi thay đổi quan hệ phụ thuộc phải được ghi nhận bằng các bước sau:

1. PM đánh giá công việc bị tác động, ngày target và Issue GitHub liên quan.
2. Xác định công việc nào rơi vào đường găng và tác động tới SPI hoặc CPI.
3. Ghi Change Request nếu thay đổi phạm vi, thời lượng hoặc thứ tự công việc.
4. Cập nhật đồng bộ tài liệu WBS, Gantt, GitHub Project và bảng mapping Issue.
5. PM phê duyệt trước khi đổi trạng thái hoặc milestone trên GitHub.

Không được thay đổi predecessor chỉ để che giấu trễ tiến độ. Mọi thay đổi phải giữ được căn cứ kỹ thuật và có đầu ra kiểm chứng.

---

## 8. Checklist Kết Luận

- [x] Bảng 19 gói công việc đã có thời lượng.
- [x] Quan hệ predecessor/successor đã được xác định.
- [x] Chuỗi đường găng chính đã được nêu rõ.
- [x] Công việc song song và công việc giám sát xuyên suốt đã được phân biệt.
- [x] Lịch 10 tuần đã khớp với các mốc trong Gantt tổng thể.
- [x] Quy trình cập nhật quan hệ phụ thuộc đã được chuẩn hóa.
