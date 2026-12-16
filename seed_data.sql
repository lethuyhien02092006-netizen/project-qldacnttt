-- Dữ liệu mẫu 12 tháng (2026-01 đến 2026-12) cho sinh viên đại học
-- Phục vụ kiểm thử cảnh báo vượt ngân sách và đánh giá 4 phương pháp dự báo

INSERT OR IGNORE INTO categories (id, name, type, color, icon) VALUES
    (1, 'Ăn uống', 'expense', '#EF4444', '🍜'),
    (2, 'Nhà trọ & Điện nước', 'expense', '#3B82F6', '🏠'),
    (3, 'Đi lại', 'expense', '#10B981', '🚌'),
    (4, 'Học tập & Tài liệu', 'expense', '#8B5CF6', '📚'),
    (5, 'Giải trí & Mua sắm', 'expense', '#F59E0B', '🎧'),
    (6, 'Y tế & Khác', 'expense', '#64748B', '💊'),
    (7, 'Trợ cấp gia đình', 'income', '#059669', '💳'),
    (8, 'Làm thêm & Học bổng', 'income', '#0EA5E9', '💼');

-- Ngân sách mẫu cho tháng hiện tại 2026-12 (gồm Tổng tháng và từng danh mục)
INSERT OR IGNORE INTO budgets (month, category_id, limit_amount, warning_threshold) VALUES
    ('2026-12', NULL, 5200000, 0.80), -- Tổng ngân sách tháng
    ('2026-12', 1, 2000000, 0.80),    -- Ăn uống (sẽ ở trạng thái WARNING ~92%)
    ('2026-12', 2, 1800000, 0.80),    -- Nhà trọ (sẽ ở trạng thái WARNING ~97%)
    ('2026-12', 3, 450000, 0.80),     -- Đi lại (OK)
    ('2026-12', 4, 500000, 0.80),     -- Học tập (OK)
    ('2026-12', 5, 550000, 0.80),     -- Giải trí & Mua sắm (sẽ ở trạng thái EXCEEDED ~116%)
    ('2026-12', 6, 300000, 0.80);     -- Y tế & Khác (OK)

-- Giao dịch thu & chi từ tháng 01/2026 đến tháng 12/2026
-- Tháng 01/2026 (Tổng chi: 4,250,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3500000, '2026-01-02', 'Trợ cấp gia đình tháng 1'),
    (8, 'income', 1400000, '2026-01-25', 'Lương gia sư tháng 1'),
    (2, 'expense', 1650000, '2026-01-05', 'Tiền phòng trọ và điện nước T1'),
    (1, 'expense', 850000, '2026-01-12', 'Ăn uống nửa đầu tháng 1'),
    (1, 'expense', 780000, '2026-01-26', 'Ăn uống nửa cuối tháng 1'),
    (3, 'expense', 320000, '2026-01-08', 'Vé xe buýt tháng và xăng xe'),
    (4, 'expense', 240000, '2026-01-14', 'Mua giáo trình kỳ mới'),
    (5, 'expense', 290000, '2026-01-20', 'Xem phim và cà phê với bạn'),
    (6, 'expense', 120000, '2026-01-28', 'Mua thuốc cảm và đồ dùng cá nhân');

-- Tháng 02/2026 (Tổng chi: 4,380,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3500000, '2026-02-02', 'Trợ cấp gia đình tháng 2'),
    (8, 'income', 1500000, '2026-02-26', 'Lương trợ giảng tháng 2'),
    (2, 'expense', 1650000, '2026-02-05', 'Tiền trọ và điện nước T2'),
    (1, 'expense', 890000, '2026-02-11', 'Chi phí ăn uống đầu tháng 2'),
    (1, 'expense', 810000, '2026-02-24', 'Chi phí ăn uống cuối tháng 2'),
    (3, 'expense', 340000, '2026-02-15', 'Vé xe khách về quê và đi lại'),
    (4, 'expense', 210000, '2026-02-18', 'In tài liệu bài tập lớn'),
    (5, 'expense', 350000, '2026-02-21', 'Mua áo khoác giảm giá'),
    (6, 'expense', 130000, '2026-02-27', 'Đồ dùng sinh hoạt');

-- Tháng 03/2026 (Tổng chi: 4,510,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3500000, '2026-03-02', 'Trợ cấp gia đình tháng 3'),
    (8, 'income', 1600000, '2026-03-27', 'Lương làm thêm tháng 3'),
    (2, 'expense', 1680000, '2026-03-05', 'Tiền trọ và điện nước T3'),
    (1, 'expense', 910000, '2026-03-12', 'Ăn uống nửa đầu T3'),
    (1, 'expense', 840000, '2026-03-25', 'Ăn uống nửa cuối T3'),
    (3, 'expense', 310000, '2026-03-09', 'Vé xe buýt và gửi xe'),
    (4, 'expense', 280000, '2026-03-16', 'Sách tham khảo chuyên ngành'),
    (5, 'expense', 340000, '2026-03-22', 'Liên hoan câu lạc bộ'),
    (6, 'expense', 150000, '2026-03-28', 'Vitamin và chi phí lặt vặt');

-- Tháng 04/2026 (Tổng chi: 4,620,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3600000, '2026-04-02', 'Trợ cấp gia đình tháng 4'),
    (8, 'income', 1550000, '2026-04-26', 'Lương gia sư tháng 4'),
    (2, 'expense', 1700000, '2026-04-05', 'Tiền phòng trọ và điện nước T4'),
    (1, 'expense', 920000, '2026-04-13', 'Ăn uống nửa đầu T4'),
    (1, 'expense', 860000, '2026-04-26', 'Ăn uống nửa cuối T4'),
    (3, 'expense', 330000, '2026-04-10', 'Xăng xe và gửi xe trường'),
    (4, 'expense', 260000, '2026-04-17', 'Tài liệu ôn thi giữa kỳ'),
    (5, 'expense', 410000, '2026-04-22', 'Mua tai nghe học online'),
    (6, 'expense', 140000, '2026-04-29', 'Chi phí y tế nhỏ');

-- Tháng 05/2026 (Tổng chi: 4,790,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3600000, '2026-05-02', 'Trợ cấp gia đình tháng 5'),
    (8, 'income', 1700000, '2026-05-26', 'Lương làm thêm tháng 5'),
    (2, 'expense', 1720000, '2026-05-05', 'Tiền trọ + tiền điện mùa nóng T5'),
    (1, 'expense', 950000, '2026-05-12', 'Ăn uống và nước giải khát T5'),
    (1, 'expense', 880000, '2026-05-25', 'Ăn uống cuối tháng 5'),
    (3, 'expense', 350000, '2026-05-08', 'Đi lại và bảo dưỡng xe'),
    (4, 'expense', 310000, '2026-05-15', 'In ấn báo cáo đồ án kỳ'),
    (5, 'expense', 420000, '2026-05-20', 'Đi chơi cuối kỳ cùng lớp'),
    (6, 'expense', 160000, '2026-05-28', 'Đồ dùng cá nhân');

-- Tháng 06/2026 (Tổng chi: 4,880,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3600000, '2026-06-02', 'Trợ cấp gia đình tháng 6'),
    (8, 'income', 1800000, '2026-06-27', 'Lương làm thêm hè T6'),
    (2, 'expense', 1760000, '2026-06-05', 'Tiền trọ và điện điều hòa T6'),
    (1, 'expense', 960000, '2026-06-11', 'Ăn uống đầu tháng 6'),
    (1, 'expense', 910000, '2026-06-24', 'Ăn uống cuối tháng 6'),
    (3, 'expense', 360000, '2026-06-14', 'Đi lại thực tập hè'),
    (4, 'expense', 290000, '2026-06-18', 'Khóa học trực tuyến ngắn hạn'),
    (5, 'expense', 430000, '2026-06-22', 'Mua sắm mùa hè'),
    (6, 'expense', 170000, '2026-06-29', 'Chăm sóc sức khỏe');

-- Tháng 07/2026 (Tổng chi: 4,940,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3600000, '2026-07-02', 'Trợ cấp gia đình tháng 7'),
    (8, 'income', 1900000, '2026-07-26', 'Lương thực tập bán thời gian T7'),
    (2, 'expense', 1780000, '2026-07-05', 'Tiền trọ và điện nước cao điểm T7'),
    (1, 'expense', 980000, '2026-07-12', 'Ăn uống nửa đầu T7'),
    (1, 'expense', 930000, '2026-07-25', 'Ăn uống nửa cuối T7'),
    (3, 'expense', 380000, '2026-07-10', 'Xăng xe đi làm thêm'),
    (4, 'expense', 250000, '2026-07-16', 'Sách kỹ năng chuyên môn'),
    (5, 'expense', 440000, '2026-07-21', 'Du lịch ngắn ngày cuối tuần'),
    (6, 'expense', 180000, '2026-07-28', 'Chi phí phát sinh khác');

-- Tháng 08/2026 (Tổng chi: 5,090,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3800000, '2026-08-02', 'Trợ cấp gia đình tháng 8'),
    (8, 'income', 2000000, '2026-08-25', 'Học bổng khuyến khích học tập'),
    (2, 'expense', 1750000, '2026-08-05', 'Tiền trọ và điện nước T8'),
    (1, 'expense', 970000, '2026-08-12', 'Ăn uống đầu T8'),
    (1, 'expense', 940000, '2026-08-24', 'Ăn uống cuối T8'),
    (3, 'expense', 390000, '2026-08-09', 'Vé xe lên trường đầu năm học'),
    (4, 'expense', 460000, '2026-08-18', 'Mua giáo trình và dụng cụ học kỳ mới'),
    (5, 'expense', 410000, '2026-08-22', 'Gặp mặt bạn bè đầu năm học'),
    (6, 'expense', 170000, '2026-08-29', 'Khám sức khỏe định kỳ');

-- Tháng 09/2026 (Tổng chi: 5,210,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3800000, '2026-09-02', 'Trợ cấp gia đình tháng 9'),
    (8, 'income', 1750000, '2026-09-26', 'Lương làm thêm tháng 9'),
    (2, 'expense', 1740000, '2026-09-05', 'Tiền phòng trọ T9'),
    (1, 'expense', 990000, '2026-09-12', 'Ăn uống đầu T9'),
    (1, 'expense', 960000, '2026-09-25', 'Ăn uống cuối T9'),
    (3, 'expense', 370000, '2026-09-11', 'Vé xe buýt và xăng xe'),
    (4, 'expense', 520000, '2026-09-15', 'Đăng ký tài liệu học phần mới'),
    (5, 'expense', 450000, '2026-09-21', 'Mua balo mới'),
    (6, 'expense', 180000, '2026-09-28', 'Đồ dùng phòng trọ');

-- Tháng 10/2026 (Tổng chi: 5,280,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3800000, '2026-10-02', 'Trợ cấp gia đình tháng 10'),
    (8, 'income', 1850000, '2026-10-26', 'Lương làm thêm tháng 10'),
    (2, 'expense', 1740000, '2026-10-05', 'Tiền trọ và điện nước T10'),
    (1, 'expense', 1020000, '2026-10-13', 'Ăn uống đầu tháng 10'),
    (1, 'expense', 980000, '2026-10-26', 'Ăn uống cuối tháng 10'),
    (3, 'expense', 360000, '2026-10-09', 'Đi lại và gửi xe'),
    (4, 'expense', 420000, '2026-10-16', 'In tài liệu và mua sổ tay'),
    (5, 'expense', 560000, '2026-10-22', 'Sinh nhật bạn và giải trí'),
    (6, 'expense', 200000, '2026-10-29', 'Chi phí lặt vặt');

-- Tháng 11/2026 (Tổng chi: 5,410,000)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3800000, '2026-11-02', 'Trợ cấp gia đình tháng 11'),
    (8, 'income', 1950000, '2026-11-26', 'Lương gia sư tháng 11'),
    (2, 'expense', 1750000, '2026-11-05', 'Tiền phòng trọ và điện nước T11'),
    (1, 'expense', 1050000, '2026-11-12', 'Ăn uống nửa đầu T11'),
    (1, 'expense', 1010000, '2026-11-25', 'Ăn uống nửa cuối T11'),
    (3, 'expense', 380000, '2026-11-08', 'Đi lại tháng 11'),
    (4, 'expense', 440000, '2026-11-17', 'Tài liệu đồ án QLDACNTT'),
    (5, 'expense', 590000, '2026-11-20', 'Mua sắm Black Friday'),
    (6, 'expense', 190000, '2026-11-28', 'Thuốc men và khác');

-- Tháng 12/2026 (Tháng hiện tại - Tổng chi: 5,190,000 -> gần chạm ngưỡng Tổng 5,200,000!)
INSERT INTO transactions (category_id, type, amount, tx_date, note) VALUES
    (7, 'income', 3800000, '2026-12-01', 'Trợ cấp gia đình tháng 12'),
    (8, 'income', 1900000, '2026-12-05', 'Tạm ứng lương làm thêm T12'),
    (2, 'expense', 1750000, '2026-12-02', 'Tiền trọ và điện nước T12 (97.2% hạn mức)'),
    (1, 'expense', 980000, '2026-12-03', 'Đi chợ và ăn uống tuần 1 T12'),
    (1, 'expense', 860000, '2026-12-05', 'Ăn uống và liên hoan nhóm T12'),
    (3, 'expense', 310000, '2026-12-03', 'Vé xe buýt tháng và xăng xe T12'),
    (4, 'expense', 360000, '2026-12-04', 'In báo cáo đồ án và tài liệu ôn thi'),
    (5, 'expense', 640000, '2026-12-05', 'Mua quà và giải trí cuối tuần (Vượt hạn mức!)'),
    (6, 'expense', 150000, '2026-12-04', 'Đồ dùng sinh hoạt tháng 12');
