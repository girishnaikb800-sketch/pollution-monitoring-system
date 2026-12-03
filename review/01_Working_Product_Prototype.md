# 1. Functional Working Product & Prototype — EcoPulse

## Live Deployed Prototype Links
- **Live Web Application (Vercel):** https://pollution-monitoring-system-fronten.vercel.app
- **Live Backend & AI API (Render):** https://pollution-monitoring-system-3svs.onrender.com
  - Neon DB Health Endpoint: https://pollution-monitoring-system-3svs.onrender.com/api/neon/status
  - Live API Docs (Swagger UI): https://pollution-monitoring-system-3svs.onrender.com/docs
- **Cloud Database:** Neon Serverless PostgreSQL (`neondb`, AWS Singapore)
- **Android Mobile Application (APK):** `frontend/EcoPulse_Pollution_Monitor.apk` (also downloadable directly from the live website; package `com.ecopulse.app`, `versionName "11.0"`, `minSdk 26`, `targetSdk 34`).

---

## Implemented Working Modules
1. **Real-Time Air Quality Dashboard (Web + Android APK):**
   - Displays live **AQI**, **PM2.5**, **PM10**, **CO₂**, **CO**, **NO₂**, **Temperature**, **Humidity**, and **Wind Speed**.
   - Integrates **Open-Meteo Air Quality & Weather APIs** alongside **IoT Sensor Nodes** (`ESP32-NODE-01`, `ESP32-NODE-02`) stored in **Neon PostgreSQL**.
   - Supports GPS-based location detection, city search, and real-time alert notifications.
2. **Interactive Pollution Map:**
   - Leaflet-based geospatial map with live AQI markers, city/town search, user GPS centering, and satellite layer toggle.
3. **AI/ML Future AQI Prediction Engine:**
   - Random Forest Regressor and Linear Regression models (`backend/ml_predictor.py`) trained on 5 years of historical pollution data (`backend/data/historical_pollution_5years.csv`).
   - Generates multi-horizon forecasts (**Next 7 Days**, **30 Days**, **3 Months**, **6 Months**, **1 Year**) with trend charts and category distribution.
4. **Historical Telemetry & Export:**
   - Filterable Neon Cloud telemetry log (search by location/category, filter by date) with CSV/Excel export (`/api/export/csv`).
5. **User Accounts & Admin Control Panel:**
   - User registration, login, Google sign-in support, and profile editing synced directly to Neon PostgreSQL (`user_accounts`, `user_profiles`).
   - Admin dashboard for managing users, monitoring IoT node status (`ACTIVE` / `STANDBY`), viewing Neon DB metrics, and retraining ML models.
