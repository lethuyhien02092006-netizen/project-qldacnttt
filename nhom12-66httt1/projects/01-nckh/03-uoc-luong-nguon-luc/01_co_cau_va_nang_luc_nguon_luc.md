# 01. CƠ CẤU NGUỒN LỰC (RBS) VÀ NĂNG LỰC THỰC TẾ CỦA NHÓM

* **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT)
* **Đề tài NCKH:** Xây dựng ứng dụng quản lý chi tiêu & cảnh báo vượt ngân sách cho sinh viên, đánh giá độ chính xác của các phương pháp dự báo chi tiêu đơn giản
* **Nhóm thực hiện:** `nhom12-66httt1` (Nhóm 12 – Lớp 66HTTT1)
* **Giảng viên hướng dẫn:** Thầy Đỗ Oanh Cường
* **Ràng buộc Baseline (Nhiệm vụ 01):** Thời gian `10 tuần` | Nhân sự `3 thành viên` | Quỹ giờ định mức `300 giờ công` | Ngân sách quy đổi `15.000.000 VNĐ`

---

## 1. Cấu Trúc Phân Rã Nguồn Lực (Resource Breakdown Structure – RBS)

Nhóm nhận diện đầy đủ **4 nhóm nguồn lực** phục vụ triển khai đồng thời bài toán phần mềm ứng dụng (Web Prototype Python + SQLite + HTML/CSS/JS) và bài toán nghiên cứu khoa học (đánh giá 4 mô hình dự báo chuỗi thời gian `SMA`, `WMA`, `EMA`, `Linear Regression`):

| Mã RBS | Nhóm nguồn lực | Thành phần chi tiết | Định lượng / Quy mô | Đơn vị đo |
| :--- | :--- | :--- | :--- | :--- |
| **RBS-1** | **Nhân lực (Human Resources)** |  |  |  |
| RBS-1.1 | Trưởng nhóm / Project Manager (`PM`) | **Lê Thúy Hiền** (MSV: `2451160773`) – điều phối tiến độ, quản lý phạm vi, lập kế hoạch WBS/Gantt, thực nghiệm NCKH & tổng hợp báo cáo | `105,0` giờ khả dụng (10 tuần, `Focus Factor = 0,75`) | Giờ công (`person-hours`) |
| RBS-1.2 | Phân tích nghiệp vụ (`BA`) | **Ngô Thị Thu Lợi** (MSV: `2451160806`) – khảo sát nhu cầu, đặc tả SRS, thiết kế giao diện UI/UX, tổ chức UAT & biên soạn báo cáo | `97,5` giờ khả dụng (10 tuần, `Focus Factor = 0,75`) | Giờ công (`person-hours`) |
| RBS-1.3 | Lập trình & Kiểm thử (`Dev/QA Lead`) | **Nguyễn Thị Huyền Trang** (MSV: `2451160839`) – thiết kế kiến trúc & CSDL SQLite, lập trình Backend API, cài đặt 4 thuật toán dự báo, kiểm thử tự động `test_app.py`, quản trị rủi ro & EVM | `105,0` giờ khả dụng (10 tuần, `Focus Factor = 0,75`) | Giờ công (`person-hours`) |
| **RBS-2** | **Hạ tầng tính toán & Thiết bị (Hardware / Compute)** |  |  |  |
| RBS-2.1 | Máy tính cá nhân của 3 thành viên | 03 Laptop cá nhân chạy cục bộ (Localhost) để lập trình Python, truy vấn SQLite, chạy kiểm thử và soạn thảo báo cáo | `3` máy (`8–16 GB RAM`, CPU đa nhân, không yêu cầu GPU rời) | Máy tính |
| RBS-2.2 | Môi trường Cloud / GPU | Không sử dụng GPU Cloud trả phí (Google Colab/Kaggle chỉ dự phòng nếu cần chạy đối chiếu nhanh; đề tài loại trừ Deep Learning nên CPU laptop đáp ứng 100%) | `0` giờ GPU thuê ngoài | Giờ GPU |
| **RBS-3** | **Phần mềm, Công cụ & Dữ liệu (Software, APIs & Data)** |  |  |  |
| RBS-3.1 | Công cụ lập trình & Quản lý dự án | Visual Studio Code, Python 3.x, SQLite3, Git, GitHub & GitHub Projects | `3` tài khoản cá nhân (miễn phí / bản giáo dục) | Tài khoản |
| RBS-3.2 | Thư viện & Ngôn ngữ phát triển | Python standard library (`http.server`, `sqlite3`, `math`, `statistics`, `unittest`) và thư viện kiểm thử tùy chọn (`pytest`); có thể dùng Flask nếu được chọn làm web framework; HTML5/CSS3/JavaScript thuần + thư viện biểu đồ JS nhẹ | Mã nguồn mở, không tốn phí bản quyền | Bộ thư viện |
| RBS-3.3 | Công cụ tài liệu, khảo sát & họp nhóm | Google Forms (khảo sát nhu cầu & UAT sinh viên 66HTTT1), Markdown, công cụ xuất PDF (`baocao_doan.pdf`), Google Meet/Zalo | `3` tài khoản miễn phí | Tài khoản |
| RBS-3.4 | API bên thứ ba | Không tích hợp Open Banking, ví điện tử hay LLM API trả phí (nằm trong danh sách Out-of-Scope) | `0` API trả phí | Token / Lượt gọi |
| RBS-3.5 | Bộ dữ liệu NCKH | Tập dữ liệu chuỗi thời gian chi tiêu sinh viên chuẩn hóa `12 tháng` (tự thu thập/tổng hợp từ khảo sát ẩn danh & dữ liệu mẫu chuẩn hóa trong `seed_data.sql`) | `1` bộ dữ liệu (`12` tháng liên tục theo danh mục, `< 50 MB`) | Tháng / Dung lượng |
| **RBS-4** | **Ngân sách & Dự phòng (Budget & Contingency)** |  |  |  |
| RBS-4.1 | Chi phí trực tiếp (hạ tầng, API, tên miền, in ấn) | Công cụ/mã nguồn mở `0 VNĐ`; chi phí in ấn tài liệu/biên bản bảo vệ dự kiến `200.000 VNĐ` | `200.000` | VNĐ |
| RBS-4.2 | Chi phí nhân công quy đổi giả định | Quy đổi theo tổng nỗ lực cơ sở `244,31 giờ` và đơn giá `52.000 VNĐ/giờ` trong Tệp 02 | `12.704.120` | VNĐ |
| RBS-4.3 | Quỹ dự phòng rủi ro (`Contingency Reserve`) | Dự phòng `15%` trên tổng chi phí cơ sở và tổng nỗ lực cơ sở theo Tệp 02 để ứng phó rủi ro kỹ thuật/tiến độ | `15%` (`36,65 giờ`; `1.935.618 VNĐ`) | % / giờ / VNĐ |

---

## 2. Hồ Sơ Nhân Lực & Ma Trận Kỹ Năng (Skill Matrix)

### 2.1. Thông tin vai trò và mức độ tham gia

| STT | Họ và tên | Mã SV | Tài khoản GitHub | Vai trò chính | Gói WBS phụ trách chính (theo RACI) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | **Lê Thúy Hiền** | `2451160773` | `lethuyhien02092006-netizen` | Project Manager (`PM`) | Chịu trách nhiệm duyệt (`A`) toàn bộ 19 gói; trực tiếp thực hiện (`A/R`) 1.1.2, 1.2.1, 1.2.2, 1.5.2, 1.6.2, 1.6.3 |
| 2 | **Ngô Thị Thu Lợi** | `2451160806` | `tluiho1` | Business Analyst (`BA`) | Trực tiếp thực hiện (`R`) 1.1.1, 1.1.3, 1.3.1, 1.4.4 (UI/UX), 1.5.3, phối hợp 1.6.2 |
| 3 | **Nguyễn Thị Huyền Trang** | `2451160839` | `neyuhchann161-art` | Dev / QA Lead | Trực tiếp thực hiện (`R` / `A/R`) 1.2.3, 1.3.2, 1.3.3, 1.4.1, 1.4.2, 1.4.3, 1.4.4, 1.5.1, 1.5.2, 1.6.1 |

### 2.2. Ma trận kỹ năng cốt lõi (Skill Matrix – Thang điểm 1 đến 5)

**Quy ước thang điểm:** `1` = Mới biết cơ bản | `2` = Thực hiện được dưới sự hướng dẫn | `3` = Làm việc độc lập tốt | `4` = Thành thạo, xử lý được tình huống phức tạp | `5` = Chuyên sâu, có thể hướng dẫn người khác.

| Mã kỹ năng | Nhóm kỹ năng cốt lõi của đề tài NCKH | Lê Thúy Hiền (PM) | Ngô Thị Thu Lợi (BA) | Nguyễn Thị Huyền Trang (Dev/QA) | Mức yêu cầu tối thiểu của đề tài | Nhận xét sơ bộ (Skill Gap / SPOF) |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **SK-01** | Quản lý dự án (WBS, Gantt, RACI, EVM, Git/GitHub) | **4** | 3 | 3 | 3 | Đáp ứng tốt; PM làm chủ điều phối |
| **SK-02** | Phân tích nghiệp vụ (Khảo sát, SRS, kịch bản UAT) | 3 | **4** | 2 | 3 | Đáp ứng tốt; BA phụ trách chính |
| **SK-03** | Thiết kế CSDL & SQLite (`schema.sql`, `seed_data.sql`) | 2 | 2 | **4** | 3 | **Lưu ý SPOF:** Chỉ Trang đạt mức 4 |
| **SK-04** | Lập trình Backend Python & REST API (`server.py`, `budget_service.py`) | 2 | 2 | **4** | 4 | **Skill Gap & SPOF:** Chỉ Trang đạt mức 4; Hiền/Lợi ở mức 2 |
| **SK-05** | Thuật toán chuỗi thời gian & Đo sai số (SMA, WMA, EMA, Linear Regression, Walk-forward, MAE/RMSE/MAPE) | **3** | 2 | **3** | 3 | Mức trung bình–khá; cần tham vấn GVHD và dành giờ tự kiểm chứng công thức |
| **SK-06** | Frontend Web Responsive (HTML/CSS/JS & Biểu đồ) | 2 | **3** | **3** | 3 | Lợi (UI/UX) + Trang (tích hợp JS) phối hợp tốt |
| **SK-07** | Kiểm thử tự động (`test_app.py`) & Kiểm soát chất lượng | 2 | 3 | **4** | 3 | Trang chủ trì kiểm thử tự động; Lợi hỗ trợ test nghiệp vụ & UAT |
| **SK-08** | Viết báo cáo khoa học NCKH & Thuyết trình (`baocao_doan.pdf`) | **4** | **4** | 3 | 4 | Đáp ứng tốt; Hiền & Lợi đồng chủ trì biên soạn |

---

## 3. Quỹ Giờ Khả Dụng Thực Tế (`Available Hours`)

### 3.1. Giả định tính toán quỹ giờ (đã trừ lịch học, lịch thi và áp dụng Focus Factor)

* **Thời gian thực hiện dự án:** `10 tuần` (Tuần 1 đến Tuần 10).
* **Lịch bận cố định đã khấu trừ:** Giả định lịch học chính khóa trên lớp (\~18–22 giờ/tuần), thời gian tự học các học phần khác, sinh hoạt cá nhân và **2 tuần cao điểm thi giữa kỳ (Tuần 5) & thi cuối kỳ (Tuần 10)**.
* **Hệ số hiệu suất thực tế (`Focus Factor`):** Áp dụng **`0,75`** (nằm trong chuẩn `0,70–0,80`) để loại trừ thời gian chuyển đổi ngữ cảnh, đọc lại tài liệu và gián đoạn ngoài ý muốn.
* **Công thức:**

  $$
  \text{Available Hours} = \text{Tổng giờ rảnh thô} \times \text{Focus Factor}
  $$

### 3.2. Bảng tổng hợp quỹ giờ khả dụng toàn dự án (10 tuần)

| Thành viên | Vai trò | Số tuần thường (Tuần 1–4, 6–9) | Giờ rảnh / tuần thường | Số tuần thi (Tuần 5, 10) | Giờ rảnh / tuần thi | Tổng giờ rảnh thô (giờ) | Focus Factor | **Quỹ giờ khả dụng thực tế (`Available Hours`)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Lê Thúy Hiền** | PM | 8 tuần | 15,0 h/tuần | 2 tuần | 10,0 h/tuần | 140,0 h | `0,75` | **`105,0 giờ`** |
| **Ngô Thị Thu Lợi** | BA | 8 tuần | 14,0 h/tuần | 2 tuần | 9,0 h/tuần | 130,0 h | `0,75` | **`97,5 giờ`** |
| **Nguyễn Thị Huyền Trang** | Dev/QA | 8 tuần | 15,0 h/tuần | 2 tuần | 10,0 h/tuần | 140,0 h | `0,75` | **`105,0 giờ`** |
| **TỔNG TOÀN NHÓM** | — | **10 tuần** | — | — | — | **410,0 h** | **`0,75`** | **`307,5 giờ`** |

> *Ghi chú:* `300 giờ công` là trần nỗ lực theo Project Baseline; `307,5 giờ` là năng lực khả dụng ước tính, không thay thế trần này. Theo Tệp 02, nhu cầu dự kiến gồm dự phòng là `280,96 giờ`, thấp hơn trần `300 giờ` là `19,04 giờ` và thấp hơn năng lực khả dụng là `26,54 giờ`. Đây là ước tính dựa trên lịch bận giả định; các thành viên cần kiểm tra lịch học/thi cá nhân để hiệu chỉnh nếu có sai lệch.

**Khả dụng sau khi đối chiếu baseline:** `307,5 - 300 = 7,5 giờ` vượt trần nỗ lực của dự án. Khi quản lý thực tế, các giờ bổ sung không được tự động chuyển thành nhân lực tăng thêm; trước khi sử dụng phần vượt trần, PM cần xin chấp thuận điều chỉnh baseline hoặc cân đối công việc trong 300 giờ định mức.

### 3.3. Phân bổ quỹ giờ khả dụng theo giai đoạn thời gian

Bảng dưới đây phân bổ **Capacity theo các giai đoạn thời gian** để đối chiếu **Demand vs. Capacity (`Utilization %`)** trong Tệp 03; các giai đoạn 1.1–1.5 lần lượt ứng với các tuần chính, còn công việc 1.6 được thực hiện xuyên suốt:

| Giai đoạn / khoảng thời gian | Thời gian | Loại tuần | Hiền (PM) | Lợi (BA) | Trang (Dev/QA) | Tổng quỹ giờ giai đoạn |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **1.1 Khởi tạo & Xác định phạm vi** | Tuần 1–2 | 2 tuần thường | 22,50 h | 21,00 h | 22,50 h | **66,00 h** |
| **1.2 Lập kế hoạch QLDA** | Tuần 3 | 1 tuần thường | 11,25 h | 10,50 h | 11,25 h | **33,00 h** |
| **1.3 Phân tích & Thiết kế hệ thống** | Tuần 4–5 | 1 tuần thường + 1 tuần thi GK | 18,75 h | 17,25 h | 18,75 h | **54,75 h** |
| **1.4 Phát triển sản phẩm & Thuật toán** | Tuần 6–8 | 3 tuần thường | 33,75 h | 31,50 h | 33,75 h | **99,00 h** |
| **1.5 Kiểm thử & Thực nghiệm NCKH** | Tuần 9 | 1 tuần thường | 11,25 h | 10,50 h | 11,25 h | **33,00 h** |
| **1.6 Giám sát, Tài liệu hóa & Bàn giao (riêng Tuần 10)** | Tuần 10 | 1 tuần thi CK | 7,50 h | 6,75 h | 7,50 h | **21,75 h** |
| **TỔNG CỘNG (10 TUẦN)** | **Tuần 1–10** | **8 thường + 2 thi** | **105,00 h** | **97,50 h** | **105,00 h** | **307,50 h** |

*(Lưu ý: Gói `1.6.1` và `1.6.2` thực hiện rải đều từ Tuần 2 đến Tuần 10. Dòng 1.6 trong bảng chỉ thể hiện capacity của Tuần 10; capacity các Tuần 2–9 đã nằm trong các giai đoạn thời gian tương ứng phía trên và không được cộng thêm lần nữa. Khi đánh giá cân bằng tải ở Tệp 03, cần phân bổ effort của hai gói này vào từng tuần thực hiện.)*

---

## 4. Hiện Trạng Hạ Tầng, Công Cụ & Dữ Liệu Hiện Có

### 4.1. Thiết bị phần cứng cá nhân (Laptop)

| Thành viên | Thiết bị | Cấu hình thực tế / Giả định | Vai trò sử dụng trong dự án | Đánh giá đáp ứng |
| :--- | :--- | :--- | :--- | :---: |
|  **Lê Thúy Hiền** | Laptop HP Pavilion (`LAPTOP-H0209`) | **CPU:** Intel Core i5-1135G7 (Gen 11, 2.40 GHz)<br>**RAM:** `8.00 GB` (7.78 GB khả dụng)<br>**GPU:** Intel Iris Xe Graphics<br>**Ổ cứng:** SSD `512 GB` (476 GB thực tế, trống ~210 GB)<br>**HĐH:** Windows 64-bit | Quản lý GitHub Projects, chạy thử nghiệm script đánh giá mô hình, soạn báo cáo | **Đạt chuẩn tốt (Đáp ứng 100%)** |
| **Ngô Thị Thu Lợi** | Laptop Dell (`DESKTOP-4QC8K3A`) | **CPU:** Intel Core i5-1235U (Gen 12, 1.30 GHz)<br>**RAM:** `16.0 GB` (15.7 GB khả dụng)<br>**GPU:** Intel Iris Xe Graphics<br>**Ổ cứng:** SSD `512 GB` (477 GB thực tế, trống ~163 GB)<br>**HĐH:** Windows 64-bit | Thiết kế UI/UX, chạy trình duyệt kiểm thử UAT, biên soạn SRS & báo cáo | **Vượt mức yêu cầu (Đáp ứng 100%)** |
| **Nguyễn Thị Huyền Trang** | Laptop Lenovo ThinkPad (`Admin`) | **CPU:** Intel Core i5-8250U (Gen 8, 1.60 GHz – 1.80 GHz)<br>**RAM:** `8.00 GB` (7.90 GB khả dụng)<br>**Ổ cứng:** SSD tối thiểu `256 GB` *(cần xác nhận dung lượng thực tế)*<br>**HĐH:** Windows 64-bit | Chạy Python Local Server, SQLite, cài đặt 4 thuật toán & chạy `test_app.py` | **Đạt chuẩn tối thiểu (Đáp ứng 100%)** |

#### Chi tiết đánh giá thiết bị từng thành viên

1. **Lê Thúy Hiền — HP Pavilion (`LAPTOP-H0209`)**
   * **Thông số thực tế:** CPU 11th Gen Intel Core i5-1135G7 (4 nhân 8 luồng, 2.40 GHz), RAM `8.00 GB` (7.78 GB khả dụng), GPU Intel Iris Xe Graphics, ổ cứng SSD `512 GB` (476 GB hiển thị thực tế, còn trống ~210 GB), hệ điều hành Windows 64-bit.
   * **Đánh giá đáp ứng:** Cấu hình ổn định, đáp ứng tốt toàn bộ tác vụ quản lý dự án trên trình duyệt (GitHub Projects, biểu đồ Gantt), chạy các script thực nghiệm đánh giá độ đo mô hình dự báo (`MAE`, `RMSE`, `MAPE`) và tổng hợp báo cáo khoa học `baocao_doan.pdf`. **Đạt chuẩn tốt, đáp ứng 100%.**

2. **Ngô Thị Thu Lợi — Dell Inspiron(`DESKTOP-4QC8K3A`)**
   * **Thông số thực tế:** CPU 12th Gen Intel Core i5-1235U (10 nhân 12 luồng, 1.30 GHz), RAM `16.0 GB` (15.7 GB khả dụng), GPU Intel Iris Xe Graphics, ổ cứng SSD `512 GB` (477 GB hiển thị thực tế, còn trống ~163 GB), hệ điều hành Windows 64-bit.
   * **Đánh giá đáp ứng:** Cấu hình vượt xa mức tối thiểu giả định. Dung lượng RAM `16 GB` cùng card đồ họa Iris Xe đảm bảo thiết kế UI/UX (Figma, Draw.io), kiểm thử giao diện UAT đa trình duyệt và biên soạn tài liệu SRS/báo cáo dung lượng lớn mượt mà. **Vượt chuẩn giả định, đáp ứng 100%.**

3. **Nguyễn Thị Huyền Trang — Lenovo ThinkPad (`Admin`)**
   * **Thông số thực tế:** CPU Intel Core i5-8250U (Gen 8, 4 nhân 8 luồng, 1.60 GHz – 1.80 GHz), RAM `8.00 GB` (7.90 GB khả dụng), ổ cứng SSD tối thiểu `256 GB` *(cần bổ sung dung lượng thực tế)*, hệ điều hành Windows 64-bit.
   * **Đánh giá đáp ứng:** Khớp đúng chuẩn cấu hình tối thiểu đề ra. Vi xử lý 4 nhân 8 luồng và RAM `8 GB` đáp ứng ổn định việc vận hành Python Local Server, truy vấn cơ sở dữ liệu SQLite, cài đặt 4 thuật toán gợi ý và thực thi bộ kiểm thử tự động `test_app.py`. **Đạt chuẩn tối thiểu, đáp ứng 100%.**

### 4.2. Công cụ phần mềm, quản trị & nguồn dữ liệu

| Hạng mục | Tên công cụ / Nguồn | Mục đích sử dụng | Chi phí | Trạng thái sẵn sàng |
| :--- | :--- | :--- | :---: | :---: |
| Quản lý mã nguồn & Tiến độ | Git, GitHub (`nhom12-66httt1`), GitHub Projects | Lưu trữ mã nguồn, phân rã Issues/Milestones, theo dõi Estimate & Target Date | `0 VNĐ` | Đã sẵn sàng từ Task 02 |
| Môi trường phát triển (IDE) | Visual Studio Code + Python 3.x + SQLite3 | Lập trình `server.py`, `budget_service.py`, `forecasting.py`, `test_app.py`, HTML/CSS/JS | `0 VNĐ` | Kế hoạch sử dụng chung; cần xác nhận phiên bản đã cài trên 3 máy |
| Khảo sát & UAT | Google Forms, Google Sheets | Khảo sát nhu cầu sinh viên lớp 66HTTT1 (GĐ 1.1) và thu thập phản hồi UAT (GĐ 1.5) | `0 VNĐ` | Đã sẵn sàng |
| Dữ liệu nghiên cứu | Bộ dữ liệu chi tiêu sinh viên `12 tháng` (`seed_data.sql`) | Huấn luyện & đánh giá Walk-forward 4 mô hình (`MAE`, `RMSE`, `MAPE`) | `0 VNĐ` | Dự kiến xây dựng & chuẩn hóa ở GĐ 1.3 |
| Tài liệu & Báo cáo | Markdown, LaTeX / Word → PDF (`baocao_doan.pdf`) | Lưu trữ hồ sơ QLDA trên GitHub và xuất báo cáo NCKH nộp Hội đồng | `0 VNĐ` | Đã sẵn sàng |
| Dữ liệu nghiên cứu | Bộ dữ liệu chi tiêu sinh viên `12 tháng` (`seed_data.sql`) | Huấn luyện & đánh giá Walk-forward 4 mô hình (`MAE`, `RMSE`, `MAPE`) | `0 VNĐ` | Dự kiến xây dựng & chuẩn hóa ở GĐ 1.3 |
| Tài liệu & Báo cáo | Markdown, LaTeX / Word → PDF (`baocao_doan.pdf`) | Lưu trữ hồ sơ QLDA trên GitHub và xuất báo cáo NCKH nộp Hội đồng | `0 VNĐ` | Đã sẵn sàng |

### 4.3. Giới hạn nguồn lực và phương án thay thế

| Nguồn lực | Khả năng cung ứng hiện tại | Giới hạn / rủi ro | Phương án thay thế / điều kiện |
|---|---|---|---|
| Laptop cá nhân | 3 máy; dự kiến RAM 8–16 GB, CPU đa nhân | Cấu hình trong bảng 4.1 là tham khảo, chưa có xác nhận từng máy; thời gian chạy thực tế chưa đo | Chạy thử pipeline trên dữ liệu đại diện; nếu thiếu RAM/thời gian, giảm kích thước thử nghiệm hoặc xử lý theo đợt trên CPU |
| Cloud/GPU miễn phí | Colab/Kaggle chỉ là phương án dự phòng; nhu cầu GPU dự kiến 0 giờ | Hạn mức, thời gian phiên và khả dụng phụ thuộc tài khoản/chính sách, không được xem là Capacity đảm bảo | Dùng laptop CPU và SQLite; các mô hình SMA/WMA/EMA/hồi quy tuyến tính không yêu cầu GPU |
| API/Hosting | Không dự kiến dùng API trả phí; prototype chạy cục bộ | Không có quota/giá API để dự toán vì API trả phí nằm ngoài phạm vi; hosting công khai chưa được chốt | Không gọi API bên ngoài; nếu cần demo công khai, PM chọn phương án miễn phí trước, ghi hạn mức và rà ngân sách nếu chuyển sang trả phí |
| Dataset | Dự kiến 12 tháng, dưới 50 MB; mô tả là khảo sát ẩn danh và dữ liệu mẫu | Chưa ghi nguồn cụ thể, giấy phép/đồng ý sử dụng, số dòng hoặc tình trạng nhãn; có rủi ro không được phép sử dụng | Chỉ dùng khi có minh chứng quyền sử dụng và ẩn danh; nếu không, thay bằng dữ liệu tổng hợp tự tạo hoặc dataset có giấy phép phù hợp |
| Phần mềm/tài khoản | VS Code, Python, SQLite, GitHub và công cụ văn phòng miễn phí/bản giáo dục | Tính năng miễn phí, quyền truy cập và điều khoản có thể thay đổi; không dự toán tiện ích trả phí | Dùng Python/SQLite và Markdown cục bộ; chỉ lưu dữ liệu đã được phép sử dụng và ẩn danh trong kho nhóm |
