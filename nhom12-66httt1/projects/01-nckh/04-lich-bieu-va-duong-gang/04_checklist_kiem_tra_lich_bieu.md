# CHECKLIST KIỂM TRA LỊCH BIỂU VÀ ĐƯỜNG GĂNG CPM

**Nhóm:** `nhom12-66httt1`

**Đề tài:** Xây dựng ứng dụng quản lý chi tiêu và cảnh báo vượt ngân sách cho sinh viên,
đồng thời đánh giá các phương pháp dự báo SMA, WMA, EMA và Linear Regression.

Checklist đánh giá việc lập lịch, xác định phụ thuộc, tính CPM và mức độ sẵn sàng
trình bày/nộp tài liệu. Đánh dấu `[x]` khi nội dung đã có minh chứng trong hồ sơ;
`[ ]` là nội dung còn cần nhóm xác nhận hoặc cập nhật thực tế.

## Nhóm A — Danh sách công việc

- [x] **C01. Có danh sách đầy đủ công việc WBS.**
  Minh chứng: 19 gói công việc từ `1.1.1` đến `1.6.3` trong WBS cấp 3.

- [x] **C02. Mỗi công việc có tên và mã WBS thống nhất.**
  Minh chứng: Mã và tên công việc đồng bộ trong `01_quan_he_phu_thuoc_va_thoi_luong.md`
  và `02_mang_cong_viec_va_duong_gang_cpm.md`.

- [x] **C03. Mỗi công việc có thời lượng dự kiến.**
  Minh chứng: Bảng thời lượng tuần và bảng CPM tại tệp `01` và `02`.

- [x] **C04. Thời lượng lịch được phân biệt với giờ công PERT.**
  Minh chứng: Tệp PERT ước lượng tổng 244,33 giờ công; Task 04 quy đổi sang tuần
  để lập lịch dự án.

## Nhóm B — Quan hệ phụ thuộc

- [x] **C05. Có xác định công việc tiền nhiệm.**
  Minh chứng: Cột `Predecessors` trong bảng Task 04.

- [x] **C06. Quan hệ Finish-to-Start được áp dụng thống nhất.**
  Minh chứng: Hầu hết 19 gói công việc sử dụng quan hệ FS.

- [x] **C07. Quan hệ SS/FF của công việc giám sát được ghi rõ.**
  Minh chứng: `1.6.1` bắt đầu sau `1.1.3` theo quan hệ SS và kết thúc cùng mốc
  nghiệm thu theo FF.

- [x] **C08. Không có vòng phụ thuộc làm sơ đồ không thể tính.**
  Minh chứng: Mạng công việc có điểm bắt đầu duy nhất và đi về các mốc kết thúc.

- [x] **C09. Công việc có thể thực hiện song song được thể hiện.**
  Minh chứng: Backend và module dự báo được triển khai song song sau CSDL và
  dữ liệu thực nghiệm; giao diện phát triển song song với một phần giai đoạn 1.4.

## Nhóm C — Mạng công việc

- [x] **C10. Có sơ đồ mạng công việc.**
  Minh chứng: Mermaid flowchart tại `02_mang_cong_viec_va_duong_gang_cpm.md`.

- [x] **C11. Sơ đồ thể hiện đủ điểm bắt đầu, công việc, và điểm kết thúc.**
  Minh chứng: Mạng bắt đầu tại `Start`, đi qua các gói WBS và kết thúc tại `Finish`.

- [x] **C12. Các nhánh chính có thể truy xuất theo mã WBS.**
  Minh chứng: Nhánh Backend và nhánh module dự báo đều được liệt kê theo mã WBS.

- [x] **C13. Công việc giám sát xuyên suốt không bị nhầm thành công việc FS bình thường.**
  Minh chứng: `1.6.1` được ghi riêng dưới quan hệ SS/FF.

## Nhóm D — Tính CPM

- [x] **C14. Có tính tiến để xác định ES và EF.**
  Minh chứng: Bảng CPM có ES/EF cho 19 gói công việc.

- [x] **C15. Có tính lùi để xác định LS và LF.**
  Minh chứng: Bảng CPM có LS/LF cho 19 gói công việc.

- [x] **C16. Độ dự trữ được tính bằng LS - ES.**
  Minh chứng: Bảng CPM ghi rõ Float cho từng công việc.

- [x] **C17. Công việc găng được xác định bằng Float = 0.**
  Minh chứng: Các công việc găng được đánh dấu trong bảng và sơ đồ.

- [x] **C18. Đường găng có tính tổng thời lượng không thấp hơn dự án.**
  Minh chứng: Hai nhánh găng chính đều dài 12 tuần.

## Nhóm E — Kết quả và phân tích

- [x] **C19. Có ít nhất hai chuỗi găng.**
  Minh chứng: Nhánh Backend đi qua `1.4.2` và nhánh dự báo đi qua `1.4.3`.

- [x] **C20. Có phân biệt công việc găng và công việc có dự trữ.**
  Minh chứng: Bảng tính CPM phân biệt Float = 0, Float = 1 và Float = 8.

- [x] **C21. Ý nghĩa đường găng đối với tiến độ được giải thích.**
  Minh chứng: Phần ý nghĩa nêu ưu tiên giám sát, phân bổ nguồn lực và tác động trễ tiến độ.

- [x] **C22. Rủi ro công việc găng được ghi nhận.**
  Minh chứng: `1.4.3` và `1.5.2` được nêu là công việc găng có độ bất định cao.

## Nhóm F — Lịch biểu và kiểm soát thay đổi

- [x] **C23. Có lịch tóm tắt theo tuần.**
  Minh chứng: Bảng tuần 1–12 trong `01_quan_he_phu_thuoc_va_thoi_luong.md`.

- [x] **C24. Có biểu đồ Gantt tóm tắt.**
  Minh chứng: Mermaid Gantt 12 tuần trong tài liệu Task 04.

- [ ] **C25. Baseline 12 tuần đã được PM xác nhận trên GitHub Project.**
  Minh chứng/Vị trí cần cập nhật: PM cần thống nhất ngày bắt đầu/kết thúc, Target Date
  và các milestone trên Project. Nếu giữ mục tiêu 10 tuần, phải có phương án rút ngắn
  CPM được phê duyệt.

- [ ] **C26. Thời lượng và predecessor trên Issue đã được đồng bộ.**
  Minh chứng/Vị trí cần cập nhật: Kiểm tra Estimate, Start Date, Target Date và
  quan hệ phụ thuộc trong GitHub Project/Issue.

- [x] **C27. Quy trình cập nhật quan hệ và lịch đã được quy định.**
  Minh chứng: Bước đánh giá tác động, Change Request, cập nhật tài liệu và phê duyệt
  PM trong `01_quan_he_phu_thuoc_va_thoi_luong.md`.

## Nhóm G — Hồ sơ nộp và minh chứng

- [x] **G01. Tài liệu Task 04 nằm đúng thư mục.**
  Đường dẫn: `projects/01-nckh/04-lich-bieu-va-duong-gang/`.

- [x] **G02. Cả ba nội dung bắt buộc đã có minh chứng.**
  - Danh sách công việc và quan hệ phụ thuộc: tệp `01`.
  - Mạng công việc và đường găng: tệp `02`.
  - Lịch Gantt và phân tích tổng hợp: Gantt tại tệp `01`; tệp `03` vẫn cần hoàn thiện
    nội dung chuyên biệt.

- [ ] **G03. Tệp `03_bieu_do_gantt_va_toi_uu_tien_do.md` đã có nội dung.**
  Tệp hiện tại vẫn trống; nhóm cần hoàn thiện theo Gantt 12 tuần và phương án
  tối ưu tiến độ trước khi nộp.

- [ ] **G04. Kết quả sau tính CPM đã được đối chiếu trên GitHub.**
  Cần kiểm tra Issue #10, #11, #13, #14, #15, #17 và #18 thuộc các nhánh găng,
  đồng thời cập nhật trạng thái/mốc ngày trên Project.

- [ ] **G05. Mọi thành viên đã commit tài liệu Task 04 bằng tài khoản riêng.**
  Mỗi thành viên cần commit phần trách nhiệm với tiền tố `[task04]`.

- [ ] **G06. Không commit tệp rác, tệp tạm hoặc dữ liệu ngoài phạm vi.**
  Trước nộp, chạy `git status --short`, kiểm tra diff và chỉ giữ các tệp tài liệu
  thuộc Task 04.

## Việc cần hoàn thành trước khi nộp

1. PM chốt baseline 12 tuần hoặc phương án rút ngắn 10 tuần có thể đạt được.
2. Đồng bộ thời lượng, Start Date, Target Date và predecessor trên GitHub Project.
3. Hoàn thiện tệp `03_bieu_do_gantt_va_toi_uu_tien_do.md`.
4. Kiểm tra lại Issue của các công việc găng và cập nhật trạng thái thực tế.
5. Mỗi thành viên commit tài liệu bằng tài khoản GitHub cá nhân với tiền tố `[task04]`.
6. Chạy `git diff --check` và xem lại Mermaid trước khi nộp.