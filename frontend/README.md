# EcoPulse Web Frontend

The **EcoPulse Web Dashboard** provides real-time ambient air quality visualization and historical pollution telemetry in a browser.

---

## 📌 Architecture & Features

- **Responsive Web Dashboard**: Built with modern HTML5, CSS3 (Flexbox/Grid), and vanilla JavaScript.
- **Interactive AQI Gauge Cluster**: Real-time gauge dials indicating current air quality levels and status categories.
- **Dynamic Leaflet.js Geospatial Map**: City-wide sensor markers and spatial air quality heatmaps across Bengaluru.
- **Live Cloud Telemetry**: Directly queries the FastAPI cloud backend (`/api/reading/latest`) with automatic polling every 15 seconds.
- **Direct APK Distribution**: Hosts direct download links for the native Android application (`EcoPulse.apk`).
- **Cloud Deployment Ready**: Preconfigured with `vercel.json` for one-click deployment on Vercel / Netlify.

---

## 📂 Directory Structure

```
frontend/
├── index.html           # Main Web Dashboard Interface
├── vercel.json          # Vercel Deployment Configuration
├── favicon.ico          # Browser Tab Icon
├── favicon.png          # High-Res Icon
├── EcoPulse.apk         # Native Android APK Package
├── css/
│   └── styles.css       # Responsive Layout & Component Styling
├── js/
│   └── app.js           # Live API Fetching & UI Controller
└── img/
    └── logo.png         # EcoPulse Brand Graphics
```

---

## 🚀 Running Locally

Open `index.html` directly in any web browser, or serve using Python's built-in HTTP server:
```bash
python -m http.server 3000
```
Then navigate to `http://localhost:3000`.
