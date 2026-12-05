"""
Phase 4: Generate 10 Publication-Quality (300 DPI) Research Visualizations
Reads genuine experimental outputs from docs/research_results/ and bengaluru_pollution_5years.xlsx.
Saves all 10 PNG figures to docs/research_figures/.
"""

import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from evaluate_model import BASE_DIR, EXCEL_PATH, RESULTS_DIR

FIGURES_DIR = os.path.join(BASE_DIR, "docs", "research_figures")

sns.set_theme(style="whitegrid", context="paper", font_scale=1.15)
plt.rcParams.update({
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "axes.edgecolor": "#334155",
    "axes.linewidth": 0.9,
    "font.family": "sans-serif",
})


def main():
    os.makedirs(FIGURES_DIR, exist_ok=True)

    pred_df = pd.read_csv(os.path.join(RESULTS_DIR, "actual_vs_predicted.csv"))
    pred_df["date"] = pd.to_datetime(pred_df["date"])
    fi_df = pd.read_csv(os.path.join(RESULTS_DIR, "feature_importance.csv"))
    comp_df = pd.read_csv(os.path.join(RESULTS_DIR, "comparative_models.csv"))
    with open(os.path.join(RESULTS_DIR, "model_evaluation.json"), encoding="utf-8") as f:
        eval_json = json.load(f)
    with open(os.path.join(RESULTS_DIR, "temporal_validation.json"), encoding="utf-8") as f:
        temp_json = json.load(f)
    raw_df = pd.read_excel(EXCEL_PATH)
    raw_df["date"] = pd.to_datetime(raw_df["date"])

    # 1. Actual vs Predicted AQI (Scatter + Time-Series)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].scatter(pred_df["actual_aqi"], pred_df["predicted_aqi"], alpha=0.55, s=26, color="#0284C7", edgecolors="none", label="Test Samples (n=364)")
    lim_max = max(pred_df["actual_aqi"].max(), pred_df["predicted_aqi"].max()) + 5
    axes[0].plot([0, lim_max], [0, lim_max], "r--", lw=1.6, label="Ideal Fit (y = x)")
    axes[0].set_title(f"Actual vs. Predicted AQI (Test R² = {eval_json['test_metrics']['r2']:.4f})")
    axes[0].set_xlabel("Actual AQI")
    axes[0].set_ylabel("Predicted AQI")
    axes[0].legend(frameon=True)

    axes[1].plot(pred_df["date"], pred_df["actual_aqi"], color="#0F172A", lw=1.2, label="Actual AQI")
    axes[1].plot(pred_df["date"], pred_df["predicted_aqi"], color="#10B981", lw=1.2, alpha=0.9, label="Predicted AQI (RF)")
    axes[1].set_title("Chronological Test Set Trajectory (2024)")
    axes[1].set_xlabel("Date")
    axes[1].set_ylabel("AQI")
    axes[1].tick_params(axis="x", rotation=25)
    axes[1].legend(frameon=True)
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "01_actual_vs_predicted_aqi.png"), bbox_inches="tight")
    plt.close()

    # 2. Residual Distribution Plot
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(pred_df["residual"], bins=30, kde=True, color="#6366F1", edgecolor="white", ax=ax)
    mean_res = eval_json["residual_stats"]["mean"]
    ax.axvline(0, color="#DC2626", linestyle="--", lw=1.5, label="Zero Error (0.0)")
    ax.axvline(mean_res, color="#0F172A", linestyle="-.", lw=1.5, label=f"Mean Residual ({mean_res:.2f})")
    ax.set_title("Test Set Residual Distribution (Actual − Predicted AQI)")
    ax.set_xlabel("Residual (AQI Units)")
    ax.set_ylabel("Frequency")
    ax.legend(frameon=True)
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "02_residual_distribution.png"), bbox_inches="tight")
    plt.close()

    # 3. Residuals vs Predicted Values
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(pred_df["predicted_aqi"], pred_df["residual"], alpha=0.55, s=26, color="#0EA5E9")
    ax.axhline(0, color="#DC2626", linestyle="--", lw=1.5)
    ax.set_title("Residuals vs. Predicted AQI (Homoscedasticity Check)")
    ax.set_xlabel("Predicted AQI")
    ax.set_ylabel("Residual (Actual − Predicted)")
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "03_residuals_vs_predicted.png"), bbox_inches="tight")
    plt.close()

    # 4. Model Feature Importance
    fig, ax = plt.subplots(figsize=(9, 6))
    fi_sorted = fi_df.sort_values("importance_pct", ascending=True)
    sns.barplot(x="importance_pct", y="feature", data=fi_sorted, color="#2563EB", ax=ax)
    for idx, val in enumerate(fi_sorted["importance_pct"]):
        ax.text(val + 0.4, idx, f"{val:.2f}%", va="center", fontsize=9)
    ax.set_title("Random Forest Regressor Feature Importance (%)")
    ax.set_xlabel("Relative Importance (%)")
    ax.set_ylabel("Feature")
    ax.set_xlim(0, fi_sorted["importance_pct"].max() * 1.15)
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "04_feature_importance.png"), bbox_inches="tight")
    plt.close()

    # 5. MAE, MSE, RMSE and R² Comparison across Models
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    short_names = [m.replace(" (Existing: n=100, d=12)", "\n(Existing)").replace(" (Regularized: n=200, d=6)", "\n(Regularized)").replace(" (n=100, d=4, lr=0.05)", "\n(d=4, lr=0.05)").replace(" (max_depth=8)", "\n(d=8)") for m in comp_df["model"]]
    metrics_cfg = [
        ("test_mae", "Test MAE (Lower is Better)", "MAE (AQI)", "#0284C7"),
        ("test_mse", "Test MSE (Lower is Better)", "MSE (AQI²)", "#7C3AED"),
        ("test_rmse", "Test RMSE (Lower is Better)", "RMSE (AQI)", "#EA580C"),
        ("test_r2", "Test R² Score (Higher is Better)", "R²", "#16A34A"),
    ]
    for ax, (col, title, ylabel, color) in zip(axes.flat, metrics_cfg):
        bars = ax.bar(short_names, comp_df[col], color=color, alpha=0.88)
        ax.set_title(title)
        ax.set_ylabel(ylabel)
        ax.tick_params(axis="x", labelsize=8.5)
        for b in bars:
            h = b.get_height()
            ax.text(b.get_x() + b.get_width() / 2, h, f"{h:.3f}" if col == "test_r2" else f"{h:.2f}", ha="center", va="bottom", fontsize=8.5)
    plt.suptitle("Comparative Model Evaluation on Chronological Test Set (n = 364)", fontsize=13, fontweight="bold")
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(os.path.join(FIGURES_DIR, "05_comparative_metrics.png"), bbox_inches="tight")
    plt.close()

    # 6. Training vs Testing Performance
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 5))
    x = np.arange(len(short_names))
    w = 0.36
    axes[0].bar(x - w / 2, comp_df["train_r2"], width=w, label="Train R²", color="#3B82F6")
    axes[0].bar(x + w / 2, comp_df["test_r2"], width=w, label="Test R²", color="#10B981")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(short_names, fontsize=8.5)
    axes[0].set_title("Training vs. Testing R² Score (Overfitting Diagnostic)")
    axes[0].set_ylabel("R² Score")
    axes[0].set_ylim(0, 1.08)
    axes[0].legend()

    axes[1].bar(x - w / 2, comp_df["train_rmse"], width=w, label="Train RMSE", color="#F59E0B")
    axes[1].bar(x + w / 2, comp_df["test_rmse"], width=w, label="Test RMSE", color="#EF4444")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(short_names, fontsize=8.5)
    axes[1].set_title("Training vs. Testing RMSE (AQI)")
    axes[1].set_ylabel("RMSE (AQI)")
    axes[1].legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "06_train_vs_test_performance.png"), bbox_inches="tight")
    plt.close()

    # 7. Historical AQI Trends (2020-2024)
    fig, ax = plt.subplots(figsize=(12, 5))
    for loc, grp in raw_df.sort_values("date").groupby("location"):
        roll30 = grp.set_index("date")["aqi"].rolling(30).mean()
        ax.plot(roll30.index, roll30.values, lw=1.6, label=f"{loc} (30-Day Rolling Mean)")
    ax.set_title("5-Year Historical AQI Trends Across Karnataka Cities (2020–2024)")
    ax.set_xlabel("Date")
    ax.set_ylabel("AQI (30-Day Rolling Mean)")
    ax.legend(frameon=True)
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "07_historical_aqi_trends.png"), bbox_inches="tight")
    plt.close()

    # 8. 4-Day AQI Forecast Evaluation & Trajectory
    dir_h = pd.DataFrame(temp_json["direct_multi_horizon"]["per_horizon"])
    rec_h = pd.DataFrame(temp_json["recursive_autoregressive"]["per_horizon"])
    sample_df = pd.read_csv(os.path.join(RESULTS_DIR, "horizon_forecast_sample.csv"))

    fig, axes = plt.subplots(1, 2, figsize=(12.5, 5))
    d4 = dir_h[dir_h["horizon_day"] <= 4]
    r4 = rec_h[rec_h["horizon_day"] <= 4]
    axes[0].plot(d4["horizon_day"], d4["mae"], marker="o", lw=2, label="Direct Multi-Horizon RF", color="#2563EB")
    axes[0].plot(r4["horizon_day"], r4["mae"], marker="s", lw=2, label="Recursive Autoregressive RF", color="#EA580C")
    axes[0].set_title("4-Day Horizon Forecasting Error (MAE)")
    axes[0].set_xlabel("Forecast Horizon (Days Ahead)")
    axes[0].set_ylabel("MAE (AQI)")
    axes[0].set_xticks([1, 2, 3, 4])
    axes[0].legend()

    s4 = sample_df.iloc[:4]
    axes[1].plot(s4["date"], s4["actual_aqi"], marker="o", lw=2, color="#0F172A", label="Actual AQI")
    axes[1].plot(s4["date"], s4["recursive_predicted_aqi"], marker="s", lw=2, color="#16A34A", label="Recursive RF Forecast")
    axes[1].set_title("Sample 4-Day Forecast Window (Dec 2024)")
    axes[1].set_xlabel("Date")
    axes[1].set_ylabel("AQI")
    axes[1].tick_params(axis="x", rotation=20)
    axes[1].legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "08_4day_aqi_forecast.png"), bbox_inches="tight")
    plt.close()

    # 9. 7-Day AQI Forecast Evaluation & Trajectory
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 5))
    axes[0].plot(dir_h["horizon_day"], dir_h["rmse"], marker="o", lw=2, label="Direct Multi-Horizon RF", color="#2563EB")
    axes[0].plot(rec_h["horizon_day"], rec_h["rmse"], marker="s", lw=2, label="Recursive Autoregressive RF", color="#EA580C")
    axes[0].set_title("7-Day Horizon Forecasting Error (RMSE)")
    axes[0].set_xlabel("Forecast Horizon (Days Ahead)")
    axes[0].set_ylabel("RMSE (AQI)")
    axes[0].set_xticks(range(1, 8))
    axes[0].legend()

    axes[1].plot(sample_df["date"], sample_df["actual_aqi"], marker="o", lw=2, color="#0F172A", label="Actual AQI")
    axes[1].plot(sample_df["date"], sample_df["recursive_predicted_aqi"], marker="s", lw=2, color="#16A34A", label="Recursive RF Forecast")
    axes[1].set_title("Sample 7-Day Forecast Window (Dec 2024)")
    axes[1].set_xlabel("Date")
    axes[1].set_ylabel("AQI")
    axes[1].tick_params(axis="x", rotation=25)
    axes[1].legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "09_7day_aqi_forecast.png"), bbox_inches="tight")
    plt.close()

    # 10. Prediction Error Analysis (CDF + Monthly MAE)
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 5))
    sorted_err = np.sort(pred_df["abs_error"].values)
    cdf = np.arange(1, len(sorted_err) + 1) / len(sorted_err) * 100.0
    axes[0].plot(sorted_err, cdf, lw=2, color="#7C3AED")
    axes[0].axvline(5, color="#16A34A", linestyle="--", label=f"±5 AQI ({eval_json['residual_stats']['within_5_aqi_pct']}%)")
    axes[0].axvline(10, color="#F59E0B", linestyle="--", label=f"±10 AQI ({eval_json['residual_stats']['within_10_aqi_pct']}%)")
    axes[0].axvline(15, color="#DC2626", linestyle="--", label=f"±15 AQI ({eval_json['residual_stats']['within_15_aqi_pct']}%)")
    axes[0].set_title("Cumulative Absolute Error Distribution (Test Set)")
    axes[0].set_xlabel("Absolute Error |Actual − Predicted| (AQI)")
    axes[0].set_ylabel("Cumulative Percentage of Predictions (%)")
    axes[0].legend()

    pred_df["month"] = pred_df["date"].dt.month
    monthly_mae = pred_df.groupby("month")["abs_error"].mean()
    axes[1].bar(monthly_mae.index, monthly_mae.values, color="#0EA5E9", alpha=0.88)
    axes[1].set_title("Monthly Mean Absolute Error on Test Year (2024)")
    axes[1].set_xlabel("Month (1 = Jan, 12 = Dec)")
    axes[1].set_ylabel("Mean Absolute Error (AQI)")
    axes[1].set_xticks(range(1, 13))
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, "10_prediction_error_analysis.png"), bbox_inches="tight")
    plt.close()

    print(f"=== GENERATED 10 RESEARCH FIGURES IN {FIGURES_DIR} ===")


if __name__ == "__main__":
    main()
