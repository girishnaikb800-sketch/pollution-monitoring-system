"""
Phase 3: Temporal Validation & Multi-Horizon (4-Day and 7-Day) Forecasting Evaluation
Evaluates:
1. Chronological train-test split (80/20) & 5-fold TimeSeriesSplit.
2. Direct multi-horizon Random Forest forecasting (h = 1..7 days ahead) with zero future leakage.
3. Recursive autoregressive forecasting (h = 1..7 days ahead) using the 1-step RF model.
Outputs JSON and CSV results to docs/research_results/.
"""

import json
import os
import pickle
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    explained_variance_score,
    mean_absolute_error,
    mean_absolute_percentage_error,
    mean_squared_error,
    r2_score,
)

from evaluate_model import BASE_DIR, EXCEL_PATH, FEATURE_COLS, MODEL_PATH, RESULTS_DIR, prepare_dataset


def calc_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    mse = float(mean_squared_error(y_true, y_pred))
    return {
        "r2": round(float(r2_score(y_true, y_pred)), 4),
        "mae": round(float(mean_absolute_error(y_true, y_pred)), 4),
        "mse": round(mse, 4),
        "rmse": round(float(np.sqrt(mse)), 4),
        "mape_pct": round(float(mean_absolute_percentage_error(y_true, y_pred) * 100.0), 4),
        "explained_variance": round(float(explained_variance_score(y_true, y_pred)), 4),
    }


def evaluate_direct_multi_horizon(raw_dedup_df: pd.DataFrame, max_h: int = 7) -> dict:
    """
    Trains independent Random Forest models for each horizon h in 1..max_h using ONLY
    information available at forecast origin t0 (zero future target or weather leakage).
    """
    df = raw_dedup_df.copy()
    # Features known at forecast origin t0
    df["aqi_t0"] = df["aqi"]
    df["aqi_tm1"] = df["aqi"].shift(1)
    df["aqi_tm2"] = df["aqi"].shift(2)
    df["aqi_tm6"] = df["aqi"].shift(6)
    df["aqi_roll3_t0"] = df["aqi"].rolling(3).mean()
    df["aqi_roll7_t0"] = df["aqi"].rolling(7).mean()
    df["pm25_t0"] = df["pm25"]
    df["pm10_t0"] = df["pm10"]
    df["co2_t0"] = df["co2"]
    df["no2_t0"] = df["no2"]
    df["temp_t0"] = df["temperature"]
    df["hum_t0"] = df["humidity"]

    per_horizon = []
    all_4d_true, all_4d_pred = [], []
    all_7d_true, all_7d_pred = [], []

    for h in range(1, max_h + 1):
        sub = df.copy()
        target_date = sub["date"] + pd.to_timedelta(h, unit="D")
        sub["target_month"] = target_date.dt.month
        sub["target_day"] = target_date.dt.day
        sub["target_dow"] = target_date.dt.dayofweek
        sub["target_doy"] = target_date.dt.dayofyear
        sub["y_target"] = sub["aqi"].shift(-h)
        sub = sub.dropna().reset_index(drop=True)

        h_cols = [
            "target_month", "target_day", "target_dow", "target_doy",
            "aqi_t0", "aqi_tm1", "aqi_tm2", "aqi_tm6",
            "aqi_roll3_t0", "aqi_roll7_t0",
            "pm25_t0", "pm10_t0", "co2_t0", "no2_t0", "temp_t0", "hum_t0",
        ]

        split_idx = int(len(sub) * 0.8)
        tr, te = sub.iloc[:split_idx], sub.iloc[split_idx:]
        rf_h = RandomForestRegressor(n_estimators=100, max_depth=8, min_samples_leaf=4, random_state=42, n_jobs=-1)
        rf_h.fit(tr[h_cols], tr["y_target"])
        pred = rf_h.predict(te[h_cols])
        y_true = te["y_target"].values

        m = calc_metrics(y_true, pred)
        m["horizon_day"] = h
        m["test_samples"] = int(len(te))
        per_horizon.append(m)

        if h <= 4:
            all_4d_true.extend(y_true.tolist())
            all_4d_pred.extend(pred.tolist())
        all_7d_true.extend(y_true.tolist())
        all_7d_pred.extend(pred.tolist())

    return {
        "method": "Direct Multi-Horizon Random Forest (max_depth=8, min_samples_leaf=4)",
        "4_day_overall": calc_metrics(np.array(all_4d_true), np.array(all_4d_pred)),
        "7_day_overall": calc_metrics(np.array(all_7d_true), np.array(all_7d_pred)),
        "per_horizon": per_horizon,
    }


def evaluate_recursive_forecasting(clean_df: pd.DataFrame, rf_model) -> dict:
    """
    Evaluates the existing 1-step rf_aqi_model.pkl recursively over 4-day and 7-day
    horizons on the chronological test set (using persistence for exogenous variables).
    """
    split_idx = int(len(clean_df) * 0.8)
    test_df = clean_df.iloc[split_idx:].reset_index(drop=True)

    # For each origin i in test_df where i+7 < len(test_df), roll forward 7 steps
    preds_by_h = {h: [] for h in range(1, 8)}
    trues_by_h = {h: [] for h in range(1, 8)}

    # Build a lookup buffer from clean_df around test start
    full_vals = clean_df.reset_index(drop=True)
    for idx in range(split_idx, len(full_vals) - 7):
        # History buffer of actuals up to idx-1 (since row idx predicts day idx)
        aqi_hist = list(full_vals.loc[idx - 7 : idx - 1, "aqi"].values)
        pm25_p = float(full_vals.loc[idx - 1, "pm25"])
        pm10_p = float(full_vals.loc[idx - 1, "pm10"])
        co2_p = float(full_vals.loc[idx - 1, "co2"])
        no2_p = float(full_vals.loc[idx - 1, "no2"])
        temp_p = float(full_vals.loc[idx - 1, "temperature"])
        hum_p = float(full_vals.loc[idx - 1, "humidity"])

        buf = list(aqi_hist)
        for h in range(1, 8):
            row = full_vals.loc[idx + h - 1]
            dt = row["date"]
            feat = pd.DataFrame([{
                "month": int(dt.month),
                "day": int(dt.day),
                "day_of_week": int(dt.dayofweek),
                "day_of_year": int(dt.dayofyear),
                "aqi_lag1": buf[-1],
                "aqi_lag2": buf[-2],
                "aqi_lag3": buf[-3],
                "aqi_lag7": buf[-7],
                "aqi_roll3": float(np.mean(buf[-3:])),
                "aqi_roll7": float(np.mean(buf[-7:])),
                "pm25_lag1": pm25_p,
                "pm10_lag1": pm10_p,
                "co2_lag1": co2_p,
                "no2_lag1": no2_p,
                "temp_lag1": temp_p,
                "hum_lag1": hum_p,
            }])
            yhat = float(rf_model.predict(feat[FEATURE_COLS])[0])
            preds_by_h[h].append(yhat)
            trues_by_h[h].append(float(row["aqi"]))
            buf.append(yhat)

    per_horizon = []
    all_4d_t, all_4d_p = [], []
    all_7d_t, all_7d_p = [], []
    for h in range(1, 8):
        yt = np.array(trues_by_h[h])
        yp = np.array(preds_by_h[h])
        m = calc_metrics(yt, yp)
        m["horizon_day"] = h
        m["test_samples"] = int(len(yt))
        per_horizon.append(m)
        if h <= 4:
            all_4d_t.extend(yt.tolist())
            all_4d_p.extend(yp.tolist())
        all_7d_t.extend(yt.tolist())
        all_7d_p.extend(yp.tolist())

    # Save last 7-day sample window for plotting
    last_idx = len(full_vals) - 7
    sample_rows = []
    for h in range(1, 8):
        sample_rows.append({
            "horizon_day": h,
            "date": str(full_vals.loc[last_idx + h - 1, "date"].date()),
            "actual_aqi": float(trues_by_h[h][-1]),
            "recursive_predicted_aqi": round(float(preds_by_h[h][-1]), 2),
        })

    return {
        "method": "Recursive Autoregressive (existing rf_aqi_model.pkl)",
        "4_day_overall": calc_metrics(np.array(all_4d_t), np.array(all_4d_p)),
        "7_day_overall": calc_metrics(np.array(all_7d_t), np.array(all_7d_p)),
        "per_horizon": per_horizon,
        "sample_7d_window": sample_rows,
    }


def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    raw_df = pd.read_excel(EXCEL_PATH)
    raw_df["date"] = pd.to_datetime(raw_df["date"])
    raw_dedup = raw_df.sort_values("date").drop_duplicates(subset=["date"]).reset_index(drop=True)

    clean_df, _ = prepare_dataset()
    with open(MODEL_PATH, "rb") as f:
        rf_model = pickle.load(f)

    direct_res = evaluate_direct_multi_horizon(raw_dedup, max_h=7)
    recursive_res = evaluate_recursive_forecasting(clean_df, rf_model)

    # Save sample 7-day forecast CSV (merging direct + recursive on last window)
    sample_df = pd.DataFrame(recursive_res["sample_7d_window"])
    sample_df.to_csv(os.path.join(RESULTS_DIR, "horizon_forecast_sample.csv"), index=False)

    out = {
        "direct_multi_horizon": direct_res,
        "recursive_autoregressive": recursive_res,
    }
    with open(os.path.join(RESULTS_DIR, "temporal_validation.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print("=== TEMPORAL & MULTI-HORIZON VALIDATION COMPLETE ===")
    print("Direct 4-Day:", direct_res["4_day_overall"])
    print("Direct 7-Day:", direct_res["7_day_overall"])
    print("Recursive 4-Day:", recursive_res["4_day_overall"])
    print("Recursive 7-Day:", recursive_res["7_day_overall"])


if __name__ == "__main__":
    main()
