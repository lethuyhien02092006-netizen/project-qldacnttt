"""Kiểm thử tự động cho DB, cảnh báo vượt ngân sách, thuật toán dự báo và REST API."""
from http.server import ThreadingHTTPServer
import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from urllib.request import Request, urlopen

BACKEND_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BACKEND_DIR.parent / "database"
for p in (BACKEND_DIR, DATABASE_DIR):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from budget_service import classify_budget_status  # noqa: E402
from forecasting import (  # noqa: E402
    compute_error_metrics,
    evaluate_forecast_methods,
    predict_ema,
    predict_linear_regression,
    predict_sma,
    predict_wma,
)
from init_db import init_database  # noqa: E402
from server import make_handler  # noqa: E402


class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "test_expense.db"
        init_database(db_path=self.db_path, force_reset=True)
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(self.db_path))
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.server.shutdown()
        self.server.server_close()
        self.tmp_dir.cleanup()

    def _request(self, method: str, path: str, body=None):
        url = f"http://127.0.0.1:{self.port}{path}"
        data = json.dumps(body).encode("utf-8") if body is not None else None
        headers = {"Content-Type": "application/json"} if body is not None else {}
        req = Request(url, data=data, headers=headers, method=method)
        with urlopen(req, timeout=5) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))

    def test_budget_thresholds(self):
        self.assertEqual(classify_budget_status(790_000, 1_000_000, 0.8), "OK")
        self.assertEqual(classify_budget_status(800_000, 1_000_000, 0.8), "WARNING")
        self.assertEqual(classify_budget_status(1_000_000, 1_000_000, 0.8), "EXCEEDED")

    def test_forecasting_formulas(self):
        series = [100.0, 200.0, 300.0, 400.0]
        self.assertAlmostEqual(predict_sma(series, k=3), 300.0)
        self.assertAlmostEqual(predict_wma(series), 200 * 0.2 + 300 * 0.3 + 400 * 0.5)
        self.assertAlmostEqual(predict_ema([100.0, 200.0], alpha=0.5), 150.0)
        self.assertAlmostEqual(predict_linear_regression(series), 500.0)

        metrics = compute_error_metrics([100.0, 200.0], [110.0, 180.0])
        self.assertEqual(metrics["mae"], 15.0)
        self.assertEqual(metrics["mape"], 10.0)

    def test_dashboard_and_alerts_on_seed_data(self):
        status, data = self._request("GET", "/api/dashboard?month=2026-12")
        self.assertEqual(status, 200)
        self.assertGreater(data["total_income"], 0)
        self.assertGreater(data["total_expense"], 0)
        alert_levels = {a["level"] for a in data["alerts"]}
        self.assertIn("WARNING", alert_levels)
        self.assertIn("EXCEEDED", alert_levels)

    def test_transaction_crud_triggers_alert_update(self):
        # Thêm giao dịch Đi lại lớn để đẩy từ OK lên EXCEEDED
        status, created = self._request(
            "POST",
            "/api/transactions",
            {
                "category_id": 3,
                "type": "expense",
                "amount": 300000,
                "tx_date": "2026-12-06",
                "note": "Sửa xe đột xuất",
            },
        )
        self.assertEqual(status, 201)
        di_lai = next(b for b in created["budget_summary"]["budgets"] if b["category_id"] == 3)
        self.assertEqual(di_lai["status"], "EXCEEDED")

        # Xóa giao dịch vừa thêm -> quay lại OK
        del_status, deleted = self._request("DELETE", f"/api/transactions/{created['id']}")
        self.assertEqual(del_status, 200)
        di_lai_after = next(b for b in deleted["budget_summary"]["budgets"] if b["category_id"] == 3)
        self.assertEqual(di_lai_after["status"], "OK")

    def test_forecast_endpoint_returns_ranked_methods(self):
        status, data = self._request("GET", "/api/forecast?category_id=all&sma_k=3&ema_alpha=0.5")
        self.assertEqual(status, 200)
        self.assertEqual(len(data["months"]), 12)
        self.assertEqual(len(data["methods"]), 4)
        self.assertIsNotNone(data["best_method"])
        codes = {m["code"] for m in data["methods"]}
        self.assertEqual(codes, {"SMA", "WMA", "EMA", "LR"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
