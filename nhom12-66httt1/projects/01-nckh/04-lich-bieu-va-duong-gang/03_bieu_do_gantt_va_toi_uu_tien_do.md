# 03. BIỂU ĐỒ GANTT VÀ TỐI ƯU TIẾN ĐỘ

## 1. Mục tiêu

Tài liệu này trình bày:

- Schedule Baseline theo khung lịch tham chiếu 10 tuần (`02/11/2026 – 10/01/2027`) và đối chiếu với kết quả CPM 12 tuần ở tệp `02`.
- Đường găng baseline của dự án (đồng bộ theo hai nhánh găng chính `1.4.2` và `1.4.3`).
- Phương án **Fast Tracking** để chồng thời gian công việc.
- Phương án **Crashing** để bổ sung nguồn lực có kiểm soát.
- Phương án nén tiến độ có kiểm chứng theo **đường găng** (tổng rút ngắn thực tế trên đường găng: **7 ngày**).
- Gantt sau nén lịch, công thức tính lại CPM/Float và quy trình kiểm tra PERT–CPM.

- **Dự án:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên.
- **Nhóm:** `nhom12-66httt1` (Lê Thúy Hiền — PM, Ngô Thị Thu Lợi — BA, Nguyễn Thị Huyền Trang — Dev/QA).
- **Khung lịch tham chiếu:** 10 tuần (`02/11/2026 – 10/01/2027`); lưu ý CPM ở tệp `02` yêu cầu **12 tuần** nếu giữ nguyên quan hệ FS không nén.
- **Trạng thái phương án nén:** Đề xuất (cần PM phê duyệt và cập nhật Issue/Milestone trước khi công bố).

---

## 2. Schedule Baseline Gantt

```mermaid
gantt
    title Schedule Baseline - Dự án Nhóm 12 (Khung 10 tuần)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m

    section 1.1 Khởi tạo và phạm vi
    1.1.1 Khảo sát nhu cầu                    :done, a1, 2026-11-02, 7d
    1.1.2 Project Charter                      :done, a2, 2026-11-02, 7d
    1.1.3 Tuyên bố phạm vi                     :done, a3, 2026-11-09, 7d
    Milestone 1.1 Hoàn thành phạm vi           :milestone, m1, 2026-11-15, 0d

    section 1.2 Lập kế hoạch
    1.2.1 WBS                                 :done, b1, 2026-11-16, 7d
    1.2.2 Gantt và xác định đường găng        :active, b2, 2026-11-23, 7d
    1.2.3 RACI và dự toán chi phí             :done, b3, 2026-11-23, 7d
    Milestone 1.2 Hoàn thành kế hoạch          :milestone, m2, 2026-11-29, 0d

    section 1.3 Phân tích và thiết kế
    1.3.1 SRS                                  :active, crit, c1, 2026-11-23, 7d
    1.3.2 Kiến trúc và REST API               :c2, 2026-11-30, 7d
    1.3.3 CSDL SQLite và dữ liệu mẫu          :crit, c3, 2026-11-30, 7d
    Milestone 1.3 Hoàn thành thiết kế          :milestone, m3, 2026-12-06, 0d

    section 1.4 Phát triển
    1.4.1 Khởi tạo Database                   :crit, c4, 2026-12-07, 7d
    1.4.2 Backend API và cảnh báo             :crit, c5, 2026-12-14, 14d
    1.4.3 Module dự báo và sai số             :crit, c6, 2026-12-14, 14d
    1.4.4 Giao diện Web và biểu đồ            :c7, 2026-12-14, 14d
    Milestone 1.4 Hoàn thành phát triển        :milestone, m4, 2026-12-27, 0d

    section 1.5 Kiểm thử và thực nghiệm
    1.5.1 Kiểm thử CRUD và cảnh báo           :crit, d1, 2026-12-28, 7d
    1.5.2 Thực nghiệm mô hình                 :crit, d2, 2026-12-28, 7d
    1.5.3 UAT và khắc phục lỗi                :crit, d3, 2026-12-28, 7d
    Milestone 1.5 Hoàn thành đánh giá          :milestone, m5, 2027-01-03, 0d

    section 1.6 Giám sát và bàn giao
    1.6.1 Rủi ro, họp và EVM                  :active, e1, 2026-11-09, 63d
    1.6.2 Báo cáo tổng kết và slide           :crit, e2, 2027-01-04, 7d
    1.6.3 Đóng gói GitHub và nghiệm thu       :crit, e3, 2027-01-04, 7d
    Milestone 1.6 Bàn giao dự án               :milestone, m6, 2027-01-10, 0d
```
---

## 3. Đường găng Baseline

- **Nhánh găng A (Backend):** `1.1.1` / `1.1.2` → `1.1.3` → `1.2.1` → `1.3.1` → `1.3.3` → `1.4.1` → `1.4.2` → `1.5.1` → `1.5.3` → `1.6.2` → `1.6.3`
- **Nhánh găng B (Dự báo):** `1.1.1` / `1.1.2` → `1.1.3` → `1.2.1` → `1.3.1` → `1.3.3` → `1.4.1` → `1.4.3` → `1.5.2` → `1.5.3` → `1.6.2` → `1.6.3`
- **Ngoài đường găng / có dự trữ:** `1.2.2`, `1.2.3` (float lớn), `1.3.2`, `1.4.4` (float nhỏ).
- **Giám sát xuyên suốt:** `1.6.1` (chạy song song theo `SS/FF`, không tính như gói `FS` thông thường).

Quy tắc kiểm tra:

- Công việc nằm trên đường găng có `Total Float = 0`.
- Các công việc ngoài đường găng chỉ tận dụng float trong giới hạn không làm trễ công việc kế nhiệm.
- Sau khi Fast Tracking hoặc Crashing, nhóm phải tính lại toàn bộ `ES`, `EF`, `LS`, `LF` và `Float`.
---

## 4. Phương án Fast Tracking

Fast Tracking là phương án chồng thời gian các công việc có phụ thuộc nhưng vẫn có thể thực hiện sớm khi hợp đồng đầu ra đã chốt.

| Gói ghép | Cách thực hiện | Rút ước tính | Rủi ro chính | Biện pháp kiểm soát |
|---|---|---:|---|---|
| `1.4.2 + 1.4.4` | Chốt trước các endpoint CRUD, cảnh báo, dữ liệu và định dạng response; UI bắt đầu khi hợp đồng API mẫu đã xác nhận | 2 ngày(nhánh phụ/đồng bộ) | Giao diện làm lại do thay đổi API | Chốt OpenAPI/JSON mẫu, review hàng ngày |
| `1.4.3 + 1.5.2` | Chuẩn bị script `MAE/RMSE/MAPE` và dữ liệu đầu vào khi module dự báo đang được cài đặt | 1 ngày | Sai công thức hoặc dữ liệu | Dùng dữ liệu kiểm chứng nhỏ, review công thức trước |
| `1.5.1 + 1.5.3` | Chuẩn bị kịch bản test và UAT dựa trên tiêu chí nghiệm thu khi Backend/UI đang hoàn tất | 1 ngày | Rework test do thay đổi luồng nghiệp vụ | Khóa tiêu chí Use Case và chốt checklist |
| `1.5.2 + 1.6.2` | Viết từng phần báo cáo khi bảng MAE/RMSE/MAPE đã có kết quả sơ bộ | 0 ngày (chỉ soạn khung) | Kết quả bị đổi; báo cáo phải sửa lại | Chỉ biên tập cơ sở lý thuyết, chờ kết quả cuối |

**Ưu điểm:** Không tăng nhân lực cố định.

**Nhược điểm:** Tăng khả năng làm lại, chi phí rework và nguy cơ lỗi tích hợp.

**Điều kiện áp dụng:** Chỉ dùng Fast Tracking khi đầu ra trung gian đã được người phê duyệt chấp nhận.

---

## 5. Phương án Crashing

Crashing là phương án rút Duration bằng cách tăng nguồn lực hỗ trợ hoặc xử lý song song trong các gói đang làm.

| Gói | Hành động Crashing | Nhân lực hỗ trợ | Rút ước tính | Rủi ro |
|---|---|---|---:|---|
| `1.4.2` | Pair work rà endpoint, CRUD và cảnh báo ngân sách | Lê Thúy Hiền (PM) hỗ trợ review/điều phối | 1 ngày | Tăng tải PM; cần chốt phạm vi trước |
| `1.4.3` | Ghép đôi kiểm chứng công thức SMA, WMA, EMA, Linear Regression | Lê Thúy Hiền (PM) & Ngô Thị Thu Lợi (BA) | 1 ngày | Sai số công thức hoặc dữ liệu |
| `1.5.1` | Hỗ trợ test nghiệp vụ và đối chiếu ngưỡng 80%/100% | Ngô Thị Thu Lợi (BA) hỗ trợ test case | 1 ngày | Trùng hoặc thiếu test case |
| `1.5.3` | Điều phối UAT, phân loại bug và xác nhận fix | Ngô Thị Thu Lợi (BA) & Nguyễn Thị Huyền Trang (Dev/QA) | 1 ngày | Phát sinh lỗi ngoài baseline |

Crashing chỉ được áp dụng trong giới hạn Effort đã cân bằng ở Bài thực hành 03.

Nếu cần thêm giờ công ngoài Effort đã ước lượng, PM phải:

1. Cập nhật PERT.
2. Xác nhận Capacity.
3. Ghi Issue comment.
4. Đánh giá lại ngân sách hoặc rút gọn phạm vi.

---

## 6. Phương án rút ngắn 7 ngày (trên đường găng)

Để khớp tổng mức rút **7 ngày** (không cộng gộp trùng lặp giữa hai nhánh song song):

| STT | Gói trên đường găng | Phương án | Rút ngày |
|---:|---|---|---:|
| 1 | `1.4.2` (Nhánh A) | Crashing bằng pair work + chốt API sớm | 2 ngày |
| 2 | `1.4.3` (Nhánh B) | Crashing kiểm chứng công thức + Fast Tracking script đánh giá | 2 ngày |
| 3 | `1.5.1` / `1.5.2` | Fast Tracking chuẩn bị test/thực nghiệm + hỗ trợ BA | 1 ngày |
| 4 | `1.5.3` | Phân chia xử lý lỗi UAT song song | 1 ngày |
| 5 | `1.6.3` | Đóng gói GitHub & nghiệm thu đồng bộ (`SS/FF`) với `1.6.2` | 1 ngày |
| | | **Tổng rút ngắn hiệu lực** | **7 ngày** |

- **Lưu ý quan hệ cuối giai đoạn:** `1.6.2` (biên soạn báo cáo & slide) giữ nguyên **7 ngày** (không rút phần nội dung học thuật); mức giảm 1 ngày ở mốc bàn giao đến từ việc đồng bộ đóng gói/nghiệm thu `1.6.3` theo `SS/FF` và tối ưu khâu kiểm thử/UAT.
- **Không áp dụng nén cho:** `1.6.1` (giám sát xuyên suốt).

---

## 7. Tính lại Duration sau nén

| Mã WBS | Duration baseline | Giảm hiệu lực | Duration sau nén | Ghi chú kiểm tra |
|---|---:|---:|---:|---|
| `1.4.2` | 14 ngày | 2 ngày | 12 ngày | Tính lại ES/EF/LS/LF |
| `1.4.3` | 14 ngày | 2 ngày | 12 ngày | Tính lại ES/EF/LS/LF |
| `1.5.1` | 7 ngày | 1 ngày | 6 ngày | Tính lại ES/EF/LS/LF |
| `1.5.2` | 7 ngày | 1 ngày | 6 ngày | Tính lại ES/EF/LS/LF |
| `1.5.3` | 7 ngày | 1 ngày | 6 ngày | Tính lại ES/EF/LS/LF |
| `1.6.2` | 7 ngày | 0 ngày | 7 ngày | Giữ nguyên chất lượng báo cáo |

Sau nén, quy trình kiểm tra:

1. Tính lại `ES`, `EF`, `LS`, `LF`.
2. Tính lại `Total Float = LS - ES`.
3. Tính lại `Free Float = min(ES của các công việc kế nhiệm) - EF của công việc hiện tại`.
4. Công việc có `Total Float = 0` thuộc đường găng mới.
5. Không công bố đường găng mới cho đến khi tính lại đủ 100% gói.

---

## 8. Gantt sau rút ngắn (đề xuất)

```mermaid
gantt
    title Gantt đề xuất sau nén (giảm 7 ngày trên đường găng)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m

    section Phát triển
    1.4.2 Backend (12d)                      :crit, f1, 2026-12-14, 12d
    1.4.3 Dự báo (12d)                       :crit, f2, 2026-12-14, 12d
    1.4.4 Giao diện (12d)                    :f3, 2026-12-14, 12d

    section Kiểm thử và thực nghiệm
    1.5.1 Test CRUD/cảnh báo (6d)            :crit, f4, 2026-12-26, 6d
    1.5.2 Thực nghiệm mô hình (6d)             :crit, f5, 2026-12-26, 6d
    1.5.3 UAT & sửa lỗi (6d)                 :crit, f6, 2026-12-26, 6d

    section Bàn giao
    1.6.2 Báo cáo & slide (7d)               :crit, f7, 2027-01-01, 7d
    1.6.3 Đóng gói & nghiệm thu (SS/FF)       :crit, f8, 2027-01-04, 4d
    Milestone Bàn giao                       :milestone, m7, 2027-01-07, 0d
```
---

## 9. Kiểm tra PERT–CPM sau nén

Sau nén lịch, cần tính lại:

```text
Sigma_CP = sqrt(tổng phương sai các gói thuộc đường găng mới)
Z = (T - D_CP) / Sigma_CP
P(X <= T) = Φ(Z)
```

- `D_CP`: Duration mới của đường găng.
- `T`: thời hạn hoàn thành cần đạt.
- `Sigma_CP`: độ lệch chuẩn của đường găng mới.
- `P(X <= T)`: xác suất hoàn thành trong thời hạn.

Kết luận PERT–CPM chỉ được chốt sau khi ghi lại đường găng mới và số ngày nén thực tế.

---

## 10. Kết luận

Phương án kết hợp Fast Tracking và Crashing làm rõ cách giảm **7 ngày** trên đường găng mà không bỏ kiểm thử, đánh giá mô hình, UAT hay nội dung báo cáo. Tuy nhiên, do tính CPM ra **12 tuần**, nhóm chưa thể coi khung 10 tuần là mặc định nếu chưa có phê duyệt chính thức.

Không được rút bằng cách bỏ:

- Kiểm thử backend và cảnh báo.
- Kiểm chứng công thức dự báo.
- UAT và sửa lỗi.
- Viết báo cáo khoa học.
- Kiểm tra GitHub, commit và nghiệm thu.

PM cần phê duyệt baseline (12 tuần gốc hoặc phương án nén đề xuất ở Mục 8), cập nhật Issue/Start Date/Target Date/Risk Register trên GitHub Projects.