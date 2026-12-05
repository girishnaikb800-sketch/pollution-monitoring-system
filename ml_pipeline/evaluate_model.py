"""
Phase 2: Genuine Evaluation of Existing Trained Random Forest Model (rf_aqi_model.pkl)
Evaluates the serialized model on the exact chronological train/test split from
bengaluru_pollution_5years.xlsx without fabricating or clamping any metric.
Outputs JSON and CSV artifacts to docs/research_results/.
"""

import json
import os
import pickle
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import (
    explained_variance_score,
    mean_absolute_error,
    mean_absolute_percentage_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import TimeSeriesSplit

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCEL_PATH = os.path.join(BASE_DIR, "bengaluru_pollution_5years.xlsx")
MODEL_PATH = os.path.join(BASE_DIR, "rf_aqi_model.pkl")
RESULTS_DIR = os.path.join(BASE_DIR, "docs", "research_results")

FEATURE_COLS = [
    "month", "day", "day_of_week", "day_of_year",
    "aqi_lag1", "aqi_lag2", "aqi_lag3", "aqi_lag7",
    "aqi_roll3", "aqi_roll7",
    "pm25_lag1", "pm10_lag1", "co2_lag1", "no2_lag1", "temp_lag1", "hum_lag1",
]


def prepare_dataset(excel_path: str = EXCEL_PATH) -> tuple[pd.DataFrame, dict]:
    """Reproduces the exact preprocessing of generate_prediction_pipeline.py and audits it."""
    raw_df = pd.read_excel(excel_path)
    audit = {
        "raw_rows": int(len(raw_df)),
        "raw_cols": int(len(raw_df.columns)),
        "date_min": str(pd.to_datetime(raw_df["date"]).min().date()),
        "date_max": str(pd.to_datetime(raw_df["date"]).max().date()),
        "locations": raw_df["location"].value_counts().to_dict(),
        "missing_values_total": int(raw_df.isna().sum().sum()),
        "exact_duplicate_rows": int(raw_df.duplicated().sum()),
        "duplicate_dates_across_cities": int(raw_df["date"].duplicated().sum()),
    }

    df = raw_df.copy()
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)
    # Existing pipeline drops duplicate dates (retaining first city encountered per date)
    df = df.drop_duplicates(subset=["date"]).reset_index(drop=True)
    audit["dedup_unique_date_rows"] = int(len(df))

    df["aqi_lag1"] = df["aqi"].shift(1)
    df["aqi_lag2"] = df["aqi"].shift(2)
    df["aqi_lag3"] = df["aqi"].shift(3)
    df["aqi_lag7"] = df["aqi"].shift(7)
    df["aqi_roll3"] = df["aqi"].shift(1).rolling(3).mean()
    df["aqi_roll7"] = df["aqi"].shift(1).rolling(7).mean()
    df["pm25_lag1"] = df["pm25"].shift(1)
    df["pm10_lag1"] = df["pm10"].shift(1)
    df["co2_lag1"] = df["co2"].shift(1)
    df["no2_lag1"] = df["no2"].shift(1)
    df["temp_lag1"] = df["temperature"].shift(1)
    df["hum_lag1"] = df["humidity"].shift(1)

    clean_df = df.dropna().reset_index(drop=True)
    audit["clean_rows_after_lag7"] = int(len(clean_df))
    return clean_df, audit


def compute_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    mse = float(mean_squared_error(y_true, y_pred))
    rmse = float(np.sqrt(mse))
    mae = float(mean_absolute_error(y_true, y_pred))
    r2 = float(r2_score(y_true, y_pred))
    ev = float(explained_variance_score(y_true, y_pred))
    # MAPE is mathematically valid here because min(y_true) >= 15 > 0
    mape = float(mean_absolute_percentage_error(y_true, y_pred) * 100.0)
    return {
        "r2": round(r2, 4),
        "mae": round(mae, 4),
        "mse": round(mse, 4),
        "rmse": round(rmse, 4),
        "mape_pct": round(mape, 4),
        "explained_variance": round(ev, 4),
    }


def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    clean_df, audit = prepare_dataset()

    split_idx = int(len(clean_df) * 0.8)
    train_df = clean_df.iloc[:split_idx].copy()
    test_df = clean_df.iloc[split_idx:].copy()

    X_train, y_train = train_df[FEATURE_COLS], train_df["aqi"].values
    X_test, y_test = test_df[FEATURE_COLS], test_df["aqi"].values

    with open(MODEL_PATH, "rb") as f:
        rf_model = pickle.load(f)

    y_train_pred = rf_model.predict(X_train)
    y_test_pred = rf_model.predict(X_test)

    train_metrics = compute_metrics(y_train, y_train_pred)
    test_metrics = compute_metrics(y_test, y_test_pred)

    residuals = y_test - y_test_pred
    abs_errors = np.abs(residuals)
    residual_stats = {
        "mean": round(float(np.mean(residuals)), 4),
        "std": round(float(np.std(residuals)), 4),
        "median": round(float(np.median(residuals)), 4),
        "min": round(float(np.min(residuals)), 4),
        "max": round(float(np.max(residuals)), 4),
        "q25": round(float(np.percentile(residuals, 25)), 4),
        "q75": round(float(np.percentile(residuals, 75)), 4),
        "within_5_aqi_pct": round(float(np.mean(abs_errors <= 5.0) * 100.0), 2),
        "within_10_aqi_pct": round(float(np.mean(abs_errors <= 10.0) * 100.0), 2),
        "within_15_aqi_pct": round(float(np.mean(abs_errors <= 15.0) * 100.0), 2),
    }

    # Feature importance
    fi_df = pd.DataFrame({
        "feature": FEATURE_COLS,
        "importance": rf_model.feature_importances_,
    }).sort_values("importance", ascending=False).reset_index(drop=True)
    fi_df["importance_pct"] = (fi_df["importance"] * 100.0).round(2)
    fi_df.to_csv(os.path.join(RESULTS_DIR, "feature_importance.csv"), index=False)

    # TimeSeriesSplit (5 folds) cross-validation
    tscv = TimeSeriesSplit(n_splits=5)
    X_all = clean_df[FEATURE_COLS].values
    y_all = clean_df["aqi"].values
    cv_folds = []
    for fold_idx, (tr_idx, val_idx) in enumerate(tscv.split(X_all), start=1):
        m = clone(rf_model)
        m.fit(X_all[tr_idx], y_all[tr_idx])
        pred_val = m.predict(X_all[val_idx])
        fm = compute_metrics(y_all[val_idx], pred_val)
        fm["fold"] = fold_idx
        fm["train_size"] = int(len(tr_idx))
        fm["val_size"] = int(len(val_idx))
        cv_folds.append(fm)

    cv_summary = {
        "n_splits": 5,
        "mean_r2": round(float(np.mean([f["r2"] for f in cv_folds])), 4),
        "std_r2": round(float(np.std([f["r2"] for f in cv_folds])), 4),
        "mean_mae": round(float(np.mean([f["mae"] for f in cv_folds])), 4),
        "std_mae": round(float(np.std([f["mae"] for f in cv_folds])), 4),
        "mean_rmse": round(float(np.mean([f["rmse"] for f in cv_folds])), 4),
        "std_rmse": round(float(np.std([f["rmse"] for f in cv_folds])), 4),
        "folds": cv_folds,
    }

    # Save actual vs predicted CSV
    pred_df = pd.DataFrame({
        "date": test_df["date"].dt.strftime("%Y-%m-%d").values,
        "actual_aqi": y_test,
        "predicted_aqi": np.round(y_test_pred, 2),
        "residual": np.round(residuals, 2),
        "abs_error": np.round(abs_errors, 2),
    })
    pred_df.to_csv(os.path.join(RESULTS_DIR, "actual_vs_predicted.csv"), index=False)

    report = {
        "audit": audit,
        "split": {
            "train_samples": int(len(train_df)),
            "test_samples": int(len(test_df)),
            "train_date_range": f"{train_df['date'].min().date()} to {train_df['date'].max().date()}",
            "test_date_range": f"{test_df['date'].min().date()} to {test_df['date'].max().date()}",
        },
        "train_metrics": train_metrics,
        "test_metrics": test_metrics,
        "residual_stats": residual_stats,
        "time_series_cv": cv_summary,
        "top_features": fi_df.head(10).to_dict(orient="records"),
    }

    with open(os.path.join(RESULTS_DIR, "model_evaluation.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print("=== MODEL EVALUATION COMPLETE ===")
    print(f"Train Metrics: {train_metrics}")
    print(f"Test Metrics : {test_metrics}")
    print(f"Residual Stats: {residual_stats}")
    print(f"TS-CV (5-fold) Mean R2={cv_summary['mean_r2']} +/- {cv_summary['std_r2']}, MAE={cv_summary['mean_mae']}, RMSE={cv_summary['mean_rmse']}")


if __name__ == "__main__":
    main()
