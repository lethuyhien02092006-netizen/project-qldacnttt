"""Thuật toán dự báo chi tiêu đơn giản & đánh giá độ chính xác (MAE, RMSE, MAPE)."""
import math
from typing import Any, Dict, List, Optional


def predict_sma(history: List[float], k: int = 3) -> float:
    """Trung bình trượt đơn giản (Simple Moving Average) với cửa sổ k tháng."""
    if not history:
        return 0.0
    window = history[-min(k, len(history)) :]
    return sum(window) / len(window)


def predict_wma(history: List[float], weights: Optional[List[float]] = None) -> float:
    """Trung bình trượt có trọng số (Weighted Moving Average), mặc định [0.2, 0.3, 0.5]."""
    if not history:
        return 0.0
    if weights is None:
        weights = [0.2, 0.3, 0.5]
    n = min(len(history), len(weights))
    window = history[-n:]
    used_weights = weights[-n:]
    total_w = sum(used_weights)
    if total_w <= 0:
        return predict_sma(window, n)
    return sum(v * w for v, w in zip(window, used_weights)) / total_w


def predict_ema(history: List[float], alpha: float = 0.5) -> float:
    """San bằng mũ đơn giản (Simple Exponential Smoothing) với hệ số làm mượt alpha."""
    if not history:
        return 0.0
    level = history[0]
    for value in history[1:]:
        level = alpha * value + (1.0 - alpha) * level
    return level


def predict_linear_regression(history: List[float]) -> float:
    """Hồi quy tuyến tính đơn y = a + b*t (OLS) dự báo cho bước thời gian kế tiếp."""
    n = len(history)
    if n == 0:
        return 0.0
    if n == 1:
        return history[0]

    xs = list(range(n))
    mean_x = sum(xs) / n
    mean_y = sum(history) / n
    numerator = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, history))
    denominator = sum((x - mean_x) ** 2 for x in xs)
    slope = (numerator / denominator) if denominator > 0 else 0.0
    intercept = mean_y - slope * mean_x
    prediction = intercept + slope * n
    return max(0.0, prediction)


def compute_error_metrics(actuals: List[float], predictions: List[float]) -> Dict[str, float]:
    """Tính toán 3 chỉ số đo sai số dự báo: MAE, RMSE, MAPE."""
    if not actuals or len(actuals) != len(predictions):
        return {"mae": 0.0, "rmse": 0.0, "mape": 0.0}

    abs_errors = [abs(a - p) for a, p in zip(actuals, predictions)]
    sq_errors = [(a - p) ** 2 for a, p in zip(actuals, predictions)]
    pct_errors = [abs(a - p) / a * 100.0 for a, p in zip(actuals, predictions) if a > 0]

    mae = sum(abs_errors) / len(abs_errors)
    rmse = math.sqrt(sum(sq_errors) / len(sq_errors))
    mape = (sum(pct_errors) / len(pct_errors)) if pct_errors else 0.0

    return {
        "mae": round(mae, 0),
        "rmse": round(rmse, 0),
        "mape": round(mape, 2),
    }


def evaluate_forecast_methods(
    months: List[str],
    values: List[float],
    sma_k: int = 3,
    ema_alpha: float = 0.5,
) -> Dict[str, Any]:
    """
    Thực hiện kiểm thử Walk-forward (dự báo cuộn từng bước một) trên chuỗi chi tiêu theo tháng.
    Bắt đầu đánh giá từ tháng thứ `start_idx = max(3, sma_k)` để đảm bảo đủ dữ liệu lịch sử.
    """
    n = len(values)
    if n < 4:
        return {
            "months": months,
            "actuals": values,
            "start_index": 0,
            "next_month_label": "Tháng kế tiếp",
            "methods": [],
            "best_method": None,
            "note": "Cần tối thiểu 4 tháng dữ liệu để kiểm thử độ chính xác dự báo.",
        }

    sma_k = max(2, min(sma_k, 6))
    ema_alpha = max(0.1, min(ema_alpha, 0.9))
    start_idx = min(max(3, sma_k), n - 1)

    method_specs = [
        ("SMA", f"Trung bình trượt đơn giản (SMA, k={sma_k})", lambda hist: predict_sma(hist, k=sma_k)),
        ("WMA", "Trung bình trượt có trọng số (WMA [0.2, 0.3, 0.5])", lambda hist: predict_wma(hist)),
        ("EMA", f"San bằng mũ đơn giản (EMA, α={ema_alpha:.1f})", lambda hist: predict_ema(hist, alpha=ema_alpha)),
        ("LR", "Hồi quy tuyến tính đơn (Linear Regression)", predict_linear_regression),
    ]

    actual_eval = values[start_idx:]
    methods_result: List[Dict[str, Any]] = []

    for code, name, fn in method_specs:
        series_preds: List[Optional[float]] = [None] * start_idx
        eval_preds: List[float] = []
        for idx in range(start_idx, n):
            pred = round(fn(values[:idx]), 0)
            series_preds.append(pred)
            eval_preds.append(pred)

        metrics = compute_error_metrics(actual_eval, eval_preds)
        next_pred = round(fn(values), 0)
        methods_result.append(
            {
                "code": code,
                "name": name,
                "mae": metrics["mae"],
                "rmse": metrics["rmse"],
                "mape": metrics["mape"],
                "next_forecast": next_pred,
                "series_predictions": series_preds,
            }
        )

    # Xếp hạng theo MAPE tăng dần, nếu bằng nhau xét tiếp MAE
    ranked = sorted(methods_result, key=lambda m: (m["mape"], m["mae"]))
    for rank, item in enumerate(ranked, start=1):
        item["rank"] = rank

    last_month = months[-1]
    year, mon = map(int, last_month.split("-"))
    next_year, next_mon = (year + 1, 1) if mon == 12 else (year, mon + 1)
    next_month_label = f"{next_year:04d}-{next_mon:02d}"

    return {
        "months": months,
        "actuals": values,
        "start_index": start_idx,
        "evaluated_months": months[start_idx:],
        "next_month_label": next_month_label,
        "methods": ranked,
        "best_method": ranked[0] if ranked else None,
        "params": {"sma_k": sma_k, "ema_alpha": ema_alpha},
    }
