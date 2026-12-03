# EcoPulse: A Hybrid IoT–Cloud–AI System for Real-Time Environmental Pollution Monitoring and Multi-Horizon Air Quality Forecasting

**Author:** Girish Naik B (`1AY25MC017`)  
**Repository:** https://github.com/girishnaikb800-sketch/pollution-monitoring-system  

---

## Abstract
Urban air pollution poses severe public health risks, yet existing monitoring infrastructures rely either on sparse, high-cost government stations or isolated low-cost sensors lacking predictive intelligence and cross-platform accessibility. This paper presents **EcoPulse**, an end-to-end hybrid IoT–Cloud–AI environmental monitoring and forecasting system. EcoPulse integrates ESP32/ESP8266 and Raspberry Pi sensor nodes (measuring CO, CO₂, PM2.5, temperature, and humidity) with live Open-Meteo atmospheric APIs, persisting telemetry directly to a serverless **Neon PostgreSQL** cloud database via a **FastAPI** backend deployed on **Render**. A machine learning pipeline built with **Random Forest Regression** and **Linear Regression** processes five years of historical Bengaluru air quality records using lag, rolling-window, and cyclical calendar features to forecast AQI across horizons ranging from 7 days to 1 year. The platform is delivered simultaneously through a responsive **Vercel** web dashboard (including an Admin control center and Leaflet geospatial mapping) and a native **Kotlin Android application** (`com.ecopulse.app`), enabling real-time alerts, cloud-synchronized user profiles, and one-click telemetry export.

**Keywords:** Air Quality Index (AQI), Internet of Things (IoT), Random Forest Regression, FastAPI, Neon PostgreSQL, Real-Time Environmental Monitoring, Predictive Analytics.

---

## I. Introduction
Air quality degradation in rapidly urbanizing regions such as Bengaluru requires continuous, localized monitoring and proactive forecasting. Traditional Continuous Ambient Air Quality Monitoring Stations (CAAQMS) provide accurate measurements but suffer from high deployment costs and limited spatial granularity. Conversely, standalone low-cost microcontroller nodes often lack cloud synchronization, historical analytics, and actionable early-warning interfaces for citizens and administrators.

To address these limitations, this work designs and implements **EcoPulse**, a unified platform combining:
1. **Edge IoT Sensing & Open-API Fusion:** Microcontroller firmware (`esp32_sensor_node`, `esp32_mqtt_node`, `esp8266_sensor_node`, `pi_sensor_node`) paired with Open-Meteo atmospheric data.
2. **Serverless Cloud Persistence:** Direct cloud storage in Neon PostgreSQL (`readings`, `iot_devices`, `user_accounts`, `user_profiles`) with zero reliance on local machine storage.
3. **AI-Driven Forecasting:** Automated training and inference using Random Forest and Linear Regression models.
4. **Cross-Platform Delivery:** A mobile-responsive web application and native Android APK sharing live backend APIs.

---

## II. Related Work
Prior air quality monitoring systems typically fall into two categories: (a) hardware-centric Arduino/ESP32 prototypes that push raw sensor values to basic dashboards such as ThingSpeak without predictive modeling, and (b) offline machine learning studies that evaluate regression or neural models on static CSV datasets without real-time sensor ingestion or user-facing mobile interfaces. EcoPulse bridges both domains by embedding a trained scikit-learn forecasting pipeline directly inside a production FastAPI service connected to live IoT telemetry and public/admin client applications.

---

## III. System Architecture
The EcoPulse architecture consists of four decoupled layers:

1. **Perception & Data Acquisition Layer (`iot_firmware/`, `simulator/`):**
   - Microcontroller nodes sample particulate matter (`PM2.5`), carbon monoxide (`CO`), carbon dioxide (`CO₂`), temperature (`temp`), and relative humidity (`hum`) along with GPS coordinates (`latitude`, `longitude`).
   - A Python sensor simulator (`simulator/sensor_node.py`) supports reproducible testing and continuous telemetry generation.
2. **Backend & Cloud Persistence Layer (`backend/`):**
   - Implemented in Python using **FastAPI** (`server.py`, `main.py`) and hosted on **Render**.
   - Exposes REST endpoints for sensor ingestion (`/api/reading`, `/api/device/reading`), history (`/api/reading/history`), geospatial markers (`/api/reading/map`), device toggling (`/api/device/toggle_active`), authentication/profiles (`/api/auth/*`, `/api/profile/*`), predictions (`/api/prediction/*`), and CSV export (`/api/export/csv`).
   - Persists all records directly in **Neon Serverless PostgreSQL** (`database.py`) over SSL.
3. **AI/ML Analytics Layer (`backend/ml_predictor.py`, `ml_pipeline/`):**
   - Loads five years of historical air quality records (`historical_pollution_5years.csv` / `bengaluru_pollution_5years.xlsx`).
   - Computes engineered temporal, lag, rolling, and weather features and persists serialized models (`pollution_rf_model.joblib`, `pollution_lr_model.joblib`, `model_metadata.joblib`).
4. **Presentation Layer (`frontend/`, `android_app/`):**
   - **Web Client (Vercel):** Responsive HTML5/CSS3/JavaScript SPA featuring Live AQI gauges, Leaflet interactive maps, Chart.js trend visualizations, Admin Dashboard, and direct APK distribution.
   - **Mobile Client (`com.ecopulse.app`):** Native Kotlin Android application with fragment-based navigation (`DashboardFragment`, `MapFragment`, `PredictionResultsFragment`, `HistoryFragment`), Neon/API sync, and push/in-app AQI alerts.

---

## IV. Machine Learning Prediction Methodology
To forecast future pollution trends across multiple horizons (**7 Days**, **30 Days**, **3 Months**, **6 Months**, and **1 Year**), `ml_predictor.py` applies a structured supervised learning pipeline:

1. **Feature Engineering (`engineer_features`):**
   - **Calendar & Cyclical Features:** Year, month, day, day of week, day of year, and cyclical encodings to capture seasonal pollution spikes.
   - **Lag & Rolling Statistics:** Historical AQI and pollutant lag features and rolling-window averages to capture short-term autocorrelation.
   - **Meteorological Context:** Temperature and humidity correlation with particulate dispersion.
2. **Model Training & Evaluation:**
   - **Random Forest Regressor:** Captures non-linear interactions between meteorological factors, seasonal cycles, and pollutant concentrations.
   - **Linear Regression:** Provides a baseline trend estimator for comparative evaluation.
   - Models are evaluated on train/test splits using **RMSE** (Root Mean Squared Error), **MAE** (Mean Absolute Error), and **$R^2$** (Coefficient of Determination), and can be retrained on demand via `/api/prediction/retrain`.
3. **AQI Categorization:**
   - Predicted AQI values are mapped to standard health categories: *Good* ($\le 50$), *Satisfactory* ($\le 100$), *Moderate* ($\le 200$), *Poor* ($\le 300$), *Very Poor* ($\le 400$), and *Severe* ($> 400$).

---

## V. Implementation & Deployment Results
The complete system is deployed and operational in a split cloud configuration:
- **Backend API (Render):** `https://pollution-monitoring-system-3svs.onrender.com` connected to Neon PostgreSQL Cloud (`ep-soft-brook-b30hvtau-pooler.c-4.ap-southeast-1.aws.neon.tech`), serving over 4,300 stored telemetry readings and active IoT device states with ~103 ms query latency.
- **Web Frontend (Vercel):** `https://pollution-monitoring-system-fronten.vercel.app` delivering HTTP `200` across all pages and assets, responsive across desktop and mobile viewports (`375px`+), with Leaflet mapping, Chart.js analytics, and direct Android APK download.
- **Android APK:** Compiled (`versionName "11.0"`, `minSdk 26`, `targetSdk 34`) and bundled with the web release for mobile installation.

---

## VI. Conclusion & Future Scope
EcoPulse demonstrates that low-cost IoT sensing, serverless cloud databases, and ensemble machine learning can be unified into an accessible, production-deployed environmental monitoring platform. Future extensions include integrating MQTT broker auto-discovery for larger multi-city sensor meshes, adding LSTM/Transformer time-series models for hourly forecasting, and automated anomaly detection for sensor calibration drift.

---

## References
1. Central Pollution Control Board (CPCB), *National Air Quality Index (NAQI) Standards & Guidelines*, Ministry of Environment, Forest and Climate Change, Government of India.
2. Breiman, L., *Random Forests*, Machine Learning, vol. 45, no. 1, pp. 5–32, 2001.
3. FastAPI Documentation, *Modern, High-Performance Web Framework for Building APIs with Python*, https://fastapi.tiangolo.com/.
4. Open-Meteo, *Open-Source Weather and Air Quality API*, https://open-meteo.com/.
5. Neon Serverless Postgres, *Serverless PostgreSQL Architecture*, https://neon.tech/.
