# 04. Phân Công Trách Nhiệm (RACI) Và Kiểm Soát Phạm Vi

## 1. Giới Thiệu Mô Hình Phân Công RACI

Để mọi thành viên trong nhóm biết rõ mình cần làm gì, ai là người chịu trách nhiệm cuối cùng và tránh tình trạng làm trùng việc hoặc bỏ sót đầu việc, nhóm sử dụng ma trận **RACI** với 4 vai trò:

- **R (Responsible — Người trực tiếp thực hiện):** Người bắt tay vào làm công việc và tạo ra sản phẩm của gói việc đó.
- **A (Accountable — Người chịu trách nhiệm cuối cùng / Phê duyệt):** Người kiểm tra chất lượng cuối cùng và chịu trách nhiệm nếu công việc chậm hoặc sai sót. *(Quy tắc: Mỗi công việc chỉ có duy nhất **01 người giữ vai trò A**).*
- **C (Consulted — Người được tham vấn / Góp ý):** Người đóng góp ý kiến chuyên môn trước khi hoàn thiện công việc (trao đổi hai chiều).
- **I (Informed — Người được thông báo):** Người được cập nhật tiến độ hoặc kết quả sau khi công việc hoàn thành (thông báo một chiều).

---

## 2. Ma Trận RACI Ánh Xạ Theo Các Gói Công Việc WBS

Các gói công việc dưới đây được đồng bộ theo cấu trúc WBS 3 cấp của dự án (tương ứng tệp `03_wbs_phan_ra_cong_viec.md`):

| Mã WBS | Giai đoạn / Gói công việc (Work Package) | Lê Thúy Hiền (PM) | Ngô Thị Thu Lợi (BA) | Nguyễn Thị Huyền Trang (Dev/QA) | GVHD Đỗ Oanh Cường |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1.1** | **Khởi tạo & Xác định phạm vi** | | | | |
| 1.1.1 | Xác định tổng quan, mục tiêu SMART & Stakeholders | **A / R** | C | C | I |
| 1.1.2 | Lập tuyên bố phạm vi (In-Scope / Out-of-Scope) | A | **R** | C | I |
| 1.1.3 | Xây dựng cấu trúc WBS & Từ điển WBS | **A / R** | C | C | I |
| 1.1.4 | Lập ma trận RACI & Quy trình kiểm soát phạm vi | A | C | **R** | I |
| **1.2** | **Khảo sát & Chuẩn bị dữ liệu NCKH** | | | | |
| 1.2.1 | Khảo sát thói quen chi tiêu sinh viên | A | **R** | C | I |
| 1.2.2 | Tìm hiểu công thức 4 phương pháp dự báo (SMA, WMA, EMA, LR) | C | C | **A / R** | C |
| 1.2.3 | Thu thập & chuẩn hóa bộ dữ liệu chi tiêu mẫu 12 tháng | A | C | **R** | I |
| **1.3** | **Phân tích & Thiết kế hệ thống** | | | | |
| 1.3.1 | Đặc tả chức năng & luồng cảnh báo (80% / 100%) | A | **R** | C | I |
| 1.3.2 | Thiết kế cơ sở dữ liệu (CSDL) & cấu trúc API | I | C | **A / R** | I |
| 1.3.3 | Thiết kế giao diện màn hình (Mockup / UI) | A | **R** | C | I |
| **1.4** | **Xây dựng ứng dụng & Module dự báo** | | | | |
| 1.4.1 | Khởi tạo CSDL & nạp dữ liệu mẫu | I | I | **A / R** | I |
| 1.4.2 | Lập trình chức năng Thu/Chi & Cảnh báo vượt ngân sách | A | C | **R** | I |
| 1.4.3 | Cài đặt 4 phương pháp dự báo & tính MAE, RMSE, MAPE | A | I | **R** | I |
| 1.4.4 | Lập trình giao diện Web & Biểu đồ trực quan | A | **R** | **R** | I |
| **1.5** | **Kiểm thử & Đánh giá kết quả NCKH** | | | | |
| 1.5.1 | Kiểm thử chức năng & tình huống cảnh báo ngân sách | A | C | **R** | I |
| 1.5.2 | Chạy thực nghiệm so sánh sai số 4 phương pháp dự báo | **A / R** | C | **R** | C |
| 1.5.3 | Dùng thử thực tế với sinh viên & sửa lỗi giao diện | A | **R** | **R** | I |
| **1.6** | **Tổng kết & Bàn giao dự án** | | | | |
| 1.6.1 | Tổng hợp báo cáo NCKH & kết luận phương pháp tối ưu | **A / R** | **R** | **R** | C |
| 1.6.2 | Kiểm tra cấu trúc GitHub & nộp bài nghiệm thu | **A / R** | I | I | **Phê duyệt** |

### Ghi chú phân chia công việc nhanh cho nhóm 3 người
- **Lê Thúy Hiền (PM):** Giữ vai trò điều phối chung (`A` ở hầu hết các mốc), phụ trách trực tiếp mục tiêu dự án, WBS, đồng hành phân tích kết quả thực nghiệm và kiểm soát việc nộp bài trên GitHub.
- **Ngô Thị Thu Lợi (BA):** Phụ trách chính phần nghiệp vụ gồm khảo sát sinh viên, tuyên bố phạm vi, mô tả chức năng và thiết kế/trải nghiệm giao diện để ứng dụng dễ dùng với sinh viên.
- **Nguyễn Thị Huyền Trang (Dev/QA):** Phụ trách chính phần kỹ thuật gồm RACI/kiểm soát phạm vi, nghiên cứu công thức dự báo, thiết kế CSDL, lập trình backend/thuật toán và kiểm thử.

---

## 3. Quy Trình Kiểm Soát Thay Đổi Phạm Vi (Change Control Process)

### 3.1. Mục đích
Trong quá trình làm đồ án NCKH, nhóm rất dễ gặp tình trạng **"phình phạm vi" (Scope Creep)** — tức là nghĩ thêm nhiều tính năng hay nhưng không nằm trong kế hoạch ban đầu (ví dụ: tích hợp quét hóa đơn bằng camera, làm app Android riêng, dùng mô hình AI Deep Learning...). Nếu tự ý thêm vào giữa chừng, nhóm sẽ bị thiếu thời gian và không kịp hoàn thành phần cốt lõi.

Quy trình kiểm soát phạm vi giúp mọi thay đổi đều được **cả nhóm cân nhắc kỹ về thời gian và công sức** trước khi quyết định làm hay không.

### 3.2. Quy trình 5 bước xử lý Yêu cầu thay đổi (Change Request — CR)

```text
[1. Đề xuất CR] ──▶ [2. Đánh giá tác động] ──▶ [3. Họp duyệt (PM)] ──▶ [4. Cập nhật tài liệu] ──▶ [5. Thực hiện & Lưu vết]
```

1. **Bước 1 — Đề xuất thay đổi (Submit Change Request):**
   - Bất kỳ thành viên nào (hoặc theo góp ý của Giảng viên hướng dẫn) khi muốn thêm, bớt hoặc sửa tính năng so với tệp `02_tuyen_bo_pham_vi.md` đều phải nêu rõ lý do trong buổi họp nhóm hoặc ghi vào phiếu đề xuất ngắn.
2. **Bước 2 — Đánh giá tác động (Impact Analysis):**
   - **BA** kiểm tra xem thay đổi có phục vụ mục tiêu chính của đề tài NCKH hay không.
   - **Dev/QA** ước lượng thêm thay đổi này cần bao nhiêu giờ lập trình/kiểm thử, có làm trễ lịch các tuần còn lại hay không.
3. **Bước 3 — Xem xét và Phê duyệt (Review & Decision):**
   - Nhóm trưởng (**PM**) chủ trì trao đổi cả 3 thành viên để chốt một trong 3 phương án:
     - **Chấp nhận (Approved):** Nếu thay đổi nhỏ, cần thiết cho đề tài và không làm trễ hạn tuần 10. *(Nếu là thay đổi lớn ảnh hưởng tên đề tài hoặc mục tiêu NCKH, phải xin ý kiến đồng ý của GVHD Đỗ Oanh Cường trước).*
     - **Từ chối / Hoãn (Rejected / Deferred):** Nếu tốn quá nhiều công sức hoặc vượt trình độ/thời gian hiện có; ghi nhận lại để đưa vào mục *"Hướng phát triển trong tương lai"* của báo cáo.
4. **Bước 4 — Cập nhật hồ sơ phạm vi (Update Baseline):**
   - Chỉ khi được phê duyệt, BA và PM mới cập nhật lại nội dung ở `02_tuyen_bo_pham_vi.md`, bổ sung gói việc vào `03_wbs_phan_ra_cong_viec.md` và phân công người làm trên bảng RACI.
5. **Bước 5 — Thực hiện và Lưu vết (Execute & Log):**
   - Thành viên được phân công tiến hành làm phần bổ sung, đồng thời ghi chú lại vào **Sổ theo dõi thay đổi (Change Log)** ở mục 4 dưới đây và đẩy lên nhánh `nhom12-66httt1` trên GitHub.

---

## 4. Mẫu Phiếu Đề Xuất Thay Đổi & Ví Dụ Minh Họa (Change Log)

Để dễ áp dụng trong thực tế, nhóm sử dụng bảng theo dõi thay đổi đơn giản dưới đây:

| Mã CR | Ngày đề xuất | Người đề xuất | Nội dung đề xuất thay đổi | Đánh giá tác động (Thời gian / Kỹ thuật) | Quyết định | Ghi chú xử lý |
| :---: | :---: | :--- | :--- | :--- | :---: | :--- |
| **CR-01** | Tuần 05 | Nguyễn Thị Huyền Trang | Bổ sung bộ lọc **dự báo theo từng danh mục riêng lẻ** (như *Ăn uống*, *Đi lại*) ngoài tổng chi tiêu tháng. | Tăng thêm ~3 giờ code API và giao diện chọn danh mục; giúp kết quả NCKH phân tích sâu hơn khi tách chi phí cố định và biến đổi. Không ảnh hưởng hạn nộp. | **Chấp nhận** | Đã cập nhật vào phạm vi và giao Dev thực hiện ở tuần 7. |
| **CR-02** | Tuần 06 | Ngô Thị Thu Lợi | Tích hợp chức năng **chụp ảnh hóa đơn tự động nhập liệu (OCR)**. | Cần tích hợp thư viện nhận diện ảnh nặng, tốn >20 giờ học và xử lý lỗi tiếng Việt; có nguy cơ trễ hạn phần đánh giá mô hình dự báo. | **Từ chối (Hoãn)** | Đưa vào mục *"Hướng phát triển tương lai"* trong báo cáo tổng kết. |
