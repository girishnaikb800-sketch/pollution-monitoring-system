# 3. Progress Towards Copyright / Patent Filing

## Project & IP Identification
- **Proposed Title:** *EcoPulse: A Hybrid IoT–Cloud–AI Architecture for Real-Time Environmental Pollution Monitoring and Multi-Horizon Air Quality Forecasting*
- **Applicant / Author:** Girish Naik B (USN: `1AY25MC017`)
- **Work Category:**
  - **Copyright:** Computer Software / Literary Work (Source Code & UI Design across Web, FastAPI Backend, ML Pipeline, and Android Kotlin App)
  - **Patent (Utility / System):** Real-Time Hybrid Edge–Open-API–Cloud Telemetry Fusion and Multi-Horizon AQI Forecasting System

---

## Core Novelty & Technical Differentiators
1. **Hybrid Multi-Source Telemetry Fusion:**
   Combines physical low-cost IoT sensor nodes (ESP32/ESP8266 measuring CO, CO₂, PM2.5, Temperature, Humidity) with live geospatial Open-Meteo atmospheric feeds into a unified serverless Neon PostgreSQL schema, eliminating single-point sensor blind spots.
2. **Dual-Model Multi-Horizon AQI Forecasting Engine:**
   Applies lag features, rolling windows, and cyclical calendar encodings over 5-year historical CAAQMS datasets (`historical_pollution_5years.csv` / `bengaluru_pollution_5years.xlsx`) using both **Random Forest Regressor** and **Linear Regression** to generate short-term (7-day) through long-term (1-year) AQI, PM2.5, PM10, and CO₂ forecasts with real-time RMSE/MAE/$R^2$ evaluation.
3. **Zero-Local-Storage Cloud-First Synchronization:**
   Unifies Web PWA (Vercel), Native Android APK (`com.ecopulse.app`), and Admin Command Center directly against Neon PostgreSQL Cloud with real-time device activation toggles (`ACTIVE` / `STANDBY`), automated alert thresholds, and instant CSV/Excel telemetry export.

---

## Filing Progress Checklist
| Stage | Deliverable / Action | Current Status |
|---|---|---|
| 1. System Implementation | Functional Web + Render API + Neon DB + Android APK | **Completed** |
| 2. Technical Documentation | Architecture diagram (`docs/architecture_workflow.png`), PSR1 Report & PPT | **Completed** |
| 3. Novelty & Prior Art Summary | Identified 3 core technical differentiators & system claims (this document) | **Completed** |
| 4. Source Code Packaging (Copyright) | First 10 & last 10 pages of source code PDF + NOC/Declaration for Form XIV (Copyright Office India) | **In Progress** |
| 5. Provisional Patent Draft (Optional) | Form 1, Form 2 (Provisional Specification with block diagram & claims) via IP India portal | **Ready for Draft Review** |
| 6. Submission & Diary Number | Fee payment & official Diary/Application Number generation | **Pending Submission** |

---

## Next Actionable Steps for Official Filing
- **For Software Copyright (India — copyright.gov.in):**
  1. Export the first 10 and last 10 pages of source code from `backend/server.py`, `backend/ml_predictor.py`, and `frontend/js/app.js` into a PDF.
  2. File **Form XIV** under *Literary / Dramatic / Musical / Artistic Work (Computer Software)* with Statement of Particulars and NOC from institution/co-authors if applicable.
- **For Patent Filing (India — ipindiaonline.gov.in):**
  1. Prepare **Form 2 (Provisional Specification)** using Section III & IV of `04_Draft_Research_Paper.md` and `docs/architecture_workflow.png` as Fig. 1.
  2. Submit **Form 1** + **Form 2** + **Form 3** + **Form 5** to obtain the official Application Number and priority date.
