"""HTTP Server + REST API cho ứng dụng Quản lý Chi tiêu & Dự báo Sinh viên."""
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from typing import Any, Dict, Optional
from urllib.parse import parse_qs, urlparse

from budget_service import evaluate_month_budgets
from db import ensure_db, get_connection
from forecasting import evaluate_forecast_methods
from init_db import DEFAULT_DB_PATH

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"


def make_handler(db_path: Path = DEFAULT_DB_PATH):
    """Tạo lớp HTTP Handler gắn với đường dẫn SQLite chỉ định (thuận tiện cho kiểm thử)."""

    class AppHandler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(FRONTEND_DIR), **kwargs)

        def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
            # Giữ log gọn gàng trên console
            print(f"[API] {self.address_string()} - {format % args}")

        def _send_json(self, payload: Any, status: int = HTTPStatus.OK) -> None:
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(body)

        def _read_json_body(self) -> Dict[str, Any]:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0:
                return {}
            raw = self.rfile.read(length).decode("utf-8")
            return json.loads(raw)

        def do_OPTIONS(self) -> None:
            self.send_response(HTTPStatus.NO_CONTENT)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type")
            self.end_headers()

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path
            query = parse_qs(parsed.query)

            if not path.startswith("/api/"):
                if path == "/":
                    self.path = "/index.html"
                super().do_GET()
                return

            try:
                if path == "/api/health":
                    self._send_json({"status": "ok", "service": "nhom12-66httt1-expense-tracker"})
                elif path == "/api/categories":
                    self._handle_get_categories()
                elif path == "/api/dashboard":
                    month = query.get("month", ["2026-12"])[0]
                    self._handle_get_dashboard(month)
                elif path == "/api/transactions":
                    self._handle_get_transactions(query)
                elif path == "/api/budgets":
                    month = query.get("month", ["2026-12"])[0]
                    self._handle_get_budgets(month)
                elif path == "/api/alerts":
                    month = query.get("month", ["2026-12"])[0]
                    self._handle_get_alerts(month)
                elif path == "/api/forecast":
                    self._handle_get_forecast(query)
                else:
                    self._send_json({"error": "Không tìm thấy endpoint"}, HTTPStatus.NOT_FOUND)
            except Exception as exc:
                self._send_json({"error": str(exc)}, HTTPStatus.INTERNAL_SERVER_ERROR)

        def do_POST(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path
            try:
                data = self._read_json_body()
                if path == "/api/transactions":
                    self._handle_create_transaction(data)
                elif path == "/api/budgets":
                    self._handle_upsert_budget(data)
                else:
                    self._send_json({"error": "Không tìm thấy endpoint"}, HTTPStatus.NOT_FOUND)
            except ValueError as exc:
                self._send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
            except Exception as exc:
                self._send_json({"error": str(exc)}, HTTPStatus.INTERNAL_SERVER_ERROR)

        def do_PUT(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path
            try:
                if path.startswith("/api/transactions/"):
                    tx_id = int(path.rsplit("/", 1)[-1])
                    data = self._read_json_body()
                    self._handle_update_transaction(tx_id, data)
                else:
                    self._send_json({"error": "Không tìm thấy endpoint"}, HTTPStatus.NOT_FOUND)
            except ValueError as exc:
                self._send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
            except Exception as exc:
                self._send_json({"error": str(exc)}, HTTPStatus.INTERNAL_SERVER_ERROR)

        def do_DELETE(self) -> None:
            parsed = urlparse(self.path)
            path = parsed.path
            try:
                if path.startswith("/api/transactions/"):
                    tx_id = int(path.rsplit("/", 1)[-1])
                    self._handle_delete_transaction(tx_id)
                else:
                    self._send_json({"error": "Không tìm thấy endpoint"}, HTTPStatus.NOT_FOUND)
            except ValueError as exc:
                self._send_json({"error": str(exc)}, HTTPStatus.BAD_REQUEST)
            except Exception as exc:
                self._send_json({"error": str(exc)}, HTTPStatus.INTERNAL_SERVER_ERROR)

        def _handle_get_categories(self) -> None:
            with get_connection(db_path) as conn:
                rows = conn.execute("SELECT * FROM categories ORDER BY type, id").fetchall()
                self._send_json({"categories": [dict(r) for r in rows]})

        def _handle_get_dashboard(self, month: str) -> None:
            with get_connection(db_path) as conn:
                summary = evaluate_month_budgets(conn, month)
                cat_rows = conn.execute(
                    """
                    SELECT c.id, c.name, c.color, c.icon,
                           COALESCE(SUM(t.amount), 0) AS total
                    FROM categories c
                    LEFT JOIN transactions t
                      ON t.category_id = c.id
                     AND t.type = 'expense'
                     AND substr(t.tx_date, 1, 7) = ?
                    WHERE c.type = 'expense'
                    GROUP BY c.id
                    ORDER BY total DESC
                    """,
                    (month,),
                ).fetchall()
                months_rows = conn.execute(
                    "SELECT DISTINCT substr(tx_date, 1, 7) AS m FROM transactions ORDER BY m DESC"
                ).fetchall()
                summary["expense_by_category"] = [dict(r) for r in cat_rows]
                summary["available_months"] = [r["m"] for r in months_rows]
                self._send_json(summary)

        def _handle_get_transactions(self, query: Dict[str, list]) -> None:
            month = query.get("month", [None])[0]
            tx_type = query.get("type", [None])[0]
            cat_id = query.get("category_id", [None])[0]
            keyword = query.get("q", [None])[0]

            clauses = []
            params = []
            if month:
                clauses.append("substr(t.tx_date, 1, 7) = ?")
                params.append(month)
            if tx_type in ("expense", "income"):
                clauses.append("t.type = ?")
                params.append(tx_type)
            if cat_id and cat_id != "all":
                clauses.append("t.category_id = ?")
                params.append(int(cat_id))
            if keyword:
                clauses.append("LOWER(t.note) LIKE ?")
                params.append(f"%{keyword.strip().lower()}%")

            where_sql = ("WHERE " + " AND ".join(clauses)) if clauses else ""
            sql = f"""
                SELECT t.id, t.category_id, t.type, t.amount, t.tx_date, t.note, t.created_at,
                       c.name AS category_name, c.color AS category_color, c.icon AS category_icon
                FROM transactions t
                JOIN categories c ON t.category_id = c.id
                {where_sql}
                ORDER BY t.tx_date DESC, t.id DESC
            """
            with get_connection(db_path) as conn:
                rows = conn.execute(sql, params).fetchall()
                self._send_json({"transactions": [dict(r) for r in rows]})

        def _validate_tx_payload(self, data: Dict[str, Any]) -> Dict[str, Any]:
            tx_type = data.get("type")
            if tx_type not in ("expense", "income"):
                raise ValueError("Loại giao dịch phải là 'expense' hoặc 'income'.")
            amount = float(data.get("amount", 0))
            if amount <= 0:
                raise ValueError("Số tiền giao dịch phải lớn hơn 0.")
            tx_date = str(data.get("tx_date", "")).strip()
            if len(tx_date) != 10 or tx_date[4] != "-" or tx_date[7] != "-":
                raise ValueError("Ngày giao dịch phải có định dạng YYYY-MM-DD.")
            category_id = int(data.get("category_id", 0))
            if category_id <= 0:
                raise ValueError("Danh mục giao dịch không hợp lệ.")
            note = str(data.get("note", "")).strip()
            return {
                "category_id": category_id,
                "type": tx_type,
                "amount": amount,
                "tx_date": tx_date,
                "note": note,
            }

        def _handle_create_transaction(self, data: Dict[str, Any]) -> None:
            clean = self._validate_tx_payload(data)
            with get_connection(db_path) as conn:
                cur = conn.execute(
                    """
                    INSERT INTO transactions (category_id, type, amount, tx_date, note)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (clean["category_id"], clean["type"], clean["amount"], clean["tx_date"], clean["note"]),
                )
                tx_id = cur.lastrowid
                month = clean["tx_date"][:7]
                summary = evaluate_month_budgets(conn, month)
                self._send_json(
                    {"id": tx_id, "message": "Đã thêm giao dịch", "budget_summary": summary},
                    HTTPStatus.CREATED,
                )

        def _handle_update_transaction(self, tx_id: int, data: Dict[str, Any]) -> None:
            clean = self._validate_tx_payload(data)
            with get_connection(db_path) as conn:
                existing = conn.execute("SELECT tx_date FROM transactions WHERE id = ?", (tx_id,)).fetchone()
                if not existing:
                    self._send_json({"error": "Không tìm thấy giao dịch"}, HTTPStatus.NOT_FOUND)
                    return
                old_month = existing["tx_date"][:7]
                conn.execute(
                    """
                    UPDATE transactions
                    SET category_id = ?, type = ?, amount = ?, tx_date = ?, note = ?
                    WHERE id = ?
                    """,
                    (clean["category_id"], clean["type"], clean["amount"], clean["tx_date"], clean["note"], tx_id),
                )
                new_month = clean["tx_date"][:7]
                if old_month != new_month:
                    evaluate_month_budgets(conn, old_month)
                summary = evaluate_month_budgets(conn, new_month)
                self._send_json({"id": tx_id, "message": "Đã cập nhật giao dịch", "budget_summary": summary})

        def _handle_delete_transaction(self, tx_id: int) -> None:
            with get_connection(db_path) as conn:
                existing = conn.execute("SELECT tx_date FROM transactions WHERE id = ?", (tx_id,)).fetchone()
                if not existing:
                    self._send_json({"error": "Không tìm thấy giao dịch"}, HTTPStatus.NOT_FOUND)
                    return
                month = existing["tx_date"][:7]
                conn.execute("DELETE FROM transactions WHERE id = ?", (tx_id,))
                summary = evaluate_month_budgets(conn, month)
                self._send_json({"message": "Đã xóa giao dịch", "budget_summary": summary})

        def _handle_get_budgets(self, month: str) -> None:
            with get_connection(db_path) as conn:
                summary = evaluate_month_budgets(conn, month)
                self._send_json({"month": month, "budgets": summary["budgets"], "alerts": summary["alerts"]})

        def _handle_upsert_budget(self, data: Dict[str, Any]) -> None:
            month = str(data.get("month", "")).strip()
            if len(month) != 7 or month[4] != "-":
                raise ValueError("Tháng phải có định dạng YYYY-MM.")
            raw_cat = data.get("category_id")
            category_id: Optional[int] = None if raw_cat in (None, "", "null", "total") else int(raw_cat)
            limit_amount = float(data.get("limit_amount", 0))
            if limit_amount <= 0:
                raise ValueError("Hạn mức ngân sách phải lớn hơn 0.")
            warning_threshold = float(data.get("warning_threshold", 0.80))
            if not (0.1 <= warning_threshold < 1.0):
                raise ValueError("Ngưỡng cảnh báo phải nằm trong khoảng 10% - 99%.")

            with get_connection(db_path) as conn:
                if category_id is None:
                    existing = conn.execute(
                        "SELECT id FROM budgets WHERE month = ? AND category_id IS NULL", (month,)
                    ).fetchone()
                else:
                    existing = conn.execute(
                        "SELECT id FROM budgets WHERE month = ? AND category_id = ?", (month, category_id)
                    ).fetchone()

                if existing:
                    conn.execute(
                        "UPDATE budgets SET limit_amount = ?, warning_threshold = ? WHERE id = ?",
                        (limit_amount, warning_threshold, existing["id"]),
                    )
                else:
                    conn.execute(
                        """
                        INSERT INTO budgets (month, category_id, limit_amount, warning_threshold)
                        VALUES (?, ?, ?, ?)
                        """,
                        (month, category_id, limit_amount, warning_threshold),
                    )
                summary = evaluate_month_budgets(conn, month)
                self._send_json({"message": "Đã lưu hạn mức ngân sách", "budgets": summary["budgets"], "alerts": summary["alerts"]})

        def _handle_get_alerts(self, month: str) -> None:
            with get_connection(db_path) as conn:
                summary = evaluate_month_budgets(conn, month)
                self._send_json({"month": month, "alerts": summary["alerts"]})

        def _handle_get_forecast(self, query: Dict[str, list]) -> None:
            cat_param = query.get("category_id", ["all"])[0]
            sma_k = int(query.get("sma_k", ["3"])[0])
            ema_alpha = float(query.get("ema_alpha", ["0.5"])[0])

            with get_connection(db_path) as conn:
                if cat_param in ("all", "", None):
                    rows = conn.execute(
                        """
                        SELECT substr(tx_date, 1, 7) AS month, SUM(amount) AS total
                        FROM transactions
                        WHERE type = 'expense'
                        GROUP BY substr(tx_date, 1, 7)
                        ORDER BY month ASC
                        """
                    ).fetchall()
                    target_name = "Tổng chi tiêu hàng tháng"
                else:
                    cat_id = int(cat_param)
                    cat = conn.execute("SELECT name FROM categories WHERE id = ?", (cat_id,)).fetchone()
                    target_name = cat["name"] if cat else f"Danh mục #{cat_id}"
                    rows = conn.execute(
                        """
                        SELECT substr(tx_date, 1, 7) AS month, SUM(amount) AS total
                        FROM transactions
                        WHERE type = 'expense' AND category_id = ?
                        GROUP BY substr(tx_date, 1, 7)
                        ORDER BY month ASC
                        """,
                        (cat_id,),
                    ).fetchall()

            months = [r["month"] for r in rows]
            values = [float(r["total"]) for r in rows]
            result = evaluate_forecast_methods(months, values, sma_k=sma_k, ema_alpha=ema_alpha)
            result["target_name"] = target_name
            self._send_json(result)

    return AppHandler


def run_server(host: str = "127.0.0.1", port: int = 8000, db_path: Path = DEFAULT_DB_PATH) -> None:
    """Khởi chạy máy chủ web tích hợp API + Frontend."""
    ensure_db(db_path)
    server = ThreadingHTTPServer((host, port), make_handler(db_path))
    print(f"Ứng dụng Quản lý Chi tiêu Nhóm 12 đang chạy tại: http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng máy chủ.")
    finally:
        server.server_close()


if __name__ == "__main__":
    run_server()
