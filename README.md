# EcoPulse: Smart Mobile-Based Environmental Pollution Monitoring System

[![Platform](https://img.shields.io/badge/Platform-Android%20%7C%20IoT%20%7C%20FastAPI-brightgreen.svg)](https://developer.android.com)
[![Language](https://img.shields.io/badge/Language-Kotlin%20%7C%20Python%203.12-blue.svg)](https://kotlinlang.org)
[![Database](https://img.shields.io/badge/Database-Neon%20PostgreSQL%20Cloud-00E599.svg)](https://neon.tech)
[![ML Engine](https://img.shields.io/badge/ML%20Model-Random%20Forest%20Regressor-orange.svg)](https://scikit-learn.org)

**EcoPulse** is an advanced environmental pollution monitoring and predictive intelligence ecosystem designed to monitor, analyze, and forecast air quality across Bengaluru using real-time IoT hardware telemetry, cloud databases, machine learning models, and a native Android application.

---

## 📌 Key Highlights

- **📱 Native Android Application (Kotlin)**:
  - Custom vehicle-speedometer style AQI gauge (`AqiGaugeView`) with real-time needle sweep.
  - Multi-parameter live sensor cards ($\text{PM}_{2.5}$, $\text{PM}_{10}$, $\text{CO}_2$, $\text{NO}_2$, Temperature, Humidity).
  - Modern light-blue header with hamburger menu and dynamic alert notification bell.
  - In-app spreadsheet viewer for authentic 5-year historical Excel data.
  - Programmatically rendered interactive charts (MPAndroidChart Pie & Bar Charts).
  - High-resolution Bengaluru spatial pollution heatmap.

- **🤖 Machine Learning Prediction Engine**:
  - Trained on 5 consecutive years (2020–2024) of Bengaluru regional air quality baseline data (`bengaluru_pollution_5years.xlsx`, 5,481 records).
  - **Random Forest Regressor** evaluated on a strict chronological 20% unseen test split (`Test R² = 0.5158`, `MAE = 7.95`, `RMSE = 11.70`; `5-Fold TimeSeriesSplit R² = 0.6206`; Regularized RF `Test R² = 0.5575`).

- **☁️ Cloud & Backend Infrastructure**:
  - **FastAPI** REST backend server providing sub-second analytical and prediction endpoints.
  - **Neon Serverless PostgreSQL (AWS Singapore)** storing 4,000+ synchronized atmospheric records.
  - Automatic fallback to high-resolution Open-Meteo atmospheric APIs during sensor offline states.

---

## 📂 Project Structure

```
environmental_pollution_system/
├── EcoPulse.apk                         # Current Android App Installer (v6.0)
├── EcoPulse_Pollution_Monitor.apk       # Release APK Mirror
├── compile_apk.py                       # Automated Build & Compilation Script
├── bengaluru_pollution_5years.xlsx      # 5-Year Bengaluru CAAQMS Dataset
├── rf_aqi_model.pkl                     # Serialized Random Forest Model Weights
├── generate_prediction_pipeline.py      # ML Training and Evaluation Script
├── architecture_workflow.png            # System Architecture Diagram
├── PROJECT_GUIDE_OVERVIEW.md            # Detailed Project Guide & Viva Dossier
├── README.md                            # Main Repository Guide
│
├── 📂 android_app/                      # Native Android Mobile Application (Kotlin)
├── 📂 backend/                          # FastAPI Cloud Backend & Database Engine
│   ├── 🗄️ pollution.db                  # Local Database File (SQLite 3, 1.82 MB)
│   ├── 📄 database.py                   # Database Manager & Neon PostgreSQL Cloud Pooling
│   ├── 📄 server.py                     # REST API Endpoints
│   └── 📂 data/                         # Historical Database Records (CSV)
├── 📂 frontend/                         # Web Dashboard & Public Monitoring Portal
├── 📂 ml_pipeline/                      # ML Datasets, Models & Training Scripts
├── 📂 docs/                             # Academic Reports, Presentations & Guides
├── 📂 iot_firmware/                     # ESP32 Sensor Interfacing Firmware
├── 📂 simulator/                        # Virtual IoT Sensor Test Harness
└── 📂 tools/                            # Developer Scripts & Legacy Archives
```

---

## 🚀 Quick Start & Installation

### 1. Install Android App Directly
- Copy **`EcoPulse.apk`** to your Android device and install.
- The app automatically launches into the live pollution monitoring dashboard.

### 2. Recompile the APK
Run the automated portable build script from the project root:
```powershell
python compile_apk.py
```
*Note: Configures JDK 17, Android SDK API 34, and Gradle automatically without requiring manual Android Studio installation.*

### 3. Run Backend Server
```bash
cd backend
python -m uvicorn server:app --host 0.0.0.0 --port 8000 --reload
```
Interactive API documentation available at `http://localhost:8000/docs`.

---

## 👥 Student & Academic Details

- **Student:** Girish Naik B (1AY25MC017)
- **Degree:** Master of Computer Applications (MCA)
- **Institution:** Acharya Institute of Technology, Bengaluru
- **Detailed Viva & Project Dossier:** See [`PROJECT_GUIDE_OVERVIEW.md`](PROJECT_GUIDE_OVERVIEW.md)

---

## 🔬 Academic & Research Documentation

> Full reproducible scripts and raw evaluation artifacts are available in [`ml_pipeline/`](ml_pipeline/) and [`docs/research_results/`](docs/research_results/). Detailed reports are in [`docs/research_methodology.md`](docs/research_methodology.md), [`docs/experimental_results.md`](docs/experimental_results.md), [`docs/evaluation_report.md`](docs/evaluation_report.md), and [`docs/reproducibility_guide.md`](docs/reproducibility_guide.md).

### 1. Research Motivation
Urban air pollution in rapidly growing metropolitan regions such as Bengaluru poses severe respiratory and cardiovascular health risks. Sparse government monitoring stations fail to capture hyper-local pollutant variability, while low-cost IoT deployments often lack cloud persistence, automated atmospheric fallback, and reproducible multi-day forecasting.

### 2. Problem Statement
Design, implement, and rigorously validate an end-to-end mobile-first environmental monitoring and forecasting system that: (a) fuses IoT sensor telemetry with real-time atmospheric APIs, (b) stores synchronized readings in serverless cloud storage, and (c) evaluates genuine, leakage-free Machine Learning models for short-term (1-day, 4-day, and 7-day) AQI prediction.

### 3. Research Objectives
1. Audit and benchmark the 5-year historical dataset (`bengaluru_pollution_5years.xlsx`) and serialized `rf_aqi_model.pkl` using strict chronological validation.
2. Eliminate temporal data leakage and quantify overfitting between training and unseen future test sets.
3. Compare Random Forest Regression against Linear Regression, Decision Tree, and Gradient Boosting baselines under identical chronological splits.
4. Implement and validate direct and recursive multi-horizon forecasting for 4-day and 7-day horizons.

### 4. System Architecture
EcoPulse decouples sensing, cloud persistence, ML inference, and mobile presentation:
- **Edge / Telemetry Tier:** ESP32 microcontroller (`PMS5003`, `MQ-135`, `DHT22`) + Open-Meteo real-time atmospheric fallback (CPCB NAQI piecewise linear interpolation).
- **Cloud & API Tier:** FastAPI (`backend/server.py`) backed by Neon Serverless PostgreSQL and local SQLite (`pollution.db`).
- **ML & Validation Tier:** Scikit-learn pipeline (`ml_pipeline/evaluate_model.py`, `temporal_validation.py`, `comparative_models.py`).
- **Client Tier:** Native Kotlin Android APK (`EcoPulse_Pollution_Monitor.apk`) and responsive web portal (`frontend/`).

![System Architecture](architecture_workflow.png)

### 5. Dataset Description
| Attribute | Verified Value |
|---|---|
| **File** | `bengaluru_pollution_5years.xlsx` (unmodified) |
| **Total Records / Columns** | `5,481` rows × `19` columns |
| **Date Range** | `2020-01-01` to `2024-12-31` (1,827 unique calendar days) |
| **Cities Covered** | Bengaluru (`1,827`), Davangere (`1,827`), Mysore (`1,827`) |
| **Data Source Label** | `Open-Meteo Satellite / CPCB Station Baseline` |
| **Missing Values / Exact Duplicates** | `0` missing values, `0` exact duplicate rows |
| **Target (`aqi`) Distribution** | Min `15.0`, Mean `36.96`, Std `17.28`, Max `115.0` (17 IQR outliers) |
| **Category Breakdown** | Good: `4,314` (78.7%), Satisfactory: `1,166` (21.3%), Moderate: `1` (0.02%) |

*Data Modality Distinction:* Historical baseline records (`bengaluru_pollution_5years.xlsx`), real-time Open-Meteo API readings, live ESP32 IoT payloads, and `simulator/` test streams are strictly separated.

### 6. Data Preprocessing
- Chronological sorting by `date` and deduplication (`drop_duplicates(subset=['date'])`) yielding `1,827` daily observations.
- Strict $t-k$ ($k \ge 1$) lagged feature engineering to prevent target leakage: `aqi_lag1`, `aqi_lag2`, `aqi_lag3`, `aqi_lag7`, `aqi_roll3`, `aqi_roll7`, `pm25_lag1`, `pm10_lag1`, `co2_lag1`, `no2_lag1`, `temp_lag1`, `hum_lag1`, plus calendar features (`month`, `day`, `day_of_week`, `day_of_year`).
- Dropping initial 7 lag-initialization rows yields `1,820` clean samples.

### 7. Machine Learning Methodology
- **Chronological Split:** First 80% (`1,456` samples: `2020-01-08` to `2024-01-02`) for training; final 20% (`364` samples: `2024-01-03` to `2024-12-31`) for unseen future testing.
- **Cross-Validation:** 5-fold expanding-window `TimeSeriesSplit`.
- **Target:** Daily composite AQI (distinct from individual pollutant concentration prediction).

### 8. Mathematical Formulation of Random Forest Regression
For $B$ bootstrap-aggregated regression trees $\{T_b\}_{b=1}^{B}$ trained on $\mathcal{D} = \{(\mathbf{x}_i, y_i)\}_{i=1}^N$:

$$\hat{y}(\mathbf{x}) = \frac{1}{B} \sum_{b=1}^{B} T_b(\mathbf{x})$$

At each node, feature $j$ and threshold $s$ are chosen to minimize squared-error impurity:

$$\mathcal{L}(j, s) = \sum_{\mathbf{x}_i \in R_1(j,s)} (y_i - \bar{y}_{R_1})^2 + \sum_{\mathbf{x}_i \in R_2(j,s)} (y_i - \bar{y}_{R_2})^2$$

### 9. Experimental Setup
- **Hardware / Runtime:** Python 3.12, Scikit-learn `1.7.2`, Pandas, NumPy, Matplotlib `3.10.6`, Seaborn `0.13.2`.
- **Existing Model (`rf_aqi_model.pkl`):** `RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42)` with 16 lagged/calendar features.

### 10. Evaluation Metrics
- **Coefficient of Determination ($R^2$):** $1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$
- **MAE:** $\frac{1}{n}\sum |y_i - \hat{y}_i|$
- **MSE:** $\frac{1}{n}\sum (y_i - \hat{y}_i)^2$
- **RMSE:** $\sqrt{\text{MSE}}$
- **MAPE:** $\frac{100\%}{n}\sum \left|\frac{y_i - \hat{y}_i}{y_i}\right|$ (valid since $\min(y_i) = 15 > 0$)
- **Explained Variance:** $1 - \frac{\text{Var}(y - \hat{y})}{\text{Var}(y)}$

### 11. Model Performance Results (`rf_aqi_model.pkl`)
| Evaluation Scope | R² | MAE | MSE | RMSE | MAPE (%) | Explained Variance |
|---|---:|---:|---:|---:|---:|---:|
| **Training Set** ($n=1,456$) | 0.9503 | 2.8501 | 14.3046 | 3.7821 | 8.2008 | 0.9503 |
| **Chronological Test Set** ($n=364$) | **0.5158** | **7.9507** | **136.7790** | **11.6953** | **26.6120** | **0.5226** |
| **5-Fold TimeSeriesSplit CV** | 0.6206 ± 0.0744 | 7.3710 | — | 9.9803 | — | — |

- **Residual & Tolerance Analysis:** Mean residual = `-1.3885` (std = `11.6125`); `50.00%` of test predictions fall within `±5 AQI`, `70.05%` within `±10 AQI`, and `82.69%` within `±15 AQI`.
- **Top Features:** `pm10_lag1` (`27.12%`), `pm25_lag1` (`27.00%`), `aqi_lag1` (`17.78%`), `no2_lag1` (`3.34%`), `aqi_lag3` (`3.17%`).

### 12. Comparative Model Analysis
| Model | Train R² | Test R² | Test MAE | Test MSE | Test RMSE | 5-Fold TS-CV R² |
|---|---:|---:|---:|---:|---:|---:|
| **Random Forest (Regularized: n=200, d=6)** | 0.8113 | **0.5575** | **7.5950** | **124.9995** | **11.1803** | **0.6307** |
| **Gradient Boosting (n=100, d=4, lr=0.05)** | 0.8559 | 0.5230 | 7.7703 | 134.7530 | 11.6083 | 0.6112 |
| **Random Forest (Existing: n=100, d=12)** | 0.9503 | 0.5158 | 7.9507 | 136.7790 | 11.6953 | 0.6206 |
| **Linear Regression** | 0.7246 | 0.4579 | 8.8141 | 153.1384 | 12.3749 | -0.5520 |
| **Decision Tree (max_depth=8)** | 0.8507 | 0.3569 | 9.1863 | 181.6771 | 13.4788 | 0.4311 |

### 13. Temporal Validation
Chronological 80/20 splitting and 5-fold `TimeSeriesSplit` confirm that unregularized `max_depth=12` overfits (`Train R² = 0.9503` vs `Test R² = 0.5158`), whereas constraining depth to `max_depth=6, min_samples_leaf=5` improves generalization to `Test R² = 0.5575`.

### 14. 4-Day and 7-Day Prediction Results
| Forecasting Strategy | Horizon | R² | MAE (AQI) | MSE (AQI²) | RMSE (AQI) | MAPE (%) |
|---|---|---:|---:|---:|---:|---:|
| **Direct Multi-Horizon RF** | **4-Day Overall** ($h=1..4$) | **0.3846** | **9.2383** | **173.8484** | **13.1852** | **32.0346** |
| **Direct Multi-Horizon RF** | **7-Day Overall** ($h=1..7$) | **0.3476** | **9.6308** | **184.1422** | **13.5699** | **33.8001** |
| **Recursive Autoregressive RF** | **4-Day Overall** ($h=1..4$) | 0.3613 | 9.4372 | 182.1578 | 13.4966 | 32.2913 |
| **Recursive Autoregressive RF** | **7-Day Overall** ($h=1..7$) | 0.3100 | 9.8045 | 196.7842 | 14.0280 | 33.6319 |

### 15. Research Visualizations
| | |
|---|---|
| ![Actual vs Predicted](docs/research_figures/01_actual_vs_predicted_aqi.png) | ![Residual Distribution](docs/research_figures/02_residual_distribution.png) |
| ![Residuals vs Predicted](docs/research_figures/03_residuals_vs_predicted.png) | ![Feature Importance](docs/research_figures/04_feature_importance.png) |
| ![Comparative Metrics](docs/research_figures/05_comparative_metrics.png) | ![Train vs Test](docs/research_figures/06_train_vs_test_performance.png) |
| ![Historical Trends](docs/research_figures/07_historical_aqi_trends.png) | ![4-Day Forecast](docs/research_figures/08_4day_aqi_forecast.png) |
| ![7-Day Forecast](docs/research_figures/09_7day_aqi_forecast.png) | ![Error Analysis](docs/research_figures/10_prediction_error_analysis.png) |

### 16. Limitations
1. **Narrow AQI Range:** Historical dataset covers `AQI 15–115` (no Severe/Poor episodes), limiting extreme-event generalization.
2. **Multi-Day Horizon Decay:** Without future meteorological forecasts (wind speed, rainfall, boundary-layer height) as inputs, $R^2$ drops from `0.5438` (Day +1) to `0.2956` (Day +7).
3. **Legacy Pipeline Artifacts:** `backend/ml_predictor.py` contains unshifted `rolling_7_aqi` leakage and hardcoded range outputs in `predict_future()`, and `generate_prediction_pipeline.py` uses `master_targets` for Android asset JSON export (documented in [`docs/evaluation_report.md`](docs/evaluation_report.md)).

### 17. Future Research Directions
- Integrate forecasted meteorological covariates (wind, precipitation, pressure) from Open-Meteo Forecast API for multi-horizon models.
- Deploy regularized multi-horizon RF or sequence models (LSTM / Temporal Fusion Transformer) trained on multi-city high-pollution episodes.
- Add automated concept-drift monitoring on live Neon PostgreSQL telemetry.

### 18. Reproducibility Instructions
```bash
python ml_pipeline/evaluate_model.py
python ml_pipeline/temporal_validation.py
python ml_pipeline/comparative_models.py
python ml_pipeline/generate_research_figures.py
```
See [`docs/reproducibility_guide.md`](docs/reproducibility_guide.md) for full details.

### 19. References and Data Sources
1. Central Pollution Control Board (CPCB), *National Air Quality Index (NAQI) Standards*, Government of India.
2. Open-Meteo Air Quality & Weather APIs (`air-quality-api.open-meteo.com`, `api.open-meteo.com`).
3. Breiman, L. (2001). *Random Forests*. Machine Learning, 45(1), 5–32.
4. Pedregosa et al. (2011). *Scikit-learn: Machine Learning in Python*. JMLR, 12, 2825–2830.
