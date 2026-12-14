# 02. Bảng ánh xạ WBS – GitHub Issues

## Ghi chú kiểm tra

- Đã đối chiếu kho Fork: có đủ 19 Issue WBS, gồm 14 Issue đang mở và 5 Issue
  đang đóng.
- Số Issue và Assignee bên dưới là dữ liệu đọc từ kho tại ngày 14/12/2026.
- Tên Issue hiện trên GitHub đang có dạng `[1.x.y] ...`; cần sửa trực tiếp
  từng tiêu đề thành `[WBS-1.x.y] ...` theo yêu cầu bài.
- `Open/Closed` là trạng thái Issue trên GitHub. Project Status được đối chiếu
  từ ảnh Board/Table hiện có: Done 5, In progress 3, In Review 0, Todo 11.
  Các trạng thái từng Issue cần xác nhận lại nếu Project đã thay đổi sau ảnh.
- Start Date, Target Date, due date và phụ thuộc chưa được điền vì hồ sơ hiện
  có mốc tuần nhưng chưa có lịch ngày và bảng predecessor đã được nhóm duyệt.

## Ma trận 19 gói WBS cấp 3

| Mã WBS | Tên gói công việc | Issue | Milestone | Người R (GitHub username) | Estimate (giờ) | Tuần kế hoạch | Start Date | Target Date | Depends on | Issue state / Project Status |
|---|---|---|---|---|---:|---|---|---|---|---|
| 1.1.1 | Khảo sát nhu cầu chi tiêu sinh viên | [#1](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/1) | 1.1 | `tluiho1` | 8.33 | Tuần 1 | Cần điền | Cần điền | Cần PM xác nhận | Closed / Done |
| 1.1.2 | Xây dựng Tổng quan, Mục tiêu SMART & Project Charter | [#2](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/2) | 1.1 | `lethuyhien02092006-netizen` | 8.00 | Tuần 1 | Cần điền | Cần điền | Cần PM xác nhận | Closed / Done |
| 1.1.3 | Xác định Tuyên bố phạm vi dự án (In/Out-of-Scope) | [#3](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/3) | 1.1 | `tluiho1` | 8.33 | Tuần 2 | Cần điền | Cần điền | Cần PM xác nhận | Closed / Done |
| 1.2.1 | Xây dựng cây WBS 3 cấp & Từ điển WBS | [#19](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/19) | 1.2 | `lethuyhien02092006-netizen` | 8.00 | Tuần 3 | Cần điền | Cần điền | Cần PM xác nhận | Closed / Done |
| 1.2.2 | Lập lịch biểu Gantt & Xác định đường găng | [#4](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/4) | 1.2 | `lethuyhien02092006-netizen` | 8.33 | Tuần 3 | Cần điền | Cần điền | Cần PM xác nhận | Open / In Progress |
| 1.2.3 | Lập ma trận RACI, Kiểm soát phạm vi & Dự toán chi phí | [#5](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/5) | 1.2 | `neyuhchann161-art` | 8.00 | Tuần 3 | Cần điền | Cần điền | Cần PM xác nhận | Closed / Done |
| 1.3.1 | Đặc tả yêu cầu nghiệp vụ và chức năng (SRS) | [#6](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/6) | 1.3 | `tluiho1` | 14.00 | Tuần 4 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.3.2 | Thiết kế kiến trúc 3 tầng & REST API | [#7](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/7) | 1.3 | `neyuhchann161-art` | 12.00 | Tuần 5 | Cần điền | Cần điền | Cần PM xác nhận | Open / In Progress |
| 1.3.3 | Thiết kế CSDL SQLite & Bộ dữ liệu mẫu 12 tháng | [#8](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/8) | 1.3 | `neyuhchann161-art` | 14.33 | Tuần 5 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.4.1 | Khởi tạo Database SQLite & Nạp dữ liệu thực nghiệm | [#9](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/9) | 1.4 | `neyuhchann161-art` | 8.00 | Tuần 6 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.4.2 | Phát triển Backend API Thu/Chi & Cảnh báo ngân sách | [#10](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/10) | 1.4 | `neyuhchann161-art` | 18.67 | Tuần 6–7 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.4.3 | Cài đặt Module Dự báo (SMA, WMA, EMA, LR) & Bộ tính sai số | [#11](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/11) | 1.4 | `neyuhchann161-art` | 22.67 | Tuần 7–8 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.4.4 | Xây dựng Giao diện Web & Biểu đồ trực quan | [#12](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/12) | 1.4 | `tluiho1`, `neyuhchann161-art` | 24.33 | Tuần 7–8 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.5.1 | Kiểm thử chức năng CRUD & Ngưỡng cảnh báo 80% / 100% | [#13](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/13) | 1.5 | `neyuhchann161-art` | 10.33 | Tuần 9 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.5.2 | Thực nghiệm đánh giá MAE, RMSE, MAPE của 4 mô hình | [#14](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/14) | 1.5 | `lethuyhien02092006-netizen`, `neyuhchann161-art` | 14.33 | Tuần 9 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.5.3 | Thử nghiệm người dùng mẫu (UAT) & Khắc phục lỗi | [#15](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/15) | 1.5 | `tluiho1`, `neyuhchann161-art` | 12.33 | Tuần 9 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.6.1 | Quản lý rủi ro, Họp nhóm & Báo cáo tiến độ EVM | [#16](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/16) | 1.6 | `neyuhchann161-art` | 15.33 | Tuần 2–10 | Cần điền | Cần điền | Công việc xuyên suốt | Open / In Progress |
| 1.6.2 | Biên soạn Báo cáo tổng kết đề tài NCKH | [#17](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/17) | 1.6 | `lethuyhien02092006-netizen`, `tluiho1`, `neyuhchann161-art` | 20.67 | Tuần 2–10 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |
| 1.6.3 | Đóng gói kho GitHub & Nghiệm thu sản phẩm | [#18](https://github.com/lethuyhien02092006-netizen/project-qldacnttt/issues/18) | 1.6 | `lethuyhien02092006-netizen` | 8.33 | Tuần 10 | Cần điền | Cần điền | Cần PM xác nhận | Open / Todo |

## Phụ thuộc đề xuất để PM đối chiếu với kế hoạch nhóm

Các quan hệ sau là đề xuất theo trình tự kỹ thuật, chưa được xác nhận là predecessor
chính thức. Chỉ đưa vào Issue sau khi PM và nhóm đối chiếu kế hoạch tiến độ:

- `#3` phụ thuộc khảo sát `#1`; `#19` phụ thuộc phạm vi `#3`.
- `#4` và `#5` phụ thuộc WBS `#19`.
- `#6` cần đầu vào khảo sát/phạm vi (`#1`, `#3`); `#7` và `#8` phụ thuộc đặc tả `#6`.
- `#9` phụ thuộc thiết kế CSDL `#8`; `#10` phụ thuộc kiến trúc `#7` và DB `#9`.
- `#11` phụ thuộc thiết kế dữ liệu `#8` và DB `#9`; `#12` phụ thuộc đặc tả/kiến trúc (`#6`, `#7`).
- `#13` phụ thuộc DB/backend (`#9`, `#10`); `#14` phụ thuộc module dự báo `#11`.
- `#15` phụ thuộc giao diện và kiểm thử chức năng (`#12`, `#13`).
- `#17` cần kết quả đánh giá/UAT (`#14`, `#15`); `#18` cần hồ sơ bàn giao `#17`.