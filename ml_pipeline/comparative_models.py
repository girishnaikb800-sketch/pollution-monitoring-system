"""
Phase 5: Comparative Model Experiments
Compares Random Forest Regressor (existing & regularized), Linear Regression,
Decision Tree Regressor, and Gradient Boosting Regressor on the exact same
chronological train/test split and 5-fold TimeSeriesSplit cross-validation.
Outputs JSON and CSV results to docs/research_results/.
"""

import json
import os
import time
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import TimeSeriesSplit
from sklearn.tree import DecisionTreeRegressor

from evaluate_model import FEATURE_COLS, RESULTS_DIR, compute_metrics, prepare_dataset


def main():
    os.makedirs(RESULTS_DIR, exist_ok=True)
    clean_df, _ = prepare_dataset()

    split_idx = int(len(clean_df) * 0.8)
    train_df = clean_df.iloc[:split_idx]
    test_df = clean_df.iloc[split_idx:]

    X_train, y_train = train_df[FEATURE_COLS].values, train_df["aqi"].values
    X_test, y_test = test_df[FEATURE_COLS].values, test_df["aqi"].values

    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree (max_depth=8)": DecisionTreeRegressor(max_depth=8, min_samples_leaf=5, random_state=42),
        "Random Forest (Existing: n=100, d=12)": RandomForestRegressor(
            n_estimators=100, max_depth=12, random_state=42, n_jobs=-1
        ),
        "Random Forest (Regularized: n=200, d=6)": RandomForestRegressor(
            n_estimators=200, max_depth=6, min_samples_leaf=5, random_state=42, n_jobs=-1
        ),
        "Gradient Boosting (n=100, d=4, lr=0.05)": GradientBoostingRegressor(
            n_estimators=100, max_depth=4, learning_rate=0.05, random_state=42
        ),
    }

    tscv = TimeSeriesSplit(n_splits=5)
    X_all, y_all = clean_df[FEATURE_COLS].values, clean_df["aqi"].values

    results = []
    for name, model in models.items():
        t0 = time.perf_counter()
        model.fit(X_train, y_train)
        fit_ms = round((time.perf_counter() - t0) * 1000.0, 2)

        tr_pred = model.predict(X_train)
        te_pred = model.predict(X_test)
        tr_m = compute_metrics(y_train, tr_pred)
        te_m = compute_metrics(y_test, te_pred)

        cv_r2, cv_mae, cv_rmse = [], [], []
        for tr_i, val_i in tscv.split(X_all):
            m_cv = model.__class__(**model.get_params())
            m_cv.fit(X_all[tr_i], y_all[tr_i])
            pv = m_cv.predict(X_all[val_i])
            cm = compute_metrics(y_all[val_i], pv)
            cv_r2.append(cm["r2"])
            cv_mae.append(cm["mae"])
            cv_rmse.append(cm["rmse"])

        results.append({
            "model": name,
            "train_r2": tr_m["r2"],
            "train_mae": tr_m["mae"],
            "train_rmse": tr_m["rmse"],
            "test_r2": te_m["r2"],
            "test_mae": te_m["mae"],
            "test_mse": te_m["mse"],
            "test_rmse": te_m["rmse"],
            "test_mape_pct": te_m["mape_pct"],
            "test_explained_variance": te_m["explained_variance"],
            "cv5_mean_r2": round(float(np.mean(cv_r2)), 4),
            "cv5_mean_mae": round(float(np.mean(cv_mae)), 4),
            "cv5_mean_rmse": round(float(np.mean(cv_rmse)), 4),
            "fit_time_ms": fit_ms,
        })

    comp_df = pd.DataFrame(results).sort_values("test_rmse", ascending=True).reset_index(drop=True)
    comp_df.to_csv(os.path.join(RESULTS_DIR, "comparative_models.csv"), index=False)
    with open(os.path.join(RESULTS_DIR, "comparative_models.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print("=== COMPARATIVE MODEL EXPERIMENTS COMPLETE ===")
    print(comp_df[["model", "train_r2", "test_r2", "test_mae", "test_rmse", "cv5_mean_r2"]].to_string(index=False))


if __name__ == "__main__":
    main()
