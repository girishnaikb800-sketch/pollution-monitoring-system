# Experimental Results — EcoPulse AQI Prediction

All metrics below were computed directly from `bengaluru_pollution_5years.xlsx` (chronological 80/20 split: 1,456 train / 364 test) using `ml_pipeline/evaluate_model.py`, `ml_pipeline/temporal_validation.py`, and `ml_pipeline/comparative_models.py`.

## 1. Existing Model (`rf_aqi_model.pkl`) Evaluation

| Split / Protocol | R² | MAE (AQI) | MSE (AQI²) | RMSE (AQI) | MAPE (%) | Explained Variance |
|---|---:|---:|---:|---:|---:|---:|
| **Training Set** ($n = 1,456$) | 0.9503 | 2.8501 | 14.3046 | 3.7821 | 8.2008 | 0.9503 |
| **Test Set** ($n = 364$, 2024) | 0.5158 | 7.9507 | 136.7790 | 11.6953 | 26.6120 | 0.5226 |
| **5-Fold TimeSeriesSplit CV** | 0.6206 ± 0.0744 | 7.3710 ± 0.5944 | — | 9.9803 ± 0.6422 | — | — |

### Residual & Error Tolerance Summary (Test Set)
- **Mean Residual**: `-1.3885` AQI (std = `11.6125`, median = `-1.5674`, min = `-38.3810`, max = `60.4297`)
- **Predictions within ±5 AQI**: `50.00%`
- **Predictions within ±10 AQI**: `70.05%`
- **Predictions within ±15 AQI**: `82.69%`

## 2. Comparative Model Analysis (Chronological Test Set, $n = 364$)

| Model | Train R² | Test R² | Test MAE | Test MSE | Test RMSE | Test MAPE (%) | 5-Fold TS-CV R² | Fit Time (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Random Forest (Regularized: n=200, d=6)** | 0.8113 | **0.5575** | **7.5950** | **124.9995** | **11.1803** | **24.77** | **0.6307** | 714.60 |
| **Gradient Boosting (n=100, d=4, lr=0.05)** | 0.8559 | 0.5230 | 7.7703 | 134.7530 | 11.6083 | 26.01 | 0.6112 | 994.86 |
| **Random Forest (Existing: n=100, d=12)** | 0.9503 | 0.5158 | 7.9507 | 136.7790 | 11.6953 | 26.61 | 0.6206 | 530.48 |
| **Linear Regression** | 0.7246 | 0.4579 | 8.8141 | 153.1384 | 12.3749 | 30.57 | -0.5520 | 178.72 |
| **Decision Tree (max_depth=8)** | 0.8507 | 0.3569 | 9.1863 | 181.6771 | 13.4788 | 29.27 | 0.4311 | 33.71 |

*Note: Exact `test_mse` and `fit_time_ms` are stored in `docs/research_results/comparative_models.csv`.*

## 3. Multi-Horizon Forecasting (4-Day & 7-Day Horizons)

| Strategy | Horizon | R² | MAE (AQI) | MSE (AQI²) | RMSE (AQI) | MAPE (%) |
|---|---|---:|---:|---:|---:|---:|
| **Direct Multi-Horizon RF** | **4-Day Overall** ($h=1..4$) | 0.3846 | 9.2383 | 173.8484 | 13.1852 | 32.0346 |
| **Direct Multi-Horizon RF** | **7-Day Overall** ($h=1..7$) | 0.3476 | 9.6308 | 184.1422 | 13.5699 | 33.8001 |
| **Recursive Autoregressive RF** | **4-Day Overall** ($h=1..4$) | 0.3613 | 9.4372 | 182.1578 | 13.4966 | 32.2913 |
| **Recursive Autoregressive RF** | **7-Day Overall** ($h=1..7$) | 0.3100 | 9.8045 | 196.7842 | 14.0280 | 33.6319 |

### Per-Day Horizon Breakdown (Direct Multi-Horizon RF)
| Horizon Day | R² | MAE (AQI) | RMSE (AQI) | MAPE (%) |
|---:|---:|---:|---:|---:|
| Day +1 | 0.5438 | 7.6996 | 11.3518 | 25.2558 |
| Day +2 | 0.3627 | 9.5037 | 13.4170 | 33.5987 |
| Day +3 | 0.2986 | 9.8581 | 14.0759 | 34.4980 |
| Day +4 | 0.3331 | 9.8918 | 13.7253 | 34.7859 |
| Day +5 | 0.3004 | 10.0611 | 14.0581 | 35.8602 |
| Day +6 | 0.2980 | 10.1541 | 14.0601 | 36.0717 |
| Day +7 | 0.2956 | 10.2502 | 14.0841 | 36.5441 |
