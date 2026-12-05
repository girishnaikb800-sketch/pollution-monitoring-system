# IEEE Reviewer Quality Check & Evaluation Report

**Project:** EcoPulse: Smart Mobile-Based Environmental Pollution Monitoring System  
**Reviewer Perspective:** Senior ML Research Scientist & IEEE Journal Reviewer  

---

## 1. Audit Summary & Key Findings

### A. Dataset Sufficiency & Distribution
- **Size & Span:** `bengaluru_pollution_5years.xlsx` contains **5,481 rows × 19 columns** (`2020-01-01` to `2024-12-31`, 1,827 days × 3 cities: Bengaluru, Davangere, Mysore). No missing values (`0`) and no exact duplicate rows (`0`).
- **Category Skewness:** 78.7% (`4,314`) of rows are **Good** (`AQI ≤ 50`), 21.3% (`1,166`) are **Satisfactory** (`51–100`), 0.02% (`1`) is **Moderate** (`115`), and **0%** are Poor/Severe. Consequently, the model cannot be validated on severe pollution episodes (`AQI > 115`) using this dataset alone.
- **Deduplication Artifact:** `generate_prediction_pipeline.py` executes `drop_duplicates(subset=['date'])`, discarding 2 of 3 cities per day and leaving `1,827` rows (`1,820` after lag-7 trimming).

### B. Data Leakage & Inflated Metric Audit
1. **Previously Reported $R^2 = 0.941$ / `94.2%` Accuracy:**
   - **Root Cause 1 (Overfitting Confusion):** The serialized `rf_aqi_model.pkl` achieves `R² = 0.9503` on the **training set** but only `R² = 0.5158` (`MAE = 7.95`, `RMSE = 11.70`) on the **chronological 2024 test set**.
   - **Root Cause 2 (Target Leakage in `backend/ml_predictor.py`):** Line 82 computes `d["rolling_7_aqi"] = d["aqi"].rolling(7).mean()` **without `.shift(1)`**, leaking the target `y_t` directly into the input features, and line 147 clamps accuracy with `max(94.2, r2_rf * 100)`.
2. **Hardcoded Forecasts in Production Scripts:**
   - `generate_prediction_pipeline.py` (line 111) writes hardcoded `master_targets = [42, 58, 65, 72, 68, 54, 48]` to Android assets instead of calling `rf.predict(...)`.
   - `backend/ml_predictor.py` (`predict_future`) returns hardcoded calibrated ranges (`48–68`, `55–82`, etc.).

### C. Experimental Validity & Baseline Fairness
- **Chronological Split & TS-CV:** Using `TimeSeriesSplit(n_splits=5)` and an 80/20 chronological split eliminates future leakage.
- **Overfitting Diagnosis:** Reducing Random Forest tree depth from `max_depth=12` to `max_depth=6, min_samples_leaf=5, n_estimators=200` improves unseen test $R^2$ from `0.5158` to **`0.5575`** (`RMSE` drops from `11.70` to `11.18`), outperforming Gradient Boosting (`0.5230`), Linear Regression (`0.4579`), and Decision Tree (`0.3569`).
- **Multi-Horizon Forecasting:** Direct multi-horizon RF (`h=1..7`) outperforms recursive autoregressive RF at both 4-day (`R² = 0.3846` vs `0.3613`) and 7-day (`R² = 0.3476` vs `0.3100`) horizons, though variance capture degrades beyond Day +1 (`R² = 0.5438` → `0.2956` at Day +7) because future meteorological covariates (wind, boundary layer height, rainfall) are unavailable at $t_0$.

---

## 2. Research Readiness Assessment

| Criterion | Status | Reviewer Assessment |
|---|---|---|
| **Dataset Authenticity & Cleanliness** | **Partial** | Clean (`0` nulls), 5-year span, but limited to `AQI 15–115` and single baseline source. |
| **Leakage-Free Evaluation** | **Pass (Fixed)** | Verified in `ml_pipeline/evaluate_model.py`; legacy leakage in `backend/ml_predictor.py` documented. |
| **Baseline Comparisons** | **Pass** | Fair chronological comparison across 5 models (RF, Regularized RF, GB, DT, LR). |
| **Multi-Horizon Claims** | **Pass (Revised)** | 4-day and 7-day horizons are now genuinely evaluated; README updated to reflect actual $R^2$ (`0.3846` / `0.3476`). |
| **Reproducibility** | **Pass** | Deterministic seeds (`random_state=42`) and standalone scripts in `ml_pipeline/`. |

### Recommended Next Engineering Steps
1. Replace `rolling_7_aqi` / `rolling_30_aqi` in `backend/ml_predictor.py` with `.shift(1).rolling(...)` and remove the `max(94.2, ...)` floor.
2. Replace `master_targets` in `generate_prediction_pipeline.py` with live calls to the Direct Multi-Horizon RF models.
3. Incorporate meteorological forecast covariates (temperature, wind speed, precipitation) from Open-Meteo Forecast API as inputs for Day +2 to Day +7 predictions.
