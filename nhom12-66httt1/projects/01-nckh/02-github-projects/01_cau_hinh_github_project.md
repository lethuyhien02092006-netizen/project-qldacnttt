# 01. Cấu hình GitHub Project

## 1. Thông tin kho và Project

- **Kho Fork:** https://github.com/lethuyhien02092006-netizen/project-qldacnttt
- **Tab Issues:** https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues
- **Tên Project quan sát trên ảnh:** `QLDACNTT-Nhom12-66HTTT1`
- **GitHub Project:** https://github.com/users/lethuyhien02092006-netizen/projects/4
- **Visibility:** đã public
- **Liên kết với kho Fork:** đã liên kết đúng kho fork
- **Quyền truy cập:** 100% thành viên có quyền write
- **Nhánh nhóm:** `nhom12-66httt1`

GitHub có 19 Issue WBS trong kho. Danh sách số Issue và Assignee được ghi ở
`02_bang_anh_xa_wbs_issues.md`. 

## 2. Milestones

Mỗi giai đoạn WBS cấp 2 là một Milestone. Lịch 10 tuần được quy đổi theo ngày
bắt đầu Tuần 1 là **02/11/2026** (thứ Hai), phù hợp với ngày Start Date đang
hiển thị cho Issue đầu tiên trong ảnh GitHub Project. Mỗi tuần tính từ thứ Hai
đến Chủ nhật; due date của milestone là ngày Chủ nhật cuối cùng của tuần cuối
của giai đoạn. Đây là ngày quy đổi từ kế hoạch tuần trong Task 01, không phải
ngày due date đã xác minh trên cài đặt Milestone GitHub.

| WBS | Tên Milestone | Due date |
|---|---|---|
| 1.1 | Khởi tạo & Xác định phạm vi | 2026-11-15 (Tuần 2) |
| 1.2 | Lập kế hoạch quản lý dự án | 2026-11-22 (Tuần 3) |
| 1.3 | Phân tích & Thiết kế hệ thống | 2026-12-06 (Tuần 5) |
| 1.4 | Phát triển sản phẩm & Thuật toán | 2026-12-27 (Tuần 8) |
| 1.5 | Kiểm thử & Đánh giá độ chính xác dự báo | 2027-01-03 (Tuần 9) |
| 1.6 | Giám sát, Tài liệu & Bàn giao NCKH | 2027-01-10 (Tuần 10) |

## 3. Labels

Các nhãn đã thấy đang được dùng trên Issues: `type:docs`, `type:research`,
`type:design`, `type:dev`, `type:test`. 

| Nhóm | Nhãn cần có |
|---|---|
| Loại công việc | `type:research`, `type:docs`, `type:design`, `type:dev`, `type:test`, `type:change-request` |
| Ưu tiên | `priority:high`, `priority:medium`, `priority:low` |
| Kiểm soát | `blocked`, `out-of-scope` |

Ảnh hiện tại cho thấy ba View đã có: Board, Roadmap và Table. Board có các cột
Todo, In progress, In Review và Done; tổng số hiển thị là Todo 14, In progress
3, In Review 0, Done 3. Table đang nhìn thấy Title, Assignees, Status và Start
Date; cần kiểm tra thêm các cột đang ngoài vùng cuộn ngang.

## 4. Custom Fields và Status

| Trường | Kiểu / lựa chọn yêu cầu |
|---|---|
| Status | Todo, In Progress, In Review, Done |
| Estimate | Number, đơn vị giờ; dùng E PERT trong bảng ánh xạ |
| Priority | Single select: High, Medium, Low |
| Start Date | Date |
| Target Date | Date |
| Milestone | Single select theo sáu giai đoạn WBS|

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

### Table View

![Table View](./images/table_view.png)

### Board View

![Board View](./images/board_view.png)

### Roadmap View

![Roadmap View](./images/roadmap_view.png)

### Issue đã review

![Issue review sample](./images/issue_review_sample.png)
