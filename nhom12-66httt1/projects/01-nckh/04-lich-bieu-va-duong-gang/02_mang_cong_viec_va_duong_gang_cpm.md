# Mạng Công Việc Và Đường Găng CPM

## 1. Mục tiêu

Tài liệu này mô tả mạng công việc và áp dụng phương pháp **Critical Path Method
(CPM)** để xác định chuỗi công việc ảnh hưởng trực tiếp đến thời điểm nghiệm thu
dự án.

- Cơ sở dữ liệu: 19 gói công việc WBS cấp 3.
- Đơn vị CPM: tuần.
- Quan hệ mặc định: `Finish-to-Start (FS)`.
- Điểm bắt đầu dự án: tuần 0.
- Điểm kết thúc dự kiến: tuần 12.

## 2. Quy ước CPM

- `ES` — Earliest Start: thời điểm bắt đầu sớm nhất.
- `EF` — Earliest Finish: thời điểm kết thúc sớm nhất.
- `LS` — Latest Start: thời điểm bắt đầu muộn nhất.
- `LF` — Latest Finish: thời điểm kết thúc muộn nhất.
- `Float/Slack` — thời gian dự trữ: `LS - ES`.
- Công việc găng: công việc có `Float = 0`.

Quy tắc tính tiến:

```text
EF = ES + thời lượng
ES công việc sau = max(EF của các công việc tiền nhiệm)
```

Quy tắc tính lùi:

```text
LS = LF - thời lượng
LF công việc = min(LS của các công việc kế nhiệm)
```

## 3. Danh sách công việc và quan hệ tiền nhiệm

| Mã WBS | Công việc | Thời lượng | Tiền nhiệm | Quan hệ |
| :---: | :--- | :---: | :--- | :--- |
| `1.1.1` | Khảo sát nhu cầu chi tiêu sinh viên | 1 tuần | — | — |
| `1.1.2` | Xây dựng Tổng quan, mục tiêu SMART và Project Charter | 1 tuần | — | — |
| `1.1.3` | Xác định tuyên bố phạm vi dự án | 1 tuần | `1.1.1`, `1.1.2` | FS |
| `1.2.1` | Xây dựng WBS 3 cấp và Từ điển WBS | 1 tuần | `1.1.3` | FS |
| `1.2.2` | Lập lịch biểu Gantt và xác định đường găng | 1 tuần | `1.2.1` | FS |
| `1.2.3` | Lập RACI, kiểm soát phạm vi và dự toán chi phí | 1 tuần | `1.2.1` | FS |
| `1.3.1` | Đặc tả yêu cầu nghiệp vụ và chức năng | 1 tuần | `1.1.3`, `1.2.1` | FS |
| `1.3.2` | Thiết kế kiến trúc 3 tầng và REST API | 1 tuần | `1.3.1` | FS |
| `1.3.3` | Thiết kế CSDL SQLite và dữ liệu mẫu 12 tháng | 1 tuần | `1.3.1` | FS |
| `1.4.1` | Khởi tạo Database SQLite và nạp dữ liệu thực nghiệm | 1 tuần | `1.3.3` | FS |
| `1.4.2` | Phát triển Backend API Thu/Chi và cảnh báo ngân sách | 2 tuần | `1.3.2`, `1.4.1` | FS |
| `1.4.3` | Cài đặt module dự báo và bộ tính sai số | 2 tuần | `1.3.3`, `1.4.1` | FS |
| `1.4.4` | Xây dựng giao diện Web và biểu đồ trực quan | 2 tuần | `1.3.1`, `1.3.2` | FS |
| `1.5.1` | Kiểm thử CRUD và ngưỡng cảnh báo 80%/100% | 1 tuần | `1.4.2`, `1.4.4` | FS |
| `1.5.2` | Thực nghiệm đánh giá MAE, RMSE, MAPE | 1 tuần | `1.4.3` | FS |
| `1.5.3` | Thử nghiệm người dùng mẫu và khắc phục lỗi | 1 tuần | `1.5.1`, `1.5.2` | FS |
| `1.6.1` | Quản lý rủi ro, họp nhóm và báo cáo tiến độ EVM | 11 tuần | `1.1.3` | SS/FF |
| `1.6.2` | Biên soạn báo cáo tổng kết NCKH và slide bảo vệ | 1 tuần | `1.5.3` | FS |
| `1.6.3` | Đóng gói GitHub và nghiệm thu sản phẩm | 1 tuần | `1.6.2` | FS |

`1.6.1` là công việc giám sát xuyên suốt, bắt đầu sau phạm vi dự án (SS) và kết thúc
cùng mốc nghiệm thu (FF). Công việc này không tạo thành chuỗi FS riêng kéo dài sau
mọi công việc kỹ thuật.

## 4. Sơ đồ mạng công việc

```mermaid
flowchart LR
    Start((Bắt đầu)) --> A["1.1.1 Khảo sát"]
    Start --> B["1.1.2 Project Charter"]

    A --> C["1.1.3 Phạm vi"]
    B --> C

    C --> D["1.2.1 WBS"]
    D --> E["1.2.2 Gantt/CPM"]
    D --> F["1.2.3 RACI/chi phí"]
    D --> G["1.3.1 SRS"]

    G --> H["1.3.2 Kiến trúc/API"]
    G --> I["1.3.3 CSDL/dữ liệu"]
    G --> M["1.4.4 Giao diện"]
    H --> M

    I --> J["1.4.1 Khởi tạo DB"]
    H --> K["1.4.2 Backend"]
    J --> K
    I --> L["1.4.3 Module dự báo"]
    J --> L

    K --> N["1.5.1 Kiểm thử chức năng"]
    M --> N
    L --> O["1.5.2 Đánh giá mô hình"]
    N --> P["1.5.3 UAT"]
    O --> P

    P --> Q["1.6.2 Báo cáo"]
    Q --> R["1.6.3 Nghiệm thu"]

    C -.SS.-> T["1.6.1 Giám sát/EVM"]
    T -.FF.-> Finish((Kết thúc))
    E --> Finish
    F --> Finish
    R --> Finish
```

## 5. Bảng tính CPM

| Mã WBS | Thời lượng | ES | EF | LS | LF | Float | Đường găng |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1.1.1` | 1 | 0 | 1 | 0 | 1 | 0 | Có |
| `1.1.2` | 1 | 0 | 1 | 0 | 1 | 0 | Có |
| `1.1.3` | 1 | 1 | 2 | 1 | 2 | 0 | Có |
| `1.2.1` | 1 | 2 | 3 | 2 | 3 | 0 | Có |
| `1.2.2` | 1 | 3 | 4 | 11 | 12 | 8 | Không |
| `1.2.3` | 1 | 3 | 4 | 11 | 12 | 8 | Không |
| `1.3.1` | 1 | 3 | 4 | 3 | 4 | 0 | Có |
| `1.3.2` | 1 | 4 | 5 | 5 | 6 | 1 | Không |
| `1.3.3` | 1 | 4 | 5 | 4 | 5 | 0 | Có |
| `1.4.1` | 1 | 5 | 6 | 5 | 6 | 0 | Có |
| `1.4.2` | 2 | 6 | 8 | 6 | 8 | 0 | Có |
| `1.4.3` | 2 | 6 | 8 | 6 | 8 | 0 | Có |
| `1.4.4` | 2 | 5 | 7 | 6 | 8 | 1 | Không |
| `1.5.1` | 1 | 8 | 9 | 8 | 9 | 0 | Có |
| `1.5.2` | 1 | 8 | 9 | 8 | 9 | 0 | Có |
| `1.5.3` | 1 | 9 | 10 | 9 | 10 | 0 | Có |
| `1.6.2` | 1 | 10 | 11 | 10 | 11 | 0 | Có |
| `1.6.3` | 1 | 11 | 12 | 11 | 12 | 0 | Có |
| `1.6.1` | 11 | 1 | 12 | 1 | 12 | 0 | Có theo ràng buộc FF |

## 6. Đường găng xác định

Sau khi tính tiến và tính lùi, dự án có hai nhánh găng chính:

### Nhánh găng A — phát triển Backend

```text
1.1.1 hoặc 1.1.2
→ 1.1.3
→ 1.2.1
→ 1.3.1
→ 1.3.3
→ 1.4.1
→ 1.4.2
→ 1.5.1
→ 1.5.3
→ 1.6.2
→ 1.6.3
```

### Nhánh găng B — đánh giá mô hình dự báo

```text
1.1.1 hoặc 1.1.2
→ 1.1.3
→ 1.2.1
→ 1.3.1
→ 1.3.3
→ 1.4.1
→ 1.4.3
→ 1.5.2
→ 1.5.3
→ 1.6.2
→ 1.6.3
```

Hai nhánh trên đều dài **12 tuần**, do đó thời gian tối thiểu để hoàn thành dự án
theo lịch hiện tại là **12 tuần**.

## 7. Phân tích dự trữ thời gian

| Loại công việc | Mã WBS | Float | Ý nghĩa |
| :--- | :--- | :---: | :--- |
| Đường găng | Các công việc ở mục 6 và `1.6.1` | 0 | Không được phép trễ nếu không làm trễ thời điểm nghiệm thu. |
| Dự trữ nhỏ | `1.3.2`, `1.4.4` | 1 tuần | Có thể trễ tối đa 1 tuần nếu các công việc kế tiếp vẫn còn trong giới hạn lịch. |
| Dự trữ lớn | `1.2.2`, `1.2.3` | 8 tuần | Có thể linh hoạt sắp xếp, nhưng không được trì hoãn vô kiểm soát. |

Công việc `1.4.3` và `1.5.2` tuy thuộc đường găng nhưng độ bất định PERT tương đối
cao. Nhóm cần kiểm chứng công thức, dữ liệu và kết quả sớm để tránh trễ chốt
kết quả nghiên cứu.

## 8. Ý nghĩa của đường găng trong quản lý dự án

1. Giúp PM xác định công việc cần ưu tiên giám sát hàng tuần.
2. Cho thấy công việc nào không được phép trễ nếu không đổi ngày nghiệm thu.
3. Giúp PM phân bổ nguồn lực cho backend, cơ sở dữ liệu, module dự báo và UAT.
4. Giúp đánh giá tác động của rủi ro, thay đổi phạm vi và xin gia hạn tiến độ.
5. Mọi thay đổi predecessor, thời lượng hoặc thứ tự công việc đều phải tính lại
   CPM và ghi Change Request khi ảnh hưởng phạm vi hoặc baseline.

## 9. Kết luận

- Dự án có hai nhánh găng chính, mỗi nhánh dài 12 tuần.
- Công việc găng tập trung ở khảo sát, phạm vi, WBS, SRS, CSDL, phát triển,
  kiểm thử, UAT, báo cáo và nghiệm thu.
- Mục tiêu ban đầu 10 tuần chưa phù hợp với quan hệ phụ thuộc và thời lượng hiện
  tại.
- Nhóm cần chốt 12 tuần làm baseline hoặc lập phương án rút ngắn ít nhất 2 tuần
  bằng thêm nguồn lực hoặc fast-tracking có kiểm soát.