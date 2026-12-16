# 04. Phân Công Trách Nhiệm (RACI) Và Kiểm Soát Phạm Vi

## 1. Giới Thiệu Mô Hình Phân Công RACI

Để mọi thành viên trong nhóm biết rõ mình cần làm gì, ai là người chịu trách nhiệm cuối cùng và tránh tình trạng làm trùng việc hoặc bỏ sót đầu việc, nhóm sử dụng ma trận **RACI** với 4 vai trò:

- **R (Responsible — Người trực tiếp thực hiện):** Người bắt tay vào làm công việc và tạo ra sản phẩm của gói việc đó.
- **A (Accountable — Người chịu trách nhiệm cuối cùng / Phê duyệt trong nhóm):** Người kiểm tra chất lượng cuối cùng và chịu trách nhiệm nếu công việc chậm hoặc sai sót. *(Nguyên tắc: Mỗi gói công việc chỉ có duy nhất **01 người giữ vai trò A**; nếu người đó tự làm luôn thì ghi là `A / R`).*
- **C (Consulted — Người được tham vấn / Góp ý):** Người đóng góp ý kiến chuyên môn trước khi hoàn thiện công việc (trao đổi hai chiều).
- **I (Informed — Người được thông báo):** Người được cập nhật tiến độ hoặc kết quả sau khi công việc hoàn thành (thông báo một chiều).

---

## 2. Ma Trận RACI Ánh Xạ Theo Cây WBS (19 Gói Công Việc)

Bảng dưới đây ánh xạ **1-1** toàn bộ 6 giai đoạn (`1.1` – `1.6`) và 19 gói công việc cấp 3 (`1.1.1` – `1.6.3`) từ tệp [03_wbs_phan_ra_cong_viec.md](./03_wbs_phan_ra_cong_viec.md):

| Mã WBS | Giai đoạn / Gói công việc (Work Package) | Lê Thúy Hiền (PM) | Ngô Thị Thu Lợi (BA) | Nguyễn Thị Huyền Trang (Dev/QA) | GVHD Đỗ Oanh Cường |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1.1** | **Khởi tạo & Xác định phạm vi** | | | | |
| `1.1.1` | Khảo sát nhu cầu chi tiêu sinh viên | A | **R** | C | I |
| `1.1.2` | Xây dựng Tổng quan, Mục tiêu SMART & Project Charter | **A / R** | C | C | I |
| `1.1.3` | Xác định Tuyên bố phạm vi dự án (In-Scope / Out-of-Scope) | A | **R** | C | I |
| **1.2** | **Lập kế hoạch quản lý dự án** | | | | |
| `1.2.1` | Xây dựng cây WBS 3 cấp & Từ điển WBS | **A / R** | C | C | I |
| `1.2.2` | Lập lịch biểu Gantt & Xác định đường găng | **A / R** | C | C | I |
| `1.2.3` | Lập ma trận RACI, Kiểm soát phạm vi & Dự toán chi phí | A | C | **R** | I |
| **1.3** | **Phân tích & Thiết kế hệ thống** | | | | |
| `1.3.1` | Đặc tả yêu cầu nghiệp vụ và chức năng (SRS) | A | **R** | C | I |
| `1.3.2` | Thiết kế kiến trúc 3 tầng & REST API | I | C | **A / R** | I |
| `1.3.3` | Thiết kế CSDL SQLite & Bộ dữ liệu mẫu 12 tháng | I | C | **A / R** | I |
| **1.4** | **Phát triển sản phẩm & Thuật toán** | | | | |
| `1.4.1` | Khởi tạo Database SQLite & Nạp dữ liệu thực nghiệm | I | I | **A / R** | I |
| `1.4.2` | Phát triển Backend API Thu/Chi & Cảnh báo ngân sách | A | C | **R** | I |
| `1.4.3` | Cài đặt Module Dự báo (SMA, WMA, EMA, LR) & Bộ tính sai số | A | I | **R** | C |
| `1.4.4` | Xây dựng Giao diện Web & Biểu đồ trực quan | A | **R** | **R** | I |
| **1.5** | **Kiểm thử & Đánh giá độ chính xác dự báo** | | | | |
| `1.5.1` | Kiểm thử chức năng CRUD & Ngưỡng cảnh báo 80% / 100% | A | C | **R** | I |
| `1.5.2` | Thực nghiệm đánh giá MAE, RMSE, MAPE của 4 mô hình | **A / R** | C | **R** | C |
| `1.5.3` | Thử nghiệm người dùng mẫu (UAT) & Khắc phục lỗi | A | **R** | **R** | I |
| **1.6** | **Giám sát, Tài liệu & Bàn giao NCKH** | | | | |
| `1.6.1` | Quản lý rủi ro, Họp nhóm & Báo cáo tiến độ EVM | A | C | **R** | I |
| `1.6.2` | Biên soạn Báo cáo tổng kết đề tài NCKH | **A / R** | **R** | **R** | C |
| `1.6.3` | Đóng gói kho GitHub & Nghiệm thu sản phẩm | **A / R** | I | I | I / Nghiệm thu |

### Giải thích nhanh phân công theo vai trò
- **Lê Thúy Hiền (PM):** Giữ vai trò điều phối và chịu trách nhiệm cuối cùng (`A`) cho toàn bộ tiến độ 10 tuần; trực tiếp làm tổng quan/Project Charter (`1.1.2`), WBS (`1.2.1`), Gantt (`1.2.2`), cùng phân tích kết quả thực nghiệm NCKH (`1.5.2`), tổng hợp báo cáo (`1.6.2`) và kiểm soát đóng gói GitHub (`1.6.3`).
- **Ngô Thị Thu Lợi (BA):** Phụ trách chính (`R`) các phần liên quan đến người dùng và nghiệp vụ: khảo sát sinh viên (`1.1.1`), tuyên bố phạm vi (`1.1.3`), đặc tả yêu cầu (`1.3.1`), cùng xây dựng giao diện dễ dùng (`1.4.4`), cho sinh viên dùng thử UAT (`1.5.3`) và viết báo cáo (`1.6.2`).
- **Nguyễn Thị Huyền Trang (Dev/QA):** Phụ trách chính (`R` hoặc `A / R`) các phần kỹ thuật, số liệu và kiểm soát: RACI/chi phí (`1.2.3`), thiết kế hệ thống & CSDL (`1.3.2`, `1.3.3`), lập trình CSDL/Backend/thuật toán dự báo (`1.4.1`–`1.4.4`), kiểm thử & thực nghiệm (`1.5.1`–`1.5.3`) và theo dõi rủi ro (`1.6.1`).
- **GVHD Đỗ Oanh Cường:** Đóng vai trò theo dõi tiến độ (`I`), tham vấn chuyên môn ở các phần thuật toán và báo cáo NCKH (`C`), và nghiệm thu cuối kỳ (`1.6.3`).

---

## 3. Quy Trình Kiểm Soát Thay Đổi Phạm Vi (Change Control Process)

### 3.1. Mục đích
Trong quá trình làm đồ án NCKH, nhóm rất dễ gặp tình trạng **"phình phạm vi" (Scope Creep)** — tức là nghĩ thêm nhiều tính năng mới ngoài kế hoạch ban đầu (ví dụ: tích hợp quét hóa đơn bằng camera, làm app Android riêng, dùng mô hình AI Deep Learning...). Nếu tự ý thêm vào giữa chừng, nhóm sẽ bị quá tải và trễ hạn nộp tuần 10.

Quy trình kiểm soát phạm vi giúp mọi thay đổi liên quan đến phạm vi (`02_tuyen_bo_pham_vi.md`) và các gói việc WBS (`03_wbs_phan_ra_cong_viec.md`) đều được **cả nhóm đánh giá kỹ tác động** trước khi quyết định thực hiện.

### 3.2. Quy trình 5 bước xử lý Yêu cầu thay đổi (Change Request — CR)

```text
[1. Đề xuất CR] ──▶ [2. Đánh giá tác động] ──▶ [3. Họp duyệt (PM)] ──▶ [4. Cập nhật WBS/Phạm vi] ──▶ [5. Thực hiện & Lưu vết]
```

1. **Bước 1 — Đề xuất thay đổi (Submit Change Request):**
   - Bất kỳ thành viên nào (hoặc theo góp ý của GVHD) khi muốn thêm, bớt hoặc điều chỉnh gói công việc/tính năng đều nêu rõ lý do và nội dung đề xuất trong buổi họp nhóm.
2. **Bước 2 — Đánh giá tác động (Impact Analysis):**
   - **BA** xem xét thay đổi có phục vụ trực tiếp mục tiêu của đề tài NCKH hay không.
   - **Dev/QA** ước lượng thêm số giờ công phát triển/kiểm thử và mức độ ảnh hưởng đến CSDL/API hiện tại.
   - **PM** kiểm tra xem có ảnh hưởng tới đường găng (`1.1.1 → ... → 1.6.3`) hay quỹ thời gian 10 tuần không.
3. **Bước 3 — Xem xét và Phê duyệt (Review & Decision):**
   - Nhóm trưởng (**PM**) chủ trì trao đổi cả 3 thành viên để chốt quyết định:
     - **Chấp nhận (Approved):** Nếu thay đổi nhỏ, hữu ích cho đề tài và không làm trễ hạn tuần 10. *(Nếu thay đổi làm đổi tên đề tài hoặc mục tiêu lớn, phải xin ý kiến đồng ý của GVHD Đỗ Oanh Cường).*
     - **Từ chối / Hoãn (Rejected / Deferred):** Nếu tốn nhiều thời gian hoặc vượt phạm vi hiện tại; ghi nhận lại để đưa vào mục *"Hướng phát triển trong tương lai"* của báo cáo.
4. **Bước 4 — Cập nhật hồ sơ gốc (Update Baseline):**
   - Nếu được duyệt, nhóm cập nhật đồng bộ lại `02_tuyen_bo_pham_vi.md`, gói việc tương ứng trong `03_wbs_phan_ra_cong_viec.md` và bảng RACI ở tệp này trước khi bắt tay vào làm.
5. **Bước 5 — Thực hiện và Lưu vết (Execute & Log):**
   - Thành viên phụ trách triển khai phần được duyệt, ghi lại kết quả vào bảng **Sổ theo dõi thay đổi (Change Log)** ở mục 4 và commit lên nhánh `nhom12-66httt1`.

---

## 4. Bảng Theo Dõi Thay Đổi Phạm Vi & Ví Dụ Minh Họa (Change Log)

| Mã CR | Thời điểm | Người đề xuất | Nội dung đề xuất thay đổi | Đánh giá tác động (Thời gian / Kỹ thuật) | Quyết định | Ghi chú cập nhật |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- |
| **CR-01** | Tuần 05 | Nguyễn Thị Huyền Trang | Bổ sung bộ lọc **dự báo theo từng danh mục riêng lẻ** (như *Ăn uống*, *Đi lại*) bên cạnh tổng chi tiêu tháng trong gói `1.4.3` và `1.5.2`. | Tăng thêm ~3 giờ code API và giao diện chọn danh mục; giúp kết quả NCKH phân tích rõ hơn khi tách chi phí cố định và biến đổi. Không trễ hạn đường găng. | **Chấp nhận** | Đã cập nhật vào mô tả gói `1.5.2` trong WBS và hoàn thành ở tuần 7–9. |
| **CR-02** | Tuần 06 | Ngô Thị Thu Lợi | Tích hợp chức năng **chụp ảnh hóa đơn tự động nhập liệu (OCR)**. | Cần tích hợp thư viện nhận diện ảnh nặng, tốn >20 giờ học và xử lý lỗi tiếng Việt; có nguy cơ trễ hạn các gói `1.5.1`–`1.6.2`. | **Từ chối (Hoãn)** | Không đưa vào WBS hiện tại; lưu lại cho mục *"Hướng phát triển tương lai"* trong báo cáo `1.6.2`. |
