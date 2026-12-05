# Research Methodology — EcoPulse Environmental Pollution Monitoring System

## 1. Research Design & Data Provenance
EcoPulse integrates four distinct data modalities that must be clearly separated in academic reporting:
1. **Historical Baseline Dataset (`bengaluru_pollution_5years.xlsx`)**: 5,481 daily records spanning `2020-01-01` to `2024-12-31` (1,827 unique calendar days × 3 cities: Bengaluru, Davangere, Mysore), labeled `Open-Meteo Satellite / CPCB Station Baseline`.
2. **Real-Time Atmospheric Fallback (Open-Meteo API)**: Live hourly/current $\text{PM}_{2.5}$, $\text{PM}_{10}$, $\text{CO}$, $\text{NO}_2$, $\text{SO}_2$, $\text{O}_3$, temperature, and humidity fetched when hardware sensors are offline, converted to Indian CPCB NAQI via piecewise linear interpolation.
3. **IoT Edge Telemetry (ESP32 + PMS5003/MQ-135/DHT22)**: Real-time sensor payloads ingested via FastAPI (`POST /api/sensor`) and persisted to Neon PostgreSQL / SQLite.
4. **Simulated / Synthetic Telemetry (`simulator/`)**: Used exclusively for load testing and offline hardware emulation; excluded from ML training.

## 2. Data Preprocessing & Leakage Prevention
- **Chronological Sorting & Deduplication**: `generate_prediction_pipeline.py` sorts by `date` and drops duplicate dates (`drop_duplicates(subset=['date'])`), retaining 1,827 daily observations.
- **Lagged Feature Engineering**: To prevent target leakage, all autoregressive and exogenous predictors are strictly shifted by $k \ge 1$ days:
  - Calendar features: `month`, `day`, `day_of_week`, `day_of_year`
  - Autoregressive AQI lags: `aqi_lag1`, `aqi_lag2`, `aqi_lag3`, `aqi_lag7`
  - Rolling statistics (shifted by 1): `aqi_roll3`, `aqi_roll7`
  - Lagged pollutant/weather covariates: `pm25_lag1`, `pm10_lag1`, `co2_lag1`, `no2_lag1`, `temp_lag1`, `hum_lag1`
- **Window Trimming**: Dropping the first 7 rows required for lag-7 initialization yields `1,820` clean samples.
- **Chronological Train/Test Split**: `80%` training (`1,456` samples: `2020-01-08` to `2024-01-02`) and `20%` unseen future testing (`364` samples: `2024-01-03` to `2024-12-31`).

## 3. Mathematical Formulation of Random Forest Regression
Given training data $\mathcal{D} = \{(\mathbf{x}_i, y_i)\}_{i=1}^{N}$ with $\mathbf{x}_i \in \mathbb{R}^{16}$ and $y_i \in \mathbb{R}$ (daily AQI), a Random Forest constructs $B$ decision trees $\{T_b\}_{b=1}^{B}$ trained on bootstrap samples $\mathcal{D}_b$:
$$\hat{f}_{\text{RF}}(\mathbf{x}) = \frac{1}{B} \sum_{b=1}^{B} T_b(\mathbf{x})$$
Each internal node split $(j, s)$ minimizes the sum of squared residuals:
$$\min_{j, s} \left[ \sum_{\mathbf{x}_i \in R_1(j,s)} (y_i - \bar{y}_{R_1})^2 + \sum_{\mathbf{x}_i \in R_2(j,s)} (y_i - \bar{y}_{R_2})^2 \right]$$

## 4. Multi-Horizon Forecasting Methodology
Two genuine forecasting strategies were implemented and validated in `ml_pipeline/temporal_validation.py`:
1. **Direct Multi-Horizon Forecasting ($h \in \{1, \dots, 7\}$)**: Trains an independent Random Forest regressor $f_h$ for each horizon $h$ using only features observable at forecast origin $t_0$.
2. **Recursive Autoregressive Forecasting**: Iteratively applies the 1-step model `rf_aqi_model.pkl` for $h = 1 \dots 7$, feeding $\hat{y}_{t+k}$ back into AQI lags while holding exogenous covariates at $t_0$ persistence.
