"""Nghiệp vụ tổng hợp thu chi và phát hiện cảnh báo vượt ngân sách."""
import sqlite3
from typing import Any, Dict, List, Optional


def classify_budget_status(spent: float, limit_amount: float, warning_threshold: float) -> str:
    """Phân loại trạng thái ngân sách theo 3 ngưỡng: OK, WARNING, EXCEEDED."""
    if limit_amount <= 0:
        return "OK"
    ratio = spent / limit_amount
    if ratio >= 1.0:
        return "EXCEEDED"
    if ratio >= warning_threshold:
        return "WARNING"
    return "OK"


def evaluate_month_budgets(conn: sqlite3.Connection, month: str) -> Dict[str, Any]:
    """Tính toán trạng thái ngân sách tháng và cập nhật bảng alerts cho tháng đó."""
    totals_row = conn.execute(
        """
        SELECT
            COALESCE(SUM(CASE WHEN type = 'income' THEN amount ELSE 0 END), 0) AS total_income,
            COALESCE(SUM(CASE WHEN type = 'expense' THEN amount ELSE 0 END), 0) AS total_expense
        FROM transactions
        WHERE substr(tx_date, 1, 7) = ?
        """,
        (month,),
    ).fetchone()

    total_income = float(totals_row["total_income"])
    total_expense = float(totals_row["total_expense"])

    spent_rows = conn.execute(
        """
        SELECT category_id, COALESCE(SUM(amount), 0) AS spent
        FROM transactions
        WHERE substr(tx_date, 1, 7) = ? AND type = 'expense'
        GROUP BY category_id
        """,
        (month,),
    ).fetchall()
    spent_by_cat = {int(r["category_id"]): float(r["spent"]) for r in spent_rows}

    budget_rows = conn.execute(
        """
        SELECT b.id, b.month, b.category_id, b.limit_amount, b.warning_threshold,
               c.name AS category_name, c.color AS category_color, c.icon AS category_icon
        FROM budgets b
        LEFT JOIN categories c ON b.category_id = c.id
        WHERE b.month = ?
        ORDER BY CASE WHEN b.category_id IS NULL THEN 0 ELSE 1 END, b.category_id
        """,
        (month,),
    ).fetchall()

    # Làm mới bản ghi cảnh báo của tháng này để phản ánh đúng trạng thái hiện tại
    conn.execute("DELETE FROM alerts WHERE month = ?", (month,))

    budgets_status: List[Dict[str, Any]] = []
    active_alerts: List[Dict[str, Any]] = []

    for row in budget_rows:
        cat_id: Optional[int] = row["category_id"]
        spent = total_expense if cat_id is None else spent_by_cat.get(int(cat_id), 0.0)
        limit_amount = float(row["limit_amount"])
        threshold = float(row["warning_threshold"])
        ratio = (spent / limit_amount) if limit_amount > 0 else 0.0
        status = classify_budget_status(spent, limit_amount, threshold)
        label = "Tổng ngân sách tháng" if cat_id is None else row["category_name"]

        item = {
            "id": row["id"],
            "month": month,
            "category_id": cat_id,
            "category_name": label,
            "color": "#1E3A8A" if cat_id is None else row["category_color"],
            "icon": "📊" if cat_id is None else row["category_icon"],
            "limit_amount": limit_amount,
            "warning_threshold": threshold,
            "spent_amount": spent,
            "remaining_amount": limit_amount - spent,
            "usage_percent": round(ratio * 100, 1),
            "status": status,
        }
        budgets_status.append(item)

        if status in ("WARNING", "EXCEEDED"):
            pct = round(ratio * 100, 1)
            if status == "EXCEEDED":
                msg = (
                    f"[VƯỢT NGÂN SÁCH] {label} tháng {month} đã chi {spent:,.0f}đ / "
                    f"hạn mức {limit_amount:,.0f}đ ({pct}%)."
                )
            else:
                msg = (
                    f"[CẢNH BÁO SỚM] {label} tháng {month} đạt {pct}% hạn mức "
                    f"({spent:,.0f}đ / {limit_amount:,.0f}đ)."
                )
            conn.execute(
                """
                INSERT INTO alerts (month, category_id, level, spent_amount, limit_amount, ratio, message)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (month, cat_id, status, spent, limit_amount, ratio, msg),
            )
            active_alerts.append(
                {
                    "month": month,
                    "category_id": cat_id,
                    "category_name": label,
                    "level": status,
                    "spent_amount": spent,
                    "limit_amount": limit_amount,
                    "usage_percent": pct,
                    "message": msg,
                }
            )

    return {
        "month": month,
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": total_income - total_expense,
        "budgets": budgets_status,
        "alerts": active_alerts,
    }
