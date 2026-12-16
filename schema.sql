-- Cơ sở dữ liệu Hệ thống Quản lý Chi tiêu & Cảnh báo Ngân sách Sinh viên
-- Nhóm 12 - Lớp 66HTTT1

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    type TEXT NOT NULL CHECK (type IN ('expense', 'income')),
    color TEXT NOT NULL DEFAULT '#3B82F6',
    icon TEXT NOT NULL DEFAULT '•'
);

CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_id INTEGER NOT NULL,
    type TEXT NOT NULL CHECK (type IN ('expense', 'income')),
    amount REAL NOT NULL CHECK (amount > 0),
    tx_date TEXT NOT NULL, -- Định dạng YYYY-MM-DD
    note TEXT DEFAULT '',
    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE RESTRICT
);

CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(tx_date);
CREATE INDEX IF NOT EXISTS idx_transactions_cat ON transactions(category_id);

CREATE TABLE IF NOT EXISTS budgets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    month TEXT NOT NULL, -- Định dạng YYYY-MM
    category_id INTEGER NULL, -- NULL đại diện cho Ngân sách Tổng tháng
    limit_amount REAL NOT NULL CHECK (limit_amount > 0),
    warning_threshold REAL NOT NULL DEFAULT 0.80 CHECK (warning_threshold > 0 AND warning_threshold < 1.0),
    UNIQUE(month, category_id),
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    month TEXT NOT NULL,
    category_id INTEGER NULL,
    level TEXT NOT NULL CHECK (level IN ('WARNING', 'EXCEEDED')),
    spent_amount REAL NOT NULL,
    limit_amount REAL NOT NULL,
    ratio REAL NOT NULL,
    message TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
);
