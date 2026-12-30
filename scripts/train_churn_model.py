#!/usr/bin/env python3
"""
Pure-Python L2-regularized Logistic Regression trainer for RetailPulse AI.
Trains deterministically on AWS_Clean_Upload.csv (80/20 stratified split, seed=42)
with zero external Python dependencies and exports fitted scaler, weights,
held-out test metrics, confusion matrix, presets, and parity sample rows to
data/churn_model_params.json.
"""

from __future__ import annotations

import csv
import json
import math
import random
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "AWS_Clean_Upload.csv"
OUT_PATH = ROOT / "data" / "churn_model_params.json"
FEATURES = ["DaysSinceLastOrder", "AvgOrderValue", "TotalOrders"]
TARGET = "Churned_YesNo"
SEED = 42
TEST_RATIO = 0.20
L2_LAMBDA = 1.0


def sigmoid(z: float) -> float:
    if z >= 0.0:
        ez = math.exp(-z)
        return 1.0 / (1.0 + ez)
    ez = math.exp(z)
    return ez / (1.0 + ez)


def load_rows() -> list[dict]:
    rows: list[dict] = []
    with CSV_PATH.open(newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows.append(
                {
                    "RetailerID": r["RetailerID"].strip(),
                    "DaysSinceLastOrder": float(r["DaysSinceLastOrder"]),
                    "AvgOrderValue": float(r["AvgOrderValue"]),
                    "TotalOrders": float(r["TotalOrders"]),
                    TARGET: int(r[TARGET].strip()),
                }
            )
    return rows


def stratified_split(rows: list[dict], test_ratio: float, seed: int) -> tuple[list[dict], list[dict]]:
    rng = random.Random(seed)
    pos = [r for r in rows if r[TARGET] == 1]
    neg = [r for r in rows if r[TARGET] == 0]
    rng.shuffle(pos)
    rng.shuffle(neg)
    n_pos_test = round(len(pos) * test_ratio)
    n_neg_test = round(len(neg) * test_ratio)
    test = pos[:n_pos_test] + neg[:n_neg_test]
    train = pos[n_pos_test:] + neg[n_neg_test:]
    rng.shuffle(train)
    rng.shuffle(test)
    return train, test


def fit_scaler(train: list[dict]) -> tuple[list[float], list[float]]:
    means: list[float] = []
    stds: list[float] = []
    for col in FEATURES:
        vals = [r[col] for r in train]
        mu = statistics.mean(vals)
        var = sum((v - mu) ** 2 for v in vals) / len(vals)
        sd = math.sqrt(var) if var > 0 else 1.0
        means.append(mu)
        stds.append(sd)
    return means, stds


def standardize(row: dict, means: list[float], stds: list[float]) -> list[float]:
    return [(row[col] - means[i]) / stds[i] for i, col in enumerate(FEATURES)]


def solve_linear_system(a: list[list[float]], b: list[float]) -> list[float]:
    """Gaussian elimination with partial pivoting for small dense systems."""
    n = len(b)
    mat = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(mat[r][col]))
        mat[col], mat[pivot] = mat[pivot], mat[col]
        diag = mat[col][col]
        if abs(diag) < 1e-12:
            raise ValueError("Singular Hessian encountered during optimization.")
        for j in range(col, n + 1):
            mat[col][j] /= diag
        for r in range(n):
            if r == col:
                continue
            factor = mat[r][col]
            for j in range(col, n + 1):
                mat[r][j] -= factor * mat[col][j]
    return [mat[i][n] for i in range(n)]


def fit_logistic_l2(
    x_train: list[list[float]],
    y_train: list[int],
    l2_lambda: float,
    max_iter: int = 50,
    tol: float = 1e-10,
) -> tuple[float, list[float], int]:
    """Fits L2-regularized logistic regression (intercept unpenalized) via Newton-Raphson."""
    d = len(x_train[0])
    p = d + 1  # [intercept, w0, w1, w2]
    theta = [0.0] * p
    iters = 0

    for step in range(1, max_iter + 1):
        iters = step
        grad = [0.0] * p
        hess = [[0.0] * p for _ in range(p)]

        for xi, yi in zip(x_train, y_train):
            aug = [1.0] + xi
            z = sum(theta[j] * aug[j] for j in range(p))
            prob = sigmoid(z)
            err = prob - yi
            w = max(prob * (1.0 - prob), 1e-12)
            for j in range(p):
                grad[j] += err * aug[j]
                for k in range(p):
                    hess[j][k] += w * aug[j] * aug[k]

        # L2 penalty on feature weights only (not intercept index 0)
        for j in range(1, p):
            grad[j] += l2_lambda * theta[j]
            hess[j][j] += l2_lambda

        delta = solve_linear_system(hess, grad)
        max_step = 0.0
        for j in range(p):
            theta[j] -= delta[j]
            if abs(delta[j]) > max_step:
                max_step = abs(delta[j])
        if max_step < tol:
            break

    return theta[0], theta[1:], iters


def predict_proba_raw(row: dict, intercept: float, weights: list[float], means: list[float], stds: list[float]) -> float:
    z_vec = standardize(row, means, stds)
    logit = intercept + sum(weights[i] * z_vec[i] for i in range(len(FEATURES)))
    return sigmoid(logit)


def compute_roc_auc(y_true: list[int], y_score: list[float]) -> float:
    """Exact ROC-AUC via rank-sum (Mann-Whitney U) with tie averaging."""
    pairs = sorted(zip(y_score, y_true), key=lambda t: t[0])
    n = len(pairs)
    n_pos = sum(y_true)
    n_neg = n - n_pos
    if n_pos == 0 or n_neg == 0:
        return 0.5
    rank_sum_pos = 0.0
    i = 0
    while i < n:
        j = i
        while j < n and pairs[j][0] == pairs[i][0]:
            j += 1
        avg_rank = (i + 1 + j) / 2.0
        pos_in_tie = sum(pairs[k][1] for k in range(i, j))
        rank_sum_pos += avg_rank * pos_in_tie
        i = j
    return (rank_sum_pos - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def evaluate(rows: list[dict], intercept: float, weights: list[float], means: list[float], stds: list[float], threshold: float = 0.5) -> dict:
    y_true = [r[TARGET] for r in rows]
    y_prob = [predict_proba_raw(r, intercept, weights, means, stds) for r in rows]
    y_pred = [1 if p >= threshold else 0 for p in y_prob]

    tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)

    n = len(y_true)
    accuracy = (tp + tn) / n if n else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    auc = compute_roc_auc(y_true, y_prob)

    return {
        "n_samples": n,
        "threshold": threshold,
        "accuracy": round(accuracy, 4),
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
        "roc_auc": round(auc, 4),
        "confusion_matrix": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
    }


def pick_presets(rows: list[dict], intercept: float, weights: list[float], means: list[float], stds: list[float]) -> list[dict]:
    retained = [r for r in rows if r[TARGET] == 0]
    churned = [r for r in rows if r[TARGET] == 1]

    def med(sub: list[dict], col: str) -> float:
        return round(statistics.median(r[col] for r in sub), 2)

    specs = [
        (
            "Typical Retained Retailer",
            "Median of Churned=0",
            int(round(med(retained, "DaysSinceLastOrder"))),
            med(retained, "AvgOrderValue"),
            int(round(med(retained, "TotalOrders"))),
        ),
        (
            "Borderline Account",
            "90d cutoff / median",
            90,
            med(rows, "AvgOrderValue"),
            int(round(med(rows, "TotalOrders"))),
        ),
        (
            "At-Risk Silent Account",
            "Median of Churned=1",
            int(round(med(churned, "DaysSinceLastOrder"))),
            med(churned, "AvgOrderValue"),
            int(round(med(churned, "TotalOrders"))),
        ),
    ]

    out = []
    for label, basis, days, aov, orders in specs:
        row = {"DaysSinceLastOrder": float(days), "AvgOrderValue": float(aov), "TotalOrders": float(orders)}
        p = predict_proba_raw(row, intercept, weights, means, stds)
        out.append(
            {
                "label": label,
                "basis": basis,
                "DaysSinceLastOrder": days,
                "AvgOrderValue": aov,
                "TotalOrders": orders,
                "predicted_proba": round(p, 6),
            }
        )
    return out


def pick_parity_rows(test_rows: list[dict], intercept: float, weights: list[float], means: list[float], stds: list[float]) -> list[dict]:
    """Selects 5 real held-out CSV rows spanning low to high probability for JS parity verification."""
    scored = sorted(
        [(predict_proba_raw(r, intercept, weights, means, stds), r) for r in test_rows],
        key=lambda t: t[0],
    )
    idxs = [0, len(scored) // 4, len(scored) // 2, (3 * len(scored)) // 4, len(scored) - 1]
    out = []
    for i in idxs:
        p, r = scored[i]
        out.append(
            {
                "retailer_id": r["RetailerID"],
                "DaysSinceLastOrder": r["DaysSinceLastOrder"],
                "AvgOrderValue": r["AvgOrderValue"],
                "TotalOrders": r["TotalOrders"],
                "actual_churned": r[TARGET],
                "python_proba": round(p, 8),
            }
        )
    return out


def compute_dataset_summary(rows: list[dict]) -> dict:
    churned = [r for r in rows if r[TARGET] == 1]
    retained = [r for r in rows if r[TARGET] == 0]
    return {
        "total_rows": len(rows),
        "total_columns": 5,
        "churned_count": len(churned),
        "retained_count": len(retained),
        "churn_rate_pct": round(100.0 * len(churned) / len(rows), 1),
        "retained_rate_pct": round(100.0 * len(retained) / len(rows), 1),
        "days_since_last_order": {
            "mean": round(statistics.mean(r["DaysSinceLastOrder"] for r in rows), 1),
            "median": round(statistics.median(r["DaysSinceLastOrder"] for r in rows), 1),
            "min": int(min(r["DaysSinceLastOrder"] for r in rows)),
            "max": int(max(r["DaysSinceLastOrder"] for r in rows)),
            "churned_mean": round(statistics.mean(r["DaysSinceLastOrder"] for r in churned), 1),
            "retained_mean": round(statistics.mean(r["DaysSinceLastOrder"] for r in retained), 1),
        },
        "avg_order_value": {
            "mean": round(statistics.mean(r["AvgOrderValue"] for r in rows), 2),
            "median": round(statistics.median(r["AvgOrderValue"] for r in rows), 2),
            "min": round(min(r["AvgOrderValue"] for r in rows), 2),
            "max": round(max(r["AvgOrderValue"] for r in rows), 2),
            "churned_mean": round(statistics.mean(r["AvgOrderValue"] for r in churned), 2),
            "retained_mean": round(statistics.mean(r["AvgOrderValue"] for r in retained), 2),
        },
        "total_orders": {
            "mean": round(statistics.mean(r["TotalOrders"] for r in rows), 1),
            "median": round(statistics.median(r["TotalOrders"] for r in rows), 1),
            "min": int(min(r["TotalOrders"] for r in rows)),
            "max": int(max(r["TotalOrders"] for r in rows)),
            "churned_mean": round(statistics.mean(r["TotalOrders"] for r in churned), 1),
            "retained_mean": round(statistics.mean(r["TotalOrders"] for r in retained), 1),
        },
    }


def main() -> None:
    rows = load_rows()
    train_rows, test_rows = stratified_split(rows, TEST_RATIO, SEED)
    means, stds = fit_scaler(train_rows)

    x_train = [standardize(r, means, stds) for r in train_rows]
    y_train = [r[TARGET] for r in train_rows]
    intercept, weights, iters = fit_logistic_l2(x_train, y_train, L2_LAMBDA)

    train_metrics = evaluate(train_rows, intercept, weights, means, stds)
    test_metrics = evaluate(test_rows, intercept, weights, means, stds)
    presets = pick_presets(rows, intercept, weights, means, stds)
    parity_rows = pick_parity_rows(test_rows, intercept, weights, means, stds)

    payload = {
        "model": "L2-Regularized Logistic Regression (Pure Python Newton-Raphson)",
        "dataset": "AWS_Clean_Upload.csv",
        "disclosure": "100% synthetic B2B retailer sample (zero employer or customer records)",
        "split": {
            "strategy": "80/20 stratified split",
            "seed": SEED,
            "train_rows": len(train_rows),
            "test_rows": len(test_rows),
            "l2_lambda": L2_LAMBDA,
            "iterations": iters,
        },
        "features": FEATURES,
        "scaler": {
            "mean": [round(m, 10) for m in means],
            "std": [round(s, 10) for s in stds],
        },
        "coefficients": {
            "intercept": round(intercept, 10),
            "weights": [round(w, 10) for w in weights],
        },
        "risk_tiers": {
            "low_max": 0.35,
            "medium_max": 0.65,
        },
        "dataset_summary": compute_dataset_summary(rows),
        "train_metrics": train_metrics,
        "test_metrics": test_metrics,
        "presets": presets,
        "parity_rows": parity_rows,
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {OUT_PATH.relative_to(ROOT)} (iters={iters})")
    print("Test metrics:", json.dumps(test_metrics))
    print("Presets:", json.dumps(presets))


if __name__ == "__main__":
    main()
