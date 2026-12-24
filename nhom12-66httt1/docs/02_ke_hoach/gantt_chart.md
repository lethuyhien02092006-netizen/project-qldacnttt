# Biểu Đồ Gantt & Kế Hoạch Tiến Độ Dự Án (10 Tuần)

## 1. Biểu Đồ Gantt Tổng Quan (Mermaid)

```mermaid
gantt
    title Lịch Trình Thực Hiện Dự Án Nhóm 12 - 66HTTT1 (10 Tuần)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section 1. Khởi tạo & Phạm vi
    1.1.1 Khảo sát nhu cầu sinh viên       :done, t1, 2026-11-02, 7d
    1.1.2 Lập Project Charter              :done, t2, 2026-11-02, 7d
    1.1.3 Tuyên bố phạm vi Scope           :done, t3, 2026-11-09, 7d
    Milestone 1.1 Hoàn thành phạm vi        :milestone, m11, 2026-11-15, 0d

    section 2. Lập kế hoạch
    1.2.1 Xây dựng WBS                     :done, t4, 2026-11-16, 7d
    1.2.2 Lập biểu đồ Gantt                :active, t5, 2026-11-16, 7d
    1.2.3 Kế hoạch chi phí & RACI          :done, t6, 2026-11-16, 7d
    Milestone 1.2 Hoàn thành kế hoạch       :milestone, m12, 2026-11-22, 0d

    section 3. Phân tích & Thiết kế
    1.3.1 Đặc tả yêu cầu SRS               :active, t7, 2026-11-23, 7d
    1.3.2 Thiết kế kiến trúc & API         :t8, 2026-11-30, 7d
    1.3.3 Thiết kế CSDL & Dữ liệu mẫu      :t9, 2026-11-30, 7d
    Milestone 1.3 Hoàn thành thiết kế       :milestone, m13, 2026-12-06, 0d

    section 4. Phát triển & Thuật toán
    1.4.1 Xây dựng Database SQLite         :t10, 2026-12-07, 7d
    1.4.2 Backend API Thu/Chi & Cảnh báo   :crit, t11, 2026-12-07, 14d
    1.4.3 Module Dự báo (SMA/WMA/EMA/LR)   :t12, 2026-12-14, 14d
    1.4.4 Giao diện Web Frontend           :crit, t13, 2026-12-14, 14d
    Milestone 1.4 Hoàn thành phát triển     :milestone, m14, 2026-12-27, 0d

    section 5. Kiểm thử & Đánh giá
    1.5.1 Kiểm thử chức năng & Cảnh báo    :crit, t14, 2026-12-28, 7d
    1.5.2 Đánh giá MAE, RMSE, MAPE         :t15, 2026-12-28, 7d
    1.5.3 UAT & Sửa lỗi                    :crit, t16, 2026-12-28, 7d
    Milestone 1.5 Hoàn thành đánh giá       :milestone, m15, 2027-01-03, 0d

    section 6. Giám sát & Bàn giao
    1.6.1 Sổ rủi ro & Báo cáo tiến độ      :active, t17, 2026-11-09, 63d
    1.6.2 Viết Báo cáo tổng kết PDF        :crit, t18, 2027-01-04, 7d
    1.6.3 Đóng gói GitHub & Nghiệm thu     :crit, t19, 2027-01-04, 7d
    Milestone 1.6 Bàn giao dự án            :milestone, m16, 2027-01-10, 0d
```

---

## 2. Bảng Tiến Độ Chi Tiết Và Đường Găng (Critical Path)

| Mã WBS | Công việc | Tuần bắt đầu | Tuần kết thúc | Phụ thuộc (Predecessors) | Đường găng? |
| :-: | :--- | :---: | :---: | :--- | :---: |
| 1.1.1 | Khảo sát nhu cầu sinh viên | T1 | T1 | - | Có |
| 1.1.2 | Lập Project Charter | T1 | T1 | - | Không |
| 1.1.3 | Xác định Scope Statement | T2 | T2 | 1.1.1, 1.1.2 | Có |
| 1.2.1 | Xây dựng WBS | T3 | T3 | 1.1.3 | Có |
| 1.2.2 | Lập lịch biểu Gantt | T3 | T3 | 1.2.1 | Có |
| 1.2.3 | Kế hoạch chi phí & nhân lực | T3 | T3 | 1.2.1 | Không |
| 1.3.1 | Đặc tả yêu cầu (SRS) | T4 | T4 | 1.1.3, 1.2.1 | Có |
| 1.3.2 | Thiết kế kiến trúc & API | T5 | T5 | 1.3.1 | Có |
| 1.3.3 | Thiết kế CSDL & dữ liệu mẫu | T5 | T5 | 1.3.1 | Không |
| 1.4.1 | Xây dựng Database SQLite | T6 | T6 | 1.3.3 | Không |
| 1.4.2 | Backend API Thu/Chi & Cảnh báo | T6 | T7 | 1.3.2, 1.4.1 | Có |
| 1.4.3 | Module Dự báo (SMA, WMA, EMA, LR) | T7 | T8 | 1.4.1 | Không |
| 1.4.4 | Giao diện Web Frontend | T7 | T8 | 1.4.2 | Có |
| 1.5.1 | Kiểm thử chức năng & Cảnh báo | T9 | T9 | 1.4.2, 1.4.4 | Có |
| 1.5.2 | Đánh giá độ chính xác dự báo | T9 | T9 | 1.4.3 | Không |
| 1.5.3 | Thử nghiệm UAT & sửa lỗi | T9 | T9 | 1.5.1, 1.5.2 | Có |
| 1.6.1 | Giám sát rủi ro & báo cáo tiến độ | T2 | T10 | 1.1.3 | Không |
| 1.6.2 | Viết Báo cáo tổng kết PDF | T10 | T10 | 1.5.3 | Có |
| 1.6.3 | Đóng gói GitHub & nghiệm thu | T10 | T10 | 1.6.2 | Có |

> **Phân tích Đường găng (Critical Path):**  
> Chuỗi công việc găng gồm: `1.1.1 → 1.1.3 → 1.2.1 → 1.3.1 → 1.3.2 → 1.4.2 → 1.4.4 → 1.5.1 → 1.5.3 → 1.6.2 → 1.6.3` với tổng độ dài đúng **10 tuần (70 ngày)**. Bất kỳ sự chậm trễ nào trên chuỗi này đều ảnh hưởng trực tiếp tới ngày nộp báo cáo tuần 10.
>
> **Tệp bảng tính chi tiết:** Xem thêm tại [gantt_va_ke_hoach.xlsx](./gantt_va_ke_hoach.xlsx).
