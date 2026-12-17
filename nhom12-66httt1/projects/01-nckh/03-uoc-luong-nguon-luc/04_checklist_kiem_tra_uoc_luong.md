# CHECKLIST KIỂM TRA ƯỚC LƯỢNG VÀ NGUỒN LỰC

**Nhóm:** `nhom12-66httt1` — **Đề tài:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên.

Đánh dấu `[x]` khi có minh chứng trong hồ sơ hoặc Git; `[ ]` là việc còn phải xác minh/hoàn tất. Checklist này đánh giá theo tình trạng tài liệu hiện có, không xem các việc dự kiến là đã thực hiện.

## Nhóm A — Phạm vi và độ bao phủ

- [x] **C01. 100% WBS Cấp 3 In-Scope và Issue tương ứng có dòng ước lượng.** Minh chứng: 19 gói WBS được ước lượng tại `02_bang_uoc_luong_pert_wbs.md`; mã Issue được đối chiếu trong `02-github-projects/02_bang_anh_xa_wbs_issues.md`.
- [x] **C02. Đủ họp, làm sạch dữ liệu, tích hợp, test, bug fixing, báo cáo và slide.** Minh chứng: Họp/rủi ro tại WBS 1.6.1; làm sạch dữ liệu tại 1.1.1/1.3.3; tích hợp tại 1.4.4; test và sửa lỗi tại 1.5.1/1.5.3; báo cáo/slide tại 1.6.2.
- [x] **C03. Không ước lượng Out-of-Scope.** Minh chứng: Phạm vi 19 gói và ghi chú loại trừ trong `02_bang_uoc_luong_pert_wbs.md`; Out-of-Scope đối chiếu với `02_tuyen_bo_pham_vi.md`.
- [x] **C04. Có đủ nhân lực và 3 nhóm nguồn lực phi nhân sự.** Minh chứng: Bốn nhóm RBS (nhân lực, hạ tầng, phần mềm/dữ liệu, ngân sách) tại `01_co_cau_va_nang_luc_nguon_luc.md`.

## Nhóm B — Phương pháp và độ tin cậy

- [x] **C05. PERT có O ≤ M ≤ P, E và sigma đúng công thức.** Minh chứng: Bảng O/M/P/E/sigma và công thức tại `02_bang_uoc_luong_pert_wbs.md`; E được tính từ giá trị chưa làm tròn.
- [x] **C06. Gói sigma lớn được cảnh báo rủi ro.** Minh chứng: Các gói có sigma ≥ 2,00 và hành động theo dõi tại mục cảnh báo của tệp PERT.
- [x] **C07. Có Basis of Estimates thực tế.** Minh chứng: Cột Basis of Estimates cho từng gói trong bảng PERT.
- [x] **C08. Focus Factor 0,70–0,80 và Contingency Reserve 10%–20%.** Minh chứng: Focus Factor 0,75, dự phòng 15%; tổng E cơ sở 244,33 giờ, dự phòng 36,65 giờ, tổng kế hoạch 280,98 giờ. Xem tệp RBS và PERT.

## Nhóm C — Capacity và tính khả thi

- [ ] **C09. Available Hours đã trừ lịch học, thi và việc cá nhân.** Minh chứng/Vị trí đối chiếu: Tệp RBS nêu giả định 8 tuần thường + 2 tuần thi và Focus Factor 0,75. Cần từng thành viên xác nhận lại lịch học/thi và giờ rảnh cá nhân trước khi chốt Capacity 105/97,5/105 giờ.
- [x] **C10. Không quá tải sau cân bằng; chênh lệch tải hợp lý.** Minh chứng: Phương án tính tại tệp `03_danh_gia_va_can_bang_nguon_luc.md`: 68,3%, 83,0%, 87,4%; không ai >100%, chênh lệch tối đa 19,1 điểm phần trăm. Việc ghi nhận trên Project vẫn cần PM xác nhận (C13).
- [x] **C11. Có Skill Matrix, Skill Gap, SPOF và biện pháp khắc phục.** Minh chứng: Skill Matrix tại tệp RBS; Pair Work dự kiến 6 giờ phiên/12 person-hours cho SK-03/SK-04/SK-05 tại tệp RBS và tệp đánh giá; Trang là SPOF SQLite/Backend, có kế hoạch review và chuyển phần việc.
- [ ] **C12. Dữ liệu, phần cứng/Cloud và ngân sách đều có phương án khả thi.** Minh chứng/Vị trí đối chiếu: Tệp đánh giá nêu phương án CPU cục bộ và ngân sách 14.841.133 VNĐ. Chưa có minh chứng nguồn/giấy phép dataset, số dòng/gán nhãn, cấu hình laptop thực tế hoặc xác nhận phương án dataset thay thế; các mục này là điều kiện cần đóng trước khi kết luận khả thi.

## Nhóm D — GitHub và Git

- [ ] **C13. Estimate và ngày trên Project khớp PERT sau cân bằng.** Minh chứng/Vị trí đối chiếu: Bảng ánh xạ Task 02 hiện ghi Start Date và Target Date là “Cần điền”; WBS Task 01 đặt 1.6.2 ở Tuần 10 nhưng Task 02/RBS Task 03 lại phân bổ Tuần 2–10. Cần PM thống nhất lịch, cập nhật/kiểm tra Estimate, Start Date, Target Date trên Project và ghi bình luận thay đổi cho các Issue nhận phần việc.
- [x] **C14. 100% thành viên tự cập nhật phần việc và có commit `[task03]`.** Minh chứng: Lịch sử Git nhánh `nhom12-66httt1` có commit `[task03]` của Lê Thúy Hiền (`3f75eed`), Nguyễn Thị Huyền Trang (`92556f4`) và Ngô Thị Thu Lợi (`ba03af7`).
- [x] **C15. Không dùng main, không sửa tệp gốc, không commit tệp rác.** Minh chứng/Vị trí đối chiếu: Nhánh hiện tại là `nhom12-66httt1`, không phải `main`; các thay đổi chỉ ở tài liệu TH3 và bảng cân bằng tải liên quan, không sửa mã nguồn hay thêm tệp rác. Trước khi push, vẫn cần kiểm tra `git status` và chỉ đưa các tệp đúng phạm vi vào commit.

## Việc cần đóng trước khi nộp

1. Xác nhận Capacity cá nhân theo lịch học/thi và việc riêng (C09).
2. Bổ sung bằng chứng nguồn/giấy phép, quy mô dataset và phương án thay thế (C12).
3. PM xác nhận phương án cân bằng; cập nhật Estimate, Start Date, Target Date và bình luận trên GitHub Issues/Project (C10/C13).
