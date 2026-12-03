# 2. Publicly Accessible GitHub Repository & Source Code

## Repository Details
- **GitHub Repository URL:** https://github.com/girishnaikb800-sketch/pollution-monitoring-system
- **Owner:** `girishnaikb800-sketch`
- **Default Branch:** `main`
- **Live Homepage Configured:** https://pollution-monitoring-system-fronten.vercel.app

---

## Source Code Structure
```text
environmental_pollution_system/
├── android_app/                # Native Kotlin Android App (com.ecopulse.app)
│   └── app/src/main/java/      # DashboardFragment, MapFragment, HistoryFragment, PredictionResultsFragment, etc.
├── backend/                    # FastAPI REST API + ML Prediction Engine (Deployed on Render)
│   ├── server.py               # 40+ REST endpoints, CORS, APK & CSV export routes
│   ├── database.py             # Direct Neon PostgreSQL cloud persistence
│   ├── ml_predictor.py         # Random Forest & Linear Regression AQI forecasting
│   ├── main.py                 # Uvicorn server entrypoint
│   ├── requirements.txt        # Python dependencies
│   ├── data/                   # 5-year historical dataset (historical_pollution_5years.csv)
│   └── models/                 # Trained .joblib model weights & metadata
├── frontend/                   # Responsive Web Dashboard (Deployed on Vercel)
│   ├── index.html              # Public Dashboard + Admin Panel UI
│   ├── css/styles.css          # Desktop & mobile responsive styling
│   ├── js/app.js               # Live API integration, Leaflet maps, Chart.js, Admin & Auth logic
│   ├── img/                    # UI assets & illustrations
│   ├── vercel.json             # Vercel static hosting configuration
│   └── EcoPulse_Pollution_Monitor.apk
├── iot_firmware/               # ESP32, ESP8266, and Raspberry Pi sensor firmware
│   ├── esp32_sensor_node/
│   ├── esp32_mqtt_node/
│   ├── esp8266_sensor_node/
│   └── raspberry_pi/
├── ml_pipeline/                # Model training & evaluation scripts + Bengaluru 5-year dataset
├── simulator/                  # Virtual IoT sensor telemetry simulator (sensor_node.py)
├── docs/                       # Project reports, review presentations, architecture diagram
└── review/                     # Review deliverables (Prototype, GitHub, IP/Patent, Research Paper)
```

---

## Quick Local Run Instructions
### Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt
python main.py
```
### Frontend
Serve `frontend/` via any static HTTP server (or open via FastAPI at `http://127.0.0.1:8000/`).
