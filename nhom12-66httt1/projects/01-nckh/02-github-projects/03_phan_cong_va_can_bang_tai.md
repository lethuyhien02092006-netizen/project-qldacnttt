# 03. Phân công, cân bằng tải và mô phỏng Issue

## 1. Phân công các tài liệu Task 02

| Tài liệu | Người phụ trách chính | Phần việc |
|---|---|---|
| `01_cau_hinh_github_project.md` | Lê Thúy Hiền (PM) | Project URL/Public/access, Milestones, Fields/Status, cấu hình Views và rà soát cuối. Ngô Thị Thu Lợi soạn Labels và mẫu Issue; Nguyễn Thị Huyền Trang kiểm tra Fields và ảnh minh chứng. |
| `02_bang_anh_xa_wbs_issues.md` | Ngô Thị Thu Lợi (BA) | Duy trì định dạng bảng và tổng hợp. Mỗi thành viên tự cập nhật dòng của các gói WBS mình là R; Hiền đối chiếu Issue link và hoàn thiện lần cuối. |
| `03_phan_cong_va_can_bang_tai.md` | Nguyễn Thị Huyền Trang (Dev/QA) | Tính tải từ Estimate, ghi nhận chênh lệch/cách hỗ trợ. Lợi bổ sung bằng chứng Issue vòng đời và đánh giá nghiệp vụ CR; Hiền duyệt hai Issue review và ghi quyết định PM cho CR. |

Mỗi thành viên phải tự cập nhật Issue/dòng ma trận thuộc phần mình phụ trách và có
ít nhất một commit `[task02]` bằng tài khoản GitHub cá nhân. Không gộp các đóng góp
của thành viên thành commit đứng tên một người.

## 2. Thống kê và đánh giá tải WBS

Số gói có R được đếm theo từng Assignee; Issue có nhiều R được tính cho mỗi người
trong cột số Issue, nhưng Estimate của Issue được chia đều giữa các R **chỉ để
ước lượng tải cá nhân**. Estimate lưu trên Project vẫn là tổng giờ của toàn Issue.

| Thành viên | Vai trò | Số Issue có R | Estimate phân bổ xấp xỉ | Quỹ giờ khả dụng Task 03 | Nhận xét sơ bộ |
|---|---|---:|---:|---:|---|
| Lê Thúy Hiền (`lethuyhien02092006-netizen`) | PM | 6 | 46.72 giờ | 105.0 giờ | Còn khả năng hỗ trợ review/tài liệu; vẫn giữ vai trò A theo RACI. |
| Ngô Thị Thu Lợi (`tluiho1`) | BA | 6 | 55.89 giờ | 97.5 giờ | Tải sơ bộ trong khả năng; phụ trách nghiệp vụ, SRS, UI/UX và UAT. |
| Nguyễn Thị Huyền Trang (`neyuhchann161-art`) | Dev/QA | 12 | 141.72 giờ | 105.0 giờ | Cao hơn quỹ giờ khoảng 36.72 giờ; cần kế hoạch hỗ trợ chéo và theo dõi rủi ro SPOF. |
| **Tổng** |  | **24 lượt R trên 19 Issue** | **244.33 giờ** | **307.5 giờ** | Tổng E cơ sở chưa làm tròn là 244,333... giờ; dự phòng 36.65 giờ không gán vào Estimate từng Issue. |

Phân bổ trên là phép chia tham khảo, không phải timesheet thực tế. Tài liệu Task 01
đã nêu PM/BA hỗ trợ kiểm thử, chuẩn hóa dữ liệu và tài liệu hóa để giảm điểm nghẽn
Dev/QA. Ghi rõ giờ hỗ trợ thực tế khi nhóm thống nhất; không đổi R/Assignee trái
RACI chỉ để làm cho biểu đồ tải cân bằng. Nếu thay đổi người R, cập nhật RACI/WBS
theo quy trình nhóm trước.

### 2.1. Kế hoạch hỗ trợ chéo để cân bằng tải cho Dev/QA

Do tổng Estimate phân bổ ban đầu của Trang là **141.72 giờ** (vượt **36.72 giờ**, tương đương **135.0%** quỹ giờ khả dụng `105.0 giờ`) và tập trung cao ở giai đoạn `1.4` (rủi ro SPOF về Python Backend & SQLite), nhóm đề xuất giữ nguyên `R/Assignee` theo RACI và chuyển một phần công việc trong E của các Issue như sau. Các giờ hỗ trợ không làm tăng tổng E; phương án cần PM xác nhận trước khi cập nhật Issue/Project.

| Mã WBS (`#Issue`) | Gói công việc | Phần việc chuyển từ Trang | Người nhận | Giờ chuyển | Còn lại của Trang (xấp xỉ) |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `1.3.3` (`#8`) | Thiết kế CSDL & dữ liệu mẫu | Pair Work schema 1 giờ với mỗi người; chuẩn hóa/làm sạch dữ liệu | Hiền 1.00; Lợi 5.00 | 6.00 | 8.33 giờ |
| `1.4.2` (`#10`) | Backend API Thu/Chi & cảnh báo | Pair Work 1,5 giờ với mỗi người về endpoint/CRUD/cảnh báo | Hiền 3.00; Lợi 3.00 | 6.00 | 12.67 giờ |
| `1.4.4` (`#12`) | Giao diện Web & biểu đồ | HTML/CSS, UX và bố cục biểu đồ | Lợi 5.00 | 5.00 | 7.17 giờ |
| `1.5.1` (`#13`) | Kiểm thử chức năng & cảnh báo | Kịch bản test nghiệp vụ và kiểm thử thủ công | Lợi 6.00 | 6.00 | 4.33 giờ |
| `1.5.2` (`#14`) | Đánh giá MAE, RMSE, MAPE | Phân tích kết quả; 1 giờ Pair Work kiểm chứng công thức với Lợi | Hiền 6.17; Lợi 1.00 | 7.17 | 0.00 giờ |
| `1.5.3` (`#15`) | Thử nghiệm người dùng mẫu (UAT) | Điều phối sinh viên dùng thử, tổng hợp phản hồi | Lợi 3.00 | 3.00 | 3.17 giờ |
| `1.6.1` (`#16`) | Quản lý rủi ro, họp nhóm & EVM | Chủ trì họp, biên bản, tổng hợp rủi ro/EVM | Hiền 13.00 | 13.00 | 2.33 giờ |
| `1.6.2` (`#17`) | Biên soạn báo cáo NCKH | Biên tập báo cáo/slide; Trang giữ nội dung kỹ thuật | Hiền 1.83; Lợi 2.00 | 3.83 | 3.06 giờ |

**Tổng hợp tải sau cân bằng (dự kiến):**
- **Lê Thúy Hiền (PM):** `46.72 + 25.00 = 71.72 giờ` / `105.0 giờ` (**68.3%**).
- **Ngô Thị Thu Lợi (BA):** `55.89 + 25.00 = 80.89 giờ` / `97.5 giờ` (**83.0%**).
- **Nguyễn Thị Huyền Trang (Dev/QA):** `141.72 - 50.00 = 91.72 giờ` / `105.0 giờ` (**87.4%**).
- **Kiểm tra tổng:** `71.72 + 80.89 + 91.72 = 244.33 giờ`; chênh lệch Utilization tối đa là **19,1 điểm phần trăm**.

## 3. Báo cáo mô phỏng vòng đời tối thiểu hai Issue

Nhóm thực hiện đối chiếu vòng đời trên hai Issue thực tế trong GitHub Project: **#2** (`WBS 1.1.2`, đã hoàn tất và đóng) và **#16** (`WBS 1.6.1`, do Dev/QA thực hiện cập nhật rủi ro SPOF và chuyển `In Review`):

| Issue | Người R | Nhận việc/In Progress | Commit `Refs #id` (SHA/link) | Review/Checklist | Trạng thái cuối |
|---|---|---|---|---|---|
| [#2 — Xây dựng Tổng quan, Mục tiêu SMART & Project Charter](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/2) | Hiền (`lethuyhien02092006-netizen`) | Đã giao Assignee & xử lý trên Project | [`6652831`](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/commit/6652831d75ad0f77804f4e53f61c66cf35cb25e4) (`Refs #2`) | Đã tick `4/4` Acceptance Criteria (xem `images/issue_review_sample.png`) | `Done` (`Closed as completed`) |
| [#16 — Quản lý rủi ro, Họp nhóm & Báo cáo tiến độ EVM](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/16) | Trang (`neyuhchann161-art`) | [Bình luận nhận việc](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/16#issuecomment-7736024949) & chuyển `In Progress` | [`b18a68f`](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/commit/b18a68f) (`Refs #16`) | [Báo cáo In Review](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/16#issuecomment-7736221115) — `3/3` Acceptance Criteria (đã cập nhật `R09` vào `risk_register.md`, commit `Refs #16`, chuyển `In Review`) | `In Review` |

## 4. Change Request [CR-01]

- **Tiêu đề dự kiến:** `[CR-01] Tích hợp đồng bộ giao dịch từ ngân hàng`
- **Nguồn phát sinh/mô tả:** Đề xuất phát sinh yêu cầu đồng bộ giao dịch từ ngân hàng.
- **Tác động:** Thêm tích hợp API và yêu cầu bảo mật; có thể làm tăng phạm vi,
  thời lượng phát triển/kiểm thử và nhu cầu nhân lực.
- **Phương án đề xuất:** Từ chối trong giai đoạn hiện tại, giữ nội dung làm hướng
  phát triển tương lai. Hạng mục Open Banking đã được nêu là Out-of-Scope trong
  Tuyên bố phạm vi.
- **Quyết định PM:** `[CHỜ NHÓM/PM XÁC NHẬN TRƯỚC KHI ĐĂNG]`
- **Issue link và kết quả đóng:** `[CẦN ĐIỀN SAU KHI TẠO ISSUE VÀ XỬ LÝ THẬT]`

Nếu PM phê duyệt phương án từ chối, tạo Issue với nhãn `type:change-request` và
`out-of-scope`, ghi quyết định/lý do trong bình luận rồi chọn **Close as not
planned**. Task 01 đã có các mục lịch sử mang mã CR-01/CR-02; khi tạo Issue Task
02, ghi rõ đây là CR mô phỏng của Task 02, không sửa lịch sử cũ.