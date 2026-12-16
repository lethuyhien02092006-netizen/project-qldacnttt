"""Khởi tạo cơ sở dữ liệu SQLite từ schema.sql và seed_data.sql."""
from pathlib import Path
import sqlite3

DB_DIR = Path(__file__).resolve().parent
DEFAULT_DB_PATH = DB_DIR / "expense_tracker.db"
SCHEMA_PATH = DB_DIR / "schema.sql"
SEED_PATH = DB_DIR / "seed_data.sql"


def init_database(db_path: Path = DEFAULT_DB_PATH, force_reset: bool = False) -> Path:
    """Tạo file SQLite và nạp dữ liệu mẫu nếu chưa tồn tại hoặc khi force_reset=True."""
    db_path = Path(db_path)
    if force_reset and db_path.exists():
        db_path.unlink()

    need_seed = not db_path.exists()
    conn = sqlite3.connect(db_path)
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
        conn.executescript(schema_sql)

        if need_seed:
            seed_sql = SEED_PATH.read_text(encoding="utf-8")
            conn.executescript(seed_sql)
        conn.commit()
    finally:
        conn.close()
    return db_path


if __name__ == "__main__":
    path = init_database(force_reset=True)
    print(f"Đã khởi tạo thành công CSDL tại: {path}")
