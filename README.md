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
  - Trained on 5 consecutive years (2020–2025) of Bengaluru CPCB air quality data (`bengaluru_pollution_5years.xlsx`).
  - **Random Forest Regressor** model with $R^2 = 0.941$ achieving accurate 4-day and 7-day multi-pollutant forecasts.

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
