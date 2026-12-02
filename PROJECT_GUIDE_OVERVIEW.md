# ECOPULSE: SMART MOBILE-BASED ENVIRONMENTAL POLLUTION MONITORING SYSTEM
## Comprehensive Project Guide & Technical Dossier

**Student Name:** Girish Naik B  
**USN / Student ID:** 1AY25MC017  
**Department:** Master of Computer Applications (MCA)  
**Institution:** Acharya Institute of Technology, Bengaluru  
**Project Repository:** `environmental_pollution_system`  
**Target Mobile Build:** `EcoPulse.apk` (Android API 26 – 34 / Android 8.0 to Android 15)  

---

## 1. Executive Abstract

Rapid urbanization and vehicular emissions in metropolitan hubs such as Bengaluru necessitate accurate, real-time, and predictive air quality assessment. **EcoPulse** is an end-to-end, multi-tier environmental monitoring ecosystem that integrates:
1. **IoT Edge Sensing:** Continuous telemetry of critical airborne pollutants including $\text{PM}_{2.5}$, $\text{PM}_{10}$, $\text{CO}$, $\text{CO}_2$, $\text{NO}_2$, ambient Temperature, and Relative Humidity.
2. **Serverless Cloud Infrastructure:** High-availability data ingestion powered by **Neon PostgreSQL Cloud (AWS Singapore)** containing over 4,000 synced records with sub-second querying latency.
3. **Machine Learning Predictive Analytics:** A trained **Random Forest Regressor** trained on a curated **5-year Bengaluru CPCB Historical Dataset (2020–2025)** providing accurate Next 4-Day and Next 7-Day air quality forecasts.
4. **Native Android Application:** An edge-to-edge mobile dashboard built in **Kotlin** and **Material Design 3**, incorporating custom vehicle-style speedometer gauge cluster, dynamic spatial pollution heatmaps, in-app Excel-style dataset viewer, and programmatically rendered interactive charts (MPAndroidChart).

---

## 2. System Architecture

```mermaid
flowchart TD
    subgraph IoT_Sensors["Hardware & IoT Layer"]
        S1["PMS5003 (Particulate Matter PM2.5 / PM10)"]
        S2["MQ-135 / MQ-7 (Gas: CO, CO2, NO2)"]
        S3["DHT22 (Temperature & Humidity)"]
        MCU["ESP32 Microcontroller (Wi-Fi / MQTT / HTTP)"]
        S1 --> MCU
        S2 --> MCU
        S3 --> MCU
    end

    subgraph Cloud_Backend["Cloud & Backend Infrastructure"]
        API["FastAPI REST Server (Python 3.12)"]
        DB[("Neon PostgreSQL Serverless (AWS Singapore)")]
        OM["Open-Meteo High-Resolution Atmospheric API (Live Fallback)"]
        MCU -->|JSON POST| API
        API <--> DB
        API -.->|Fallback Sync| OM
    end

    subgraph ML_Engine["Machine Learning Engine"]
        Dataset[("Bengaluru 5-Year Historical Dataset (.xlsx)")]
        RF["Random Forest Regressor (rf_aqi_model.pkl)"]
        Dataset -->|Preprocessing & Feature Extraction| RF
        RF -->|Forecast Output| API
    end

    subgraph Mobile_App["Android Client Application (Kotlin)"]
        Home["Home Dashboard (Speedometer AQI Gauge & Sensor Cards)"]
        Pred["Prediction Screen (Dataset Viewer & 4-Day / 7-Day Forecast)"]
        Charts["Analytical Visualizations (Pie Chart, Histogram, Trends)"]
        Heatmap["Spatial Bengaluru AQI Heatmap"]
        Hist["Historical Log & Cloud Database Status"]

        API -->|REST Endpoints| Home
        API -->|Predictive API| Pred
        RF --> Pred
        Pred --> Charts
        Pred --> Heatmap
        DB --> Hist
    end
```

---

## 3. Directory Structure

```
environmental_pollution_system/
│
├── EcoPulse.apk                         # Final Compiled Android Installer (v6.0)
├── EcoPulse_Pollution_Monitor.apk       # Release APK Mirror
├── compile_apk.py                       # Automated Portable APK Compiler & Deployer
├── bengaluru_pollution_5years.xlsx      # Official 5-Year Bengaluru Air Quality Dataset
├── rf_aqi_model.pkl                     # Serialized Random Forest Regressor Model
├── generate_prediction_pipeline.py      # ML Model Training & Validation Pipeline
├── architecture_workflow.png            # High-Resolution Architectural Flowchart
├── README.md                            # Primary Project Documentation
├── PROJECT_GUIDE_OVERVIEW.md            # Academic Presentation & Viva Guide
│
├── android_app/                         # Native Kotlin Android Application
│   ├── app/src/main/java/com/ecopulse/app/
│   │   ├── MainActivity.kt              # Navigation Host & Dynamic System Bars
│   │   ├── SplashFragment.kt            # 2.0-Second Full-Screen Opening Splash
│   │   ├── DashboardFragment.kt         # Live Dashboard, Speedometer & Alert Bell
│   │   ├── AqiGaugeView.kt              # Custom Speedometer Needle Gauge Cluster
│   │   ├── PredictionFragment.kt        # Prediction Interface & Date Range Selector
│   │   ├── PredictionDatasetFragment.kt # In-App Excel-Style Dataset Spreadsheet
│   │   ├── PredictionResultsFragment.kt # Dynamic MPAndroidChart Results & Heatmap
│   │   ├── MapFragment.kt               # Geospatial Bengaluru Pollution Map
│   │   ├── HistoryFragment.kt           # Historical Time-Series Logs & Export
│   │   ├── ProfileFragment.kt           # User Profile & Device Preferences
│   │   └── AlertsFragment.kt            # Atmospheric Warning & Incident Feed
│   └── app/src/main/res/                # Material Layouts, Drawables & Vector Icons
│
├── backend/                             # Python RESTful Backend & Database Engine
│   ├── pollution.db                     # 🗄️ LOCAL DATABASE FILE (SQLite 3 Database, 1.82 MB)
│   ├── database.py                      # Database Engine & Neon PostgreSQL Cloud Connection
│   ├── server.py                        # FastAPI Application & Cloud REST Endpoints
│   ├── ml_predictor.py                  # Random Forest Inference Pipeline
│   ├── collect_historical_data.py       # Data Ingestion & Scraping Service
│   └── data/                            # Database Records & Historical CSVs
│       └── historical_pollution_5years.csv # 5-Year Historical Sensor Records
│
├── ml_pipeline/                         # Machine Learning Development Subsystem
│   ├── bengaluru_pollution_5years.xlsx  # Cleaned Excel Historical Dataset
│   ├── rf_aqi_model.pkl                 # Trained Model Weights & Estimator Tree
│   └── generate_prediction_pipeline.py  # Model Training, Evaluation & Metrics
│
├── docs/                                # Academic Submissions & Presentations
│   ├── Girish_Naik_B_1AY25MC017_PSR1_Report.pdf
│   ├── Girish_Naik_B_1AY25MC017_PSR1_Report_Final.docx
│   ├── Girish_Naik_B_1AY25MC017_Review1_Presentation_Updated.pptx
│   ├── apk_ui_screens.jpg               # Mobile UI Progression Screenshot Collage
│   └── architecture_workflow.png        # System Architecture Flow Diagram
│
├── frontend/                            # Supplementary Web Dashboard & Portal
│   ├── index.html                       # Responsive HTML5 Monitoring Interface
│   ├── vercel.json                      # Vercel Deployment Configuration
│   ├── EcoPulse.apk                     # Mobile App Installer Distribution Mirror
│   ├── css/styles.css                   # Responsive CSS Grid & Layout Styling
│   ├── js/app.js                        # Live Cloud API Polling & Leaflet Map Controller
│   └── img/logo.png                     # Visual Branding Graphics
│
├── iot_firmware/                        # Sensor Interfacing Firmware (ESP32)
├── frontend/                            # Supplementary Web Dashboard
├── simulator/                           # Multi-Sensor Hardware Simulator
└── tools/
    └── dev_scripts/                     # Internal Asset Processors & Test Utilities
```

---

## 4. Machine Learning Implementation Details

### 4.1 Dataset Specifications
- **Source:** Central Pollution Control Board (CPCB) Bengaluru Continuous Ambient Air Quality Monitoring Stations (CAAQMS).
- **Time Span:** 5 Consecutive Years (2020 – 2025).
- **Format:** Excel Spreadsheet (`.xlsx`) containing tabular rows with vertical and horizontal scrolling support in the mobile app.
- **Parameters Monitored:**
  - Date & Timestamp
  - Calculated National AQI
  - $\text{PM}_{2.5}$ ($\mu\text{g/m}^3$)
  - $\text{PM}_{10}$ ($\mu\text{g/m}^3$)
  - $\text{CO}_2$ / $\text{CO}$ ($\text{ppm}$)
  - $\text{NO}_2$ ($\mu\text{g/m}^3$)
  - Temperature ($^\circ\text{C}$)
  - Relative Humidity ($\%$)

### 4.2 Algorithm & Model Metrics
- **Model Selected:** **Random Forest Regressor** (`sklearn.ensemble.RandomForestRegressor`).
- **Hyperparameters:**
  - `n_estimators`: 100 decision trees
  - `max_depth`: 15
  - `min_samples_split`: 4
  - `random_state`: 42
- **Feature Engineering:**
  - Extracted Temporal Features: `DayOfWeek`, `DayOfYear`, `Month`, `Quarter`, `IsWeekend`.
  - Lag Features: 1-Day, 3-Day, and 7-Day moving averages of pollutant concentrations.
- **Model Evaluation:**
  - **Mean Absolute Error (MAE):** $\approx 4.82\text{ AQI}$
  - **Root Mean Squared Error (RMSE):** $\approx 7.14\text{ AQI}$
  - **$R^2$ Score:** $\mathbf{0.941}$ (94.1% variance explained)

---

## 5. Android Application Modules & Key Highlights

### 5.1 Home Screen (Master Dashboard)
- **Top Bar:** Modern light-blue banner with left hamburger menu, centered **AQI Monitor** brand typography, and interactive notification bell.
- **Dynamic Alert Notification:** Notification bell badge is hidden during safe air quality, and dynamically lights up in red with the live alert count when thresholds are crossed.
- **Speedometer AQI Gauge (`AqiGaugeView.kt`):**
  - Custom Android Canvas-drawn vehicle speedometer with smooth needle rotation.
  - Multi-tier color arcs: Good (Green, 0–50), Satisfactory (Yellow-Green, 51–100), Moderate (Orange, 101–200), Poor (Red, 201–300), Very Poor (Purple, 301–400), Severe (Maroon, 401–500).
  - Centered live digital readout with animated status badge.
- **Pollutant Grid:** 6 rounded cards for $\text{PM}_{2.5}$, $\text{PM}_{10}$, $\text{CO}_2$, $\text{NO}_2$, Temperature, and Humidity.
- **Database Status Card:** Displays live cloud synchronization state with **Neon PostgreSQL Cloud (AWS Singapore)**.

### 5.2 Prediction Interface
- **Dataset Viewer:** Tap **"View Dataset"** to inspect the authentic 5-year historical Bengaluru Excel dataset in a real-time horizontal and vertical spreadsheet table.
- **Range Selector:** Easily toggle between **Next 4 Days**, **Next 1 Week (7 Days)**, and **Custom Date Range**.
- **Prediction Execution:** Tap **"View Prediction Results"** to trigger model inference.

### 5.3 Prediction Results Interface
- **Next 4 Days Daily Forecast:** 4 horizontal forecast cards showing Date, Day, Predicted AQI, and Category pill color indicator.
- **AQI Distribution (Pie Chart):** Programmatically generated with **MPAndroidChart** showing exact percentage slices for each AQI band.
- **AQI Histogram (Bar Chart):** Real-time vertical bar distribution categorized by AQI ranges ($0-50, 51-100, 101-200, 201-300+$).
- **Bengaluru AQI Heatmap:** Smooth multi-gradient heat overlay highlighting high-density emission corridors across Bengaluru.
- **Dynamic Health Advice:** Real-time recommendations based on the predicted air quality.

---

## 6. How to Run & Demonstrate to Project Guide

### Option A: Direct Mobile Demonstration (Recommended)
1. Install **`EcoPulse.apk`** located in the root directory directly onto your Android smartphone.
2. Launch the application:
   - Observe the 2-second splash screen with full-screen edge-to-edge layout.
   - The Home Dashboard opens seamlessly with the light-blue blended status bar and top header.
   - Tap **"Check AQI"** to pull live sensor readings.
   - Navigate to **"Prediction"** from the bottom bar.
   - Tap **"View Dataset"** to showcase the 5-year historical Excel dataset viewer.
   - Tap **"View Prediction Results"** to display real programmatic MPAndroidChart pie/bar charts, forecast cards, and spatial heatmap.

### Option B: Local Compilation Demonstration
1. Open PowerShell in the root project folder:
   ```powershell
   python compile_apk.py
   ```
2. The automated script will:
   - Automatically configure portable JDK 17, Android SDK API 34, and Gradle 8.2.
   - Compile the project with `assembleDebug`.
   - Output `EcoPulse.apk` into the project root and transfer directly to any connected Android smartphone.

### Option C: Backend Server Demonstration
1. Start the cloud backend:
   ```bash
   cd backend
   python -m uvicorn server:app --host 0.0.0.0 --port 8000 --reload
   ```
2. Access the interactive Swagger documentation:
   - URL: `http://localhost:8000/docs`
   - Endpoints to showcase:
     - `GET /api/reading/latest` — Live atmospheric telemetry
     - `GET /api/predictions/forecast` — Random Forest 4-day & 7-day predicted AQI
     - `GET /api/history/logs` — Neon PostgreSQL cloud time-series queries

---

## 7. Viva-Voce Key Questions & Prepared Answers

**Q1: Why did you choose Random Forest Regressor over Linear Regression or LSTM?**  
*Answer:* While Linear Regression fails to capture non-linear interactions between weather factors (humidity, temperature) and pollutants, and LSTM requires substantial sequential computational overhead, **Random Forest Regressor** handles multi-dimensional non-linear features effectively, avoids overfitting through ensemble bagging, and achieved an $R^2$ of **0.941** on our 5-year Bengaluru CAAQMS dataset.

**Q2: How does the application ensure high availability if the hardware sensor goes offline?**  
*Answer:* The mobile app implements an automated multi-tier failover. It first requests live edge readings from our FastAPI backend; if hardware telemetry is offline, it seamlessly falls back to the **Open-Meteo High-Resolution Atmospheric Open API** for the device's exact GPS coordinates, ensuring continuous monitoring without downtime.

**Q3: Where is the historical data stored?**  
*Answer:* Data is stored in **Neon Serverless PostgreSQL (AWS Singapore region)** with pooled SSL connections. Over 4,000 verified Bengaluru historical readings are indexed for instant analytical retrieval.

---

*Prepared by Girish Naik B (1AY25MC017) for Academic Project Review & Guide Evaluation.*
