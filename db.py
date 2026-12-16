"""Quản lý kết nối SQLite và tự động khởi tạo CSDL khi cần."""
from contextlib import contextmanager
from pathlib import Path
import sqlite3
import sys

DATABASE_DIR = Path(__file__).resolve().parent.parent / "database"
if str(DATABASE_DIR) not in sys.path:
    sys.path.insert(0, str(DATABASE_DIR))

from init_db import DEFAULT_DB_PATH, init_database  # noqa: E402


def ensure_db(db_path: Path = DEFAULT_DB_PATH) -> Path:
    """Đảm bảo tệp CSDL tồn tại và đã được khởi tạo bảng + dữ liệu mẫu."""
    return init_database(db_path=db_path, force_reset=False)


@contextmanager
def get_connection(db_path: Path = DEFAULT_DB_PATH):
    """Context manager cung cấp kết nối SQLite với Row factory."""
    ensure_db(db_path)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
