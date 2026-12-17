# ĐÁNH GIÁ VÀ CÂN BẰNG NGUỒN LỰC

## 1. Cơ sở đánh giá

- **Dự án:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên, đánh giá các phương pháp dự báo chi tiêu đơn giản.
- **Thời gian kế hoạch:** 10 tuần; nhóm 3 thành viên.
- **Phương pháp:** Bottom-Up và PERT; nỗ lực từng thành viên được phân bổ theo người R. Với Issue có nhiều người R, E được chia đều để lập tải ban đầu. Phần hỗ trợ sau đó được chuyển trong chính E của gói việc, không tạo thêm Issue hay tăng tổng E.
- **Quy tắc làm tròn:** Tính bằng E chưa làm tròn, chỉ làm tròn số hiển thị đến 2 chữ số thập phân. Dự phòng được tính riêng, không phân bổ vào Utilization thành viên.
- **Nguồn đối chiếu:** `02_bang_uoc_luong_pert_wbs.md` (19 gói WBS Cấp 3); quỹ giờ tại `01_co_cau_va_nang_luc_nguon_luc.md`.

## 2. Tổng Demand và Capacity toàn nhóm

| Chỉ số | Giá trị | Cách tính / ghi chú |
|---|---:|---|
| Tổng E cơ sở | **244,33 giờ** | Tổng E PERT chưa làm tròn là 244,333... giờ |
| Contingency Reserve | **36,65 giờ** | 15% × E cơ sở; không gán cho cá nhân |
| Tổng kế hoạch gồm dự phòng | **280,98 giờ** | E cơ sở + dự phòng |
| Tổng Capacity khả dụng | **307,50 giờ** | 105 + 97,5 + 105 giờ |
| Capacity còn lại sau khi giữ dự phòng | **26,52 giờ** | 307,50 - 280,98 |
| Utilization nhóm theo E cơ sở | **79,5%** | 244,333... / 307,50 × 100% |
| Mức sử dụng Capacity nếu giữ đủ dự phòng | **91,4%** | 280,983... / 307,50 × 100%; không phải Utilization của từng người |

Tổng E cơ sở thấp hơn baseline 300 giờ công 55,67 giờ; tổng kế hoạch gồm dự phòng thấp hơn baseline **19,02 giờ**. Các phép tính chi phí tương ứng được ghi tại tệp PERT và RBS.

## 3. Demand/Capacity và Utilization trước cân bằng

Utilization = E được giao / Available Hours × 100%. Trạng thái dùng ngưỡng của bài: dưới 60% là Dư tải; 60–85% là Tối ưu; trên 85% đến 100% là Cận biên; trên 100% là Quá tải.

| Thành viên | Vai trò | Available Hours | E được giao trước cân bằng | Utilization | Trạng thái |
|---|---|---:|---:|---:|---|
| Lê Thúy Hiền | PM | 105,00 | 46,72 | 44,5% | Dư tải |
| Ngô Thị Thu Lợi | BA | 97,50 | 55,89 | 57,3% | Dư tải |
| Nguyễn Thị Huyền Trang | Dev/QA | 105,00 | 141,72 | 135,0% | Quá tải |
| **Tổng** |  | **307,50** | **244,33** | **79,5%** |  |

Số E trước cân bằng được tính từ 19 gói theo phân công R trong RACI. E của các Issue nhiều R được chia đều cho mục đích tính tải ban đầu; số liệu không phải timesheet.

## 4. Kế hoạch Resource Smoothing và Demand sau cân bằng

Nhóm giữ nguyên người R/Assignee của Issue. PM và BA nhận các phần việc phù hợp với vai trò (chuẩn hóa dữ liệu, UI/UX, kiểm thử nghiệp vụ, phân tích kết quả, họp và biên tập). Đây là chuyển phần việc trong E hiện có, không thay đổi Acceptance Criteria, Out-of-Scope hoặc tổng E.

Ngày lập phương án: **17/12/2026**. Đây là ngày ghi nhận phương án trong tài liệu; chỉ xem là ngày thay đổi trên GitHub sau khi PM xác nhận và cập nhật Issue/Project.

| WBS / Issue | Phần việc chuyển từ Trang | Người nhận | Giờ chuyển | Ngày đề xuất áp dụng | Cơ sở phân công |
|---|---|---|---:|---|---|
| 1.3.3 / #8 | Pair Work schema 1 giờ với mỗi người; chuẩn hóa/làm sạch dữ liệu | Hiền (1,00); Lợi (5,00) | 6,00 | 17/12/2026* | Trang giữ thiết kế schema; phần ghép cặp nằm trong E gói |
| 1.4.2 / #10 | Pair Work 1,5 giờ với từng người về endpoint/CRUD/cảnh báo | Hiền (3,00); Lợi (3,00) | 6,00 | 17/12/2026* | Trang vẫn R; người hỗ trợ tham gia theo cặp và review |
| 1.4.4 / #12 | HTML/CSS, UX và bố cục biểu đồ | Lợi (5,00) | 5,00 | 17/12/2026* | Phù hợp UI/UX; Trang tập trung ghép API |
| 1.5.1 / #13 | Kịch bản test nghiệp vụ và kiểm thử thủ công | Lợi (6,00) | 6,00 | 17/12/2026* | Lợi làm test nghiệp vụ; Trang giữ phần tự động hóa |
| 1.5.2 / #14 | Phân tích kết quả; Pair Work kiểm chứng công thức với Lợi | Hiền (6,17); Lợi (1,00) | 7,17 | 17/12/2026* | Hiền là R của gói thực nghiệm; phiên ghép cặp nằm trong E gói |
| 1.5.3 / #15 | Điều phối UAT và tổng hợp phản hồi | Lợi (3,00) | 3,00 | 17/12/2026* | Phù hợp BA/UAT |
| 1.6.1 / #16 | Chủ trì họp, biên bản, tổng hợp rủi ro/EVM | Hiền (13,00) | 13,00 | 17/12/2026* | Hiền là A; Trang tiếp tục cập nhật sổ rủi ro/EVM |
| 1.6.2 / #17 | Biên tập báo cáo và slide | Hiền (1,83); Lợi (2,00) | 3,83 | 17/12/2026* | Hiền/Lợi tiếp tục phần báo cáo; Trang giữ nội dung kỹ thuật |
| **Tổng** |  | **Hiền: 25,00; Lợi: 25,00** | **50,00** |  | Không làm tăng tổng E |

`*` Ngày đề xuất lập phương án, không phải xác nhận đã sửa GitHub Project. Các giờ chuyển của 1.5.2 và 1.6.2 có thể chênh tối đa 0,01 giờ khi hiển thị do chia theo E chưa làm tròn. Trong mỗi dòng, tổng phần việc sau chuyển không vượt E của gói việc.

| Thành viên | E trước | Utilization trước | E sau cân bằng | Utilization sau | Giờ điều chuyển ròng | Trạng thái sau |
|---|---:|---:|---:|---:|---:|---|
| Lê Thúy Hiền | 46,72 | 44,5% | **71,72** | **68,3%** | +25,00 | Tối ưu |
| Ngô Thị Thu Lợi | 55,89 | 57,3% | **80,89** | **83,0%** | +25,00 | Tối ưu |
| Nguyễn Thị Huyền Trang | 141,72 | 135,0% | **91,72** | **87,4%** | -50,00 | Cận biên |
| **Tổng** | **244,33** | **79,5%** | **244,33** | **79,5%** | **0,00** |  |

Sau cân bằng, không còn người quá tải. Chênh lệch lớn nhất là **19,1 điểm phần trăm** (87,4% - 68,3%), nằm trong mức khuyến nghị không quá 20 điểm. Trang vẫn ở mức Cận biên nên không giao thêm việc phát sinh; PM theo dõi hằng tuần. Dự phòng 36,65 giờ vẫn để riêng, không dùng để che phần việc chưa ước lượng.

### 4.1. Theo dõi theo giai đoạn và ngày trên Project

Phân công tải ở trên là tổng theo 10 tuần, chưa phải biểu đồ tải từng tuần. Tệp RBS có capacity theo giai đoạn; nhóm cần phân bổ E của từng Issue vào tuần thực hiện, đặc biệt với gói 1.6.1 và 1.6.2 làm xuyên suốt.

Lịch hiện có một điểm cần PM chốt: WBS Task 01 đặt 1.6.2 ở Tuần 10, trong khi bảng ánh xạ Task 02 và ghi chú RBS Task 03 mô tả 1.6.2 trải từ Tuần 2–10. Không tự chọn một mốc làm chuẩn; thống nhất lại lịch và ghi thay đổi trước khi cập nhật ngày.

Tài liệu ánh xạ Task 02 hiện ghi Start Date và Target Date của các Issue là “Cần điền”. Vì vậy chưa thể xác nhận ngày trên GitHub Project đã khớp phương án này. Sau khi PM chốt lịch ngày, cập nhật Start Date/Target Date, Estimate và Assignee (chỉ khi R thay đổi) trên từng Issue liên quan; ghi bình luận lý do, E trước/sau, người nhận phần việc và ngày cập nhật. Không coi ngày lập phương án trong tài liệu là bằng chứng đã cập nhật Project.

## 5. Skill Gap, SPOF và biện pháp

Skill Matrix tại tệp RBS cho thấy Trang là người duy nhất đạt mức yêu cầu về SQLite và Backend. Gap này tạo SPOF; hỗ trợ chéo dưới đây nhằm tăng khả năng phối hợp, không tuyên bố các thành viên đã đạt trình độ chuyên gia.

| Gap | Pair Work / biện pháp | Thời lượng dự kiến | Gói WBS liên quan |
|---|---|---:|---|
| SQLite/CSDL (SK-03) | Trang ghép riêng với Hiền và Lợi, mỗi người 1 giờ đọc schema, khóa ngoại và quy trình nạp dữ liệu | 2 giờ phiên; 4 person-hours | 1.3.3 |
| Backend/API (SK-04) | Trang ghép riêng với Hiền và Lợi, mỗi người 1,5 giờ rà endpoint, CRUD và cảnh báo; Trang review thay đổi | 3 giờ phiên; 6 person-hours | 1.4.2 |
| Dự báo/đo sai số (SK-05) | Hiền ghép với Lợi 1 giờ để kiểm chứng công thức và một lượt tính MAE/RMSE/MAPE | 1 giờ phiên; 2 person-hours | 1.5.2 |
| **Tổng đào tạo/Pair Work dự kiến** | **6 giờ phiên ghép cặp, gồm 12 person-hours; nằm trong E các gói liên quan, không cộng thêm vào tổng E** | **6 giờ phiên** |  |

Sau mỗi phiên, người học làm lại một tác vụ nhỏ và lưu bằng chứng review/ghi chú trong Issue tương ứng. Nếu cần thêm thời gian ngoài E đã ước lượng, nhóm phải cập nhật PERT và đánh giá lại Capacity trước khi nhận thêm việc.

## 6. Đánh giá tính khả thi và điều kiện cần xác minh

| Câu hỏi | Đánh giá hiện tại | Minh chứng / việc cần làm |
|---|---|---|
| Dataset có nguồn tải hợp pháp, giấy phép phù hợp không? | **Chưa đủ bằng chứng để kết luận.** RBS mô tả dữ liệu khảo sát ẩn danh và `seed_data.sql`, nhưng chưa ghi nguồn cụ thể, giấy đồng ý sử dụng hoặc giấy phép. | Lưu nguồn, điều khoản/giấy phép và cách ẩn danh; nếu không có quyền sử dụng, không dùng dữ liệu đó, chuyển sang dữ liệu tổng hợp tự tạo hoặc bộ dữ liệu có giấy phép phù hợp. |
| Số bản ghi/gán nhãn có phù hợp thời gian không? | **Chưa xác minh.** “12 tháng” và `<50 MB` chưa cho biết số dòng, số danh mục được gán nhãn hay khối lượng làm sạch. | Thống kê số dòng, mức thiếu dữ liệu, số danh mục và thời gian làm sạch trong Issue 1.3.3; so với thời lượng E của gói trước khi chốt khả thi. |
| GPU/VRAM/RAM có đủ cho thử nghiệm không? | **Có điều kiện.** SMA/WMA/EMA/hồi quy tuyến tính trên dữ liệu nhỏ không yêu cầu GPU; RBS dự kiến laptop 8–16 GB RAM. Cấu hình thật chưa được xác nhận. | Chạy thử pipeline trên dữ liệu đại diện, ghi thời gian và RAM; nếu vượt khả năng laptop thì giảm dữ liệu thử nghiệm hoặc dùng Colab/Kaggle miễn phí. |
| API/Hosting có nằm trong ngân sách không? | **Có với phương án cục bộ hiện tại.** Không dùng API trả phí; chi phí cơ sở và dự phòng theo bảng PERT là 14.841.133 VNĐ, dưới trần 15.000.000 VNĐ. Hosting trả phí chưa được dự toán vì chưa xác nhận nhu cầu triển khai công khai. | Nếu cần hosting/API trả phí, phải lấy báo giá, cập nhật dự toán và kiểm tra lại trần ngân sách trước khi dùng. |
| Hết hạn mức miễn phí có phương án thay thế sẵn sàng không? | **Có phương án thay thế cho compute; chưa có bằng chứng thay thế dataset.** Có thể chạy cục bộ bằng CPU/SQLite; không phụ thuộc GPU/API trả phí. | Xác nhận laptop chạy thử được; hoàn tất giấy phép/nguồn dataset trước khi kết luận dữ liệu khả thi. Giới hạn Colab/Kaggle thay đổi theo tài khoản và không được xem là capacity bảo đảm. |

Do nguồn/giấy phép và quy mô dữ liệu chưa có minh chứng, **tính khả thi dữ liệu còn là điều kiện chặn**; không kết luận dự án hoàn toàn khả thi cho tới khi đóng các mục xác minh trên.

## 7. Kết luận

Theo E PERT cơ sở, tổng nhu cầu là 244,33 giờ; với dự phòng 15% là 280,98 giờ, thấp hơn Capacity 307,50 giờ và baseline 300 giờ. Phương án Resource Smoothing đề xuất đưa Utilization từng người về 68,3%, 83,0% và 87,4%; không còn quá tải và chênh lệch tối đa 19,1 điểm phần trăm. Kết luận khả thi cuối cùng vẫn phụ thuộc việc xác minh nguồn/giấy phép và quy mô dataset, lịch cá nhân, cũng như cập nhật ngày trên GitHub Project.
