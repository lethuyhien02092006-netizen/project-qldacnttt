# Báo Cáo Tiến Độ & Giám Sát Giá Trị Thu Được (EVM Progress Report)

## 1. Tổng Quan Tiến Độ Theo Giai Đoạn (Tuần 1 – Tuần 10)

| Tuần | Mốc kiểm soát | Khối lượng hoàn thành | Trạng thái | Ghi chú điều hành |
| :-: | :--- | :---: | :---: | :--- |
| T1 – T2 | Khởi tạo & Phạm vi (`M1`) | 100% | Đúng hạn | Đã chốt Project Charter và Scope Statement |
| T3 | Lập kế hoạch WBS, Gantt, Chi phí (`M2`) | 100% | Đúng hạn | Xác định rõ đường găng 10 tuần |
| T4 – T5 | Đặc tả SRS, Thiết kế API & CSDL (`M3`) | 100% | Đúng hạn | Chốt schema SQLite 4 bảng & dữ liệu 12 tháng |
| T6 – T8 | Phát triển CSDL, Backend, Dự báo, UI (`M4`) | 100% | Đúng hạn | Tuần 7 chậm nhẹ 1 ngày ở module dự báo, đã bù ở tuần 8 |
| T9 | Kiểm thử chức năng, đánh giá mô hình (`M5`) | 100% | Đúng hạn | Pass 100% test case cảnh báo & độ chính xác dự báo |
| T10 | Báo cáo PDF & Nghiệm thu GitHub (`M6`) | 100% | Hoàn thành | Đóng gói đầy đủ theo cấu trúc `nhom12-66httt1/` |

---

## 2. Phân Tích Quản Trị Giá Trị Thu Được (Earned Value Management - EVM)

Dữ liệu đo lường tại các cột mốc chính (đơn vị: **VNĐ**, tổng ngân sách `BAC = 15.000.000 VNĐ`):

| Thời điểm đo | Giá trị kế hoạch (`PV`) | Giá trị thu được (`EV`) | Chi phí thực tế (`AC`) | Chỉ số tiến độ (`SPI = EV/PV`) | Chỉ số chi phí (`CPI = EV/AC`) | Đánh giá |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Tuần 3** | 3.700.000 | 3.700.000 | 3.600.000 | `1.00` | `1.03` | Đúng tiến độ, tiết kiệm nhẹ |
| **Tuần 5** | 6.700.000 | 6.700.000 | 6.650.000 | `1.00` | `1.01` | Đúng tiến độ, đúng ngân sách |
| **Tuần 7** | 10.400.000 | 9.900.000 | 10.100.000 | `0.95` | `0.98` | Trễ nhẹ 5% do tinh chỉnh công thức MAPE, đã xử lý ở T8 |
| **Tuần 9** | 13.700.000 | 13.700.000 | 13.550.000 | `1.00` | `1.01` | Bắt kịp 100% đường găng |
| **Tuần 10** | 15.000.000 | 15.000.000 | 14.750.000 | `1.00` | `1.02` | Hoàn thành 100% phạm vi, dư dự phòng 250.000 VNĐ |

---

## 3. Biểu Đồ Theo Dõi Tiến Độ Hoàn Thành (Burndown / Progress)

```mermaid
xychart-beta
    title "So sánh Giá trị Kế hoạch (PV) và Giá trị Thu được (EV) - Triệu VNĐ"
    x-axis ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10"]
    y-axis "Giá trị tích lũy (Triệu VNĐ)" 0 --> 16
    line [1.1, 2.3, 3.7, 5.1, 6.7, 8.5, 10.4, 12.2, 13.7, 15.0]
    line [1.1, 2.3, 3.7, 5.1, 6.7, 8.4, 9.9, 12.2, 13.7, 15.0]
```

---

## 4. Kết Luận Giám Sát
- **Phạm vi:** 19/19 gói công việc trong WBS được hoàn thành, không phát sinh phình phạm vi.
- **Tiến độ:** Chỉ số `SPI = 1.00` khi kết thúc dự án, đảm bảo nộp bài đúng thời hạn.
- **Chi phí:** Chỉ số `CPI = 1.02`, không vượt ngân sách `BAC`.
- **Chất lượng:** Ứng dụng demo và bộ số liệu đánh giá 4 phương pháp dự báo hoạt động ổn định, không phụ thuộc thư viện ngoài.
