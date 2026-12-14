# 01. Cấu hình GitHub Project

## 1. Thông tin kho và Project

- **Kho Fork:** https://github.com/lethuyhien02092006-netizen/project-qldacnttt
- **Tab Issues:** https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues
- **Tên Project quan sát trên ảnh:** `QLDACNTT-Nhom12-66HTTT1`
- **GitHub Project:** `[CẦN ĐIỀN URL PROJECT THỰC TẾ]`
- **Visibility:** Ảnh Project có biểu tượng quả địa cầu; vẫn cần thử mở URL ở cửa sổ ẩn danh để xác nhận Public.
- **Liên kết với kho Fork:** `[CẦN XÁC NHẬN TRONG PROJECT SETTINGS]`
- **Quyền truy cập:** `[CẦN XÁC NHẬN 100% THÀNH VIÊN CÓ QUYỀN WRITE]`
- **Nhánh nhóm:** `nhom12-66httt1`

GitHub có 19 Issue WBS trong kho. Danh sách số Issue và Assignee được ghi ở
`02_bang_anh_xa_wbs_issues.md`. Cần sửa tiêu đề hiện tại từ dạng `[1.1.1] ...`
sang đúng mẫu `[WBS-1.1.1] ...` trực tiếp trên từng Issue.

## 2. Milestones

Mỗi giai đoạn WBS cấp 2 là một Milestone. Ngày due date phải lấy từ lịch nhóm
đã thống nhất; hồ sơ hiện có mốc tuần nhưng chưa có ngày lịch để điền chính xác.

| WBS | Tên Milestone | Due date |
|---|---|---|
| 1.1 | Khởi tạo & Xác định phạm vi | `[CẦN ĐIỀN THEO LỊCH NHÓM]` |
| 1.2 | Lập kế hoạch quản lý dự án | `[CẦN ĐIỀN THEO LỊCH NHÓM]` |
| 1.3 | Phân tích & Thiết kế hệ thống | `[CẦN ĐIỀN THEO LỊCH NHÓM]` |
| 1.4 | Phát triển sản phẩm & Thuật toán | `[CẦN ĐIỀN THEO LỊCH NHÓM]` |
| 1.5 | Kiểm thử & Đánh giá độ chính xác dự báo | `[CẦN ĐIỀN THEO LỊCH NHÓM]` |
| 1.6 | Giám sát, Tài liệu & Bàn giao NCKH | `[CẦN ĐIỀN THEO LỊCH NHÓM]` |

## 3. Labels

Các nhãn đã thấy đang được dùng trên Issues: `type:docs`, `type:research`,
`type:design`, `type:dev`, `type:test`. Cần vào **Issues → Labels** để xác
nhận đủ bộ nhãn yêu cầu; danh sách chưa thấy gắn trên các Issue hiện tại được
đánh dấu là cần kiểm tra, không kết luận là đã tạo.

| Nhóm | Nhãn cần có |
|---|---|
| Loại công việc | `type:research`, `type:docs`, `type:design`, `type:dev`, `type:test`, `type:change-request` |
| Ưu tiên | `priority:high`, `priority:medium`, `priority:low` |
| Kiểm soát | `blocked`, `out-of-scope` |

Ảnh hiện tại cho thấy ba View đã có: Board, Roadmap và Table. Board có các cột
Todo, In progress, In Review và Done; tổng số hiển thị là Todo 11, In progress
3, In Review 0, Done 5. Table đang nhìn thấy Title, Assignees, Status và Start
Date; cần kiểm tra thêm các cột đang ngoài vùng cuộn ngang.

## 4. Custom Fields và Status

Vào Project **Settings → Fields** để xác nhận/tạo các trường sau. Trạng thái
cấu hình trực tiếp trên Project chưa được xác minh trong tài liệu này.

| Trường | Kiểu / lựa chọn yêu cầu |
|---|---|
| Status | Todo, In Progress, In Review, Done |
| Estimate | Number, đơn vị giờ; dùng E PERT trong bảng ánh xạ |
| Priority | Single select: High, Medium, Low |
| Start Date | Date |
| Target Date | Date |
| Phase | Single select theo sáu giai đoạn WBS; có thể nhóm View theo Phase hoặc Milestone |

## 5. Mẫu mô tả Issue

Áp dụng thống nhất cho từng gói WBS cấp 3:

```markdown
## Mã WBS
1.x.y

## Mô tả công việc
Mô tả công việc theo WBS và Từ điển WBS.

## Sản phẩm đầu ra (Deliverable)
Nêu tệp, chức năng hoặc kết quả cụ thể cần bàn giao.

## Phụ thuộc
Depends on #<issue-id>
<!-- Xóa dòng Depends on nếu không có phụ thuộc đã được nhóm xác nhận. -->

## Tiêu chí nghiệm thu
- [ ] Tiêu chí nghiệm thu thứ nhất, có thể kiểm tra được.
- [ ] Tiêu chí nghiệm thu thứ hai, có thể kiểm tra được.
```

Người R cập nhật Issue thuộc gói mình phụ trách. Với gói có nhiều R, các R
phối hợp và cùng được gán Assignee. Trưởng nhóm giữ vai trò A kiểm tra tiêu
chí nghiệm thu và phê duyệt.

## 6. Views và ảnh minh chứng

Kiểm tra cấu hình trực tiếp trên Project trước khi xác nhận ảnh đã đáp ứng yêu cầu.

### Table View

![Table View](./images/table_view.png)

### Board View

![Board View](./images/board_view.png)

### Roadmap View

![Roadmap View](./images/roadmap_view.png)

### Issue đã review hoặc CR-01

![Issue review sample](./images/issue_review_sample.png)

**Ảnh hiện tại chưa đạt làm minh chứng review:** ảnh chụp Issue `#18` đang ở
Todo, phần mô tả chỉ có một câu, không thấy checklist nghiệm thu hoặc bình luận
review. Ảnh còn hiển thị “No one” trong Assignees, trong khi danh sách Issues
đọc được cho thấy Issue `#18` đang gán Hiền. Hãy kiểm tra lại Issue và thay ảnh
này bằng ảnh của Issue đã review thật hoặc CR-01 đã xử lý.

Mỗi ảnh nộp phải là ảnh chụp thật, đọc được nội dung và dưới 2 MB. Các tệp ảnh
hiện đã có nội dung và nhỏ hơn 2 MB; vẫn cần xác nhận nội dung đúng trước khi nộp.