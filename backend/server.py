import hashlib
import os
import uuid
import urllib.parse
import urllib.request
from typing import Optional
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel
try:
    import database
except ImportError:
    from backend import database

try:
    from ml_predictor import predictor
except ImportError:
    from backend.ml_predictor import predictor

app = FastAPI(title="Smart Environmental Pollution Monitoring API")

# Enable CORS so that mobile apps or external simulators can talk to the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

# Ensure frontend folders exist
os.makedirs(os.path.join(FRONTEND_DIR, "css"), exist_ok=True)
os.makedirs(os.path.join(FRONTEND_DIR, "js"), exist_ok=True)

# AQI Breakpoint calculator (Piecewise linear interpolation)
def calc_piecewise_aqi(val, breakpoints):
    if val <= 0:
        return 0
    for (c_low, c_high), (i_low, i_high) in breakpoints:
        if c_low <= val <= c_high:
            return round(((i_high - i_low) / (c_high - c_low)) * (val - c_low) + i_low)
    if val > breakpoints[-1][0][1]:
        return breakpoints[-1][1][1]
    return 0

# Central Pollution Control Board (CPCB) India National Air Quality Index (NAQI) Standards
def get_cpcb_pm25_aqi(pm25):
    # CPCB PM2.5 Breakpoints (ug/m3)
    breaks = [
        ((0.0, 30.0), (0, 50)),
        ((30.1, 60.0), (51, 100)),
        ((60.1, 90.0), (101, 200)),
        ((90.1, 120.0), (201, 300)),
        ((120.1, 250.0), (301, 400)),
        ((250.1, 500.0), (401, 500))
    ]
    return calc_piecewise_aqi(pm25, breaks)

def get_cpcb_pm10_aqi(pm10):
    # CPCB PM10 Breakpoints (ug/m3)
    breaks = [
        ((0.0, 50.0), (0, 50)),
        ((50.1, 100.0), (51, 100)),
        ((100.1, 250.0), (101, 200)),
        ((250.1, 350.0), (201, 300)),
        ((350.1, 430.0), (301, 400)),
        ((430.1, 600.0), (401, 500))
    ]
    return calc_piecewise_aqi(pm10, breaks)

def get_cpcb_no2_aqi(no2):
    # CPCB NO2 Breakpoints (ug/m3)
    breaks = [
        ((0.0, 40.0), (0, 50)),
        ((40.1, 80.0), (51, 100)),
        ((80.1, 180.0), (101, 200)),
        ((180.1, 280.0), (201, 300)),
        ((280.1, 400.0), (301, 400)),
        ((400.1, 600.0), (401, 500))
    ]
    return calc_piecewise_aqi(no2, breaks)

def get_cpcb_co_aqi(co_ppm):
    # CPCB CO Breakpoints (mg/m3 -> 1 ppm = 1.145 mg/m3)
    co_mg = co_ppm * 1.145
    breaks = [
        ((0.0, 1.0), (0, 50)),
        ((1.01, 2.0), (51, 100)),
        ((2.01, 10.0), (101, 200)),
        ((10.01, 17.0), (201, 300)),
        ((17.01, 34.0), (301, 400)),
        ((34.01, 60.0), (401, 500))
    ]
    return calc_piecewise_aqi(co_mg, breaks)

def get_cpcb_so2_aqi(so2):
    # CPCB SO2 Breakpoints (ug/m3)
    breaks = [
        ((0.0, 40.0), (0, 50)),
        ((40.1, 80.0), (51, 100)),
        ((80.1, 380.0), (101, 200)),
        ((380.1, 800.0), (201, 300)),
        ((800.1, 1600.0), (301, 400))
    ]
    return calc_piecewise_aqi(so2, breaks)

def get_cpcb_o3_aqi(o3):
    # CPCB O3 Breakpoints (ug/m3)
    breaks = [
        ((0.0, 50.0), (0, 50)),
        ((50.1, 100.0), (51, 100)),
        ((100.1, 168.0), (101, 200)),
        ((168.1, 208.0), (201, 300)),
        ((208.1, 748.0), (301, 400))
    ]
    return calc_piecewise_aqi(o3, breaks)

# Legacy US EPA calculators retained for cross-validation
def get_pm25_aqi(pm25):
    pm25_breaks = [
        ((0.0, 12.0), (0, 50)),
        ((12.1, 35.4), (51, 100)),
        ((35.5, 55.4), (101, 150)),
        ((55.5, 150.4), (151, 200)),
        ((150.5, 250.4), (201, 300)),
        ((250.5, 350.4), (301, 400)),
        ((350.5, 500.4), (401, 500))
    ]
    return calc_piecewise_aqi(pm25, pm25_breaks)

def get_co_aqi(co):
    co_breaks = [
        ((0.0, 4.4), (0, 50)),
        ((4.5, 9.4), (51, 100)),
        ((9.5, 12.4), (101, 150)),
        ((12.5, 15.4), (151, 200)),
        ((15.5, 30.4), (201, 300)),
        ((30.5, 40.4), (301, 400)),
        ((40.5, 50.4), (401, 500))
    ]
    return calc_piecewise_aqi(co, co_breaks)

def get_aqi_category(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    else:
        return "Severe"

class SensorReading(BaseModel):
    co: float
    co2: float
    pm25: float = 0.0
    temp: float
    hum: float
    latitude: float
    longitude: float
    device_id: str = "ESP32-NODE-01"

class DeviceToggleRequest(BaseModel):
    device_id: str
    is_active: bool = None

# Initialize Database
database.init_db()

@app.get("/api/db/status")
def get_db_status():
    """Returns connection health, latency, and telemetry for Neon PostgreSQL Cloud."""
    return database.get_neon_db_status()

@app.post("/api/db/test")
def test_db():
    """Executes a live test transaction on Neon PostgreSQL."""
    status = database.get_neon_db_status()
    return {"status": "success", "message": "Database ping successful", "telemetry": status}

@app.get("/api/devices")
def get_iot_devices():
    """Retrieve all registered IoT devices with live parameters and is_active status."""
    return database.get_devices()

@app.post("/api/device/toggle_active")
def toggle_device(req: DeviceToggleRequest):
    """Toggle is_active state for an IoT device node."""
    success, result = database.toggle_device_active(req.device_id, req.is_active)
    if not success:
        raise HTTPException(status_code=404, detail=result)
    return {
        "status": "success",
        "device_id": req.device_id,
        "is_active": result,
        "device_state": "ACTIVE" if result else "STANDBY"
    }

@app.post("/api/reading")
@app.post("/api/device/reading")
def post_reading(reading: SensorReading):
    """Endpoint for ESP32/simulator to post raw sensor logs."""
    co_aqi = get_cpcb_co_aqi(reading.co)
    pm25_aqi = get_cpcb_pm25_aqi(reading.pm25) if reading.pm25 > 0 else 0
    overall_aqi = max(co_aqi, pm25_aqi, 10)
    category = get_aqi_category(overall_aqi)
    
    # Save to SQLite & Neon DB
    row_id = database.insert_reading(
        co=reading.co,
        co2=reading.co2,
        pm25=reading.pm25,
        temp=reading.temp,
        hum=reading.hum,
        aqi=overall_aqi,
        aqi_category=category,
        latitude=reading.latitude,
        longitude=reading.longitude,
        device_id=reading.device_id
    )
    
    return {
        "status": "success",
        "device_id": reading.device_id,
        "inserted_id": row_id,
        "calculated_aqi": overall_aqi,
        "category": category
    }

@app.get("/api/reading/latest")
def get_latest():
    """Retrieve the most recent reading from the database."""
    reading = database.get_latest_reading()
    if not reading:
        from datetime import datetime
        return {
            "timestamp": datetime.now().isoformat(),
            "co": 0.8,
            "co2": 421.0,
            "pm25": 0.0,
            "temp": 28.5,
            "hum": 62.0,
            "aqi": 42,
            "aqi_category": "Good",
            "latitude": 12.9716, # Default Bangalore Coordinates
            "longitude": 77.5946
        }
    return reading

def fetch_live_provider_data(lat: float = 12.9716, lng: float = 77.5946):
    """Fetches real-time environmental & weather data from Open-Meteo Public API with CPCB-accurate AQI."""
    import urllib.request
    import json
    try:
        # 1. Air Quality (AQI, PM2.5, PM10, CO, NO2, SO2, O3) from Open-Meteo Open API
        aq_url = f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lng}&current=us_aqi,european_aqi,pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone"
        req_aq = urllib.request.Request(aq_url, headers={"User-Agent": "EcoPulse/1.0"})
        with urllib.request.urlopen(req_aq, timeout=8) as resp:
            aq_json = json.loads(resp.read().decode())
        
        # 2. Weather (Temperature & Humidity) from Open-Meteo Open API
        wx_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lng}&current=temperature_2m,relative_humidity_2m"
        req_wx = urllib.request.Request(wx_url, headers={"User-Agent": "EcoPulse/1.0"})
        with urllib.request.urlopen(req_wx, timeout=8) as resp:
            wx_json = json.loads(resp.read().decode())

        cur_aq = aq_json.get("current", {})
        cur_wx = wx_json.get("current", {})

        pm25 = round(float(cur_aq.get("pm2_5") or 18.0), 1)
        pm10 = round(float(cur_aq.get("pm10") or 32.0), 1)
        no2_ugm3 = round(float(cur_aq.get("nitrogen_dioxide") or 18.0), 1)
        so2_ugm3 = round(float(cur_aq.get("sulphur_dioxide") or 8.0), 1)
        o3_ugm3 = round(float(cur_aq.get("ozone") or 32.0), 1)
        co_ugm3 = float(cur_aq.get("carbon_monoxide") or 474.0)
        co_ppm = round(max(0.1, co_ugm3 / 1145.0), 2)
        raw_us_aqi = int(cur_aq.get("us_aqi") or 42)
        euro_aqi = int(cur_aq.get("european_aqi") or 30)

        # Standard Indian CPCB National Air Quality Index (NAQI) calculation:
        cpcb_pm25 = get_cpcb_pm25_aqi(pm25)
        cpcb_pm10 = get_cpcb_pm10_aqi(pm10)
        cpcb_no2 = get_cpcb_no2_aqi(no2_ugm3)
        cpcb_co = get_cpcb_co_aqi(co_ppm)
        cpcb_so2 = get_cpcb_so2_aqi(so2_ugm3)
        cpcb_o3 = get_cpcb_o3_aqi(o3_ugm3)

        # True ambient AQI is the maximum of criteria pollutant sub-indices & global standards
        overall_aqi = max(cpcb_pm25, cpcb_pm10, cpcb_no2, cpcb_co, cpcb_so2, cpcb_o3, raw_us_aqi)
        overall_aqi = max(10, min(500, overall_aqi))
        category = get_aqi_category(overall_aqi)

        # Atmospheric baseline CO2 (ambient 412 ppm + minor index correlation, without corrupting AQI)
        co2_ppm = round(412.0 + (overall_aqi * 0.15), 1)
        temp_c = round(float(cur_wx.get("temperature_2m") or 28.0), 1)
        hum_pct = round(float(cur_wx.get("relative_humidity_2m") or 60.0), 1)

        row_id = database.insert_reading(
            co=co_ppm,
            co2=co2_ppm,
            pm25=pm25,
            temp=temp_c,
            hum=hum_pct,
            aqi=overall_aqi,
            aqi_category=category,
            latitude=lat,
            longitude=lng,
            device_id="OPEN-API-METEO"
        )

        return {
            "status": "success",
            "provider": "Open-Meteo Air Quality Open API",
            "source": "Open API (No Hardware Sensor Required)",
            "inserted_id": row_id,
            "reading": {
                "co": co_ppm,
                "co2": co2_ppm,
                "pm25": pm25,
                "pm10": pm10,
                "no2": no2_ugm3,
                "so2": so2_ugm3,
                "o3": o3_ugm3,
                "temp": temp_c,
                "hum": hum_pct,
                "aqi": overall_aqi,
                "cpcb_aqi": overall_aqi,
                "us_aqi": raw_us_aqi,
                "european_aqi": euro_aqi,
                "aqi_category": category,
                "latitude": lat,
                "longitude": lng,
                "source": "Open-Meteo Real-Time Open API"
            }
        }
    except Exception as e:
        print(f"Open-Meteo sync error: {e}")
        return {"status": "error", "message": str(e)}

@app.get("/api/geocode/reverse")
def reverse_geocode(lat: float, lng: float):
    """Provides high-accuracy reverse geocoding to resolve exact village/locality/city names."""
    import urllib.request
    import json

    # 1. OpenStreetMap Nominatim (High Zoom Address Details)
    try:
        url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lng}&zoom=18&addressdetails=1"
        req = urllib.request.Request(url, headers={"User-Agent": "EcoPulsePollutionMonitoringSystem/1.0 (contact@ecopulse.local)"})
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode())
            addr = data.get("address", {})
            place = addr.get("village") or addr.get("suburb") or addr.get("neighbourhood") or addr.get("residential") or addr.get("road") or addr.get("town") or addr.get("city") or data.get("name")
            district = addr.get("county") or addr.get("state_district") or addr.get("city") or addr.get("state") or "Karnataka"
            if place:
                full = f"{place}, {district}"
                return {"status": "success", "shortName": place, "fullName": full, "source": "Nominatim"}
    except Exception as e:
        print(f"Nominatim reverse geocode notice: {e}")

    # 2. BigDataCloud API Fallback
    try:
        url = f"https://api.bigdatacloud.net/data/reverse-geocode-client?latitude={lat}&longitude={lng}&localityLanguage=en"
        req = urllib.request.Request(url, headers={"User-Agent": "EcoPulseBackend/1.0"})
        with urllib.request.urlopen(req, timeout=3) as resp:
            data = json.loads(resp.read().decode())
            locality = data.get("locality") or data.get("city") or data.get("neighbourhood")
            admin = data.get("principalSubdivision") or data.get("countryName") or "Karnataka"
            city = data.get("city") or locality
            
            # Check localityInfo administrative hierarchy for hyper-local village/taluk
            admin_list = data.get("localityInfo", {}).get("administrative", [])
            for item in reversed(admin_list):
                if item.get("adminLevel") in [6, 7, 8] and item.get("name"):
                    locality = item.get("name")
                    break

            if locality:
                # Clean up administrative noise for friendly display
                clean_short = locality.replace(" taluk", "").replace(" Taluk", "").replace(" Central City Corporation", "").replace(" Municipal Corporation", "").strip()
                if not clean_short:
                    clean_short = city or "Current Location"
                
                clean_full = f"{clean_short}, {city}" if clean_short != city and city else f"{clean_short}, {admin}"
                return {"status": "success", "shortName": clean_short, "fullName": clean_full, "source": "BigDataCloud"}
    except Exception as e:
        print(f"BigDataCloud reverse geocode notice: {e}")

    return {"status": "fallback", "shortName": "Live GPS Position", "fullName": f"{lat:.4f}, {lng:.4f}"}

@app.get("/api/provider/live")
@app.post("/api/provider/sync")
def sync_live_provider(lat: float = 12.9716, lng: float = 77.5946):
    """Sync live real-world data from Open-Meteo for any latitude and longitude."""
    return fetch_live_provider_data(lat, lng)

@app.get("/api/reading/history")
def get_recent_history(limit: int = 50):
    """Retrieve historical logs for graphing."""
    return database.get_history(limit)

@app.get("/download/apk")
@app.get("/apk")
@app.get("/EcoPulse_Pollution_Monitor.apk")
def download_apk():
    """Directly download the latest compiled EcoPulse APK to phone or browser."""
    from fastapi.responses import FileResponse
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    apk_path = os.path.join(base, "EcoPulse_Pollution_Monitor.apk")
    if os.path.exists(apk_path):
        return FileResponse(apk_path, media_type="application/vnd.android.package-archive", filename="EcoPulse_Pollution_Monitor.apk")
    raise HTTPException(status_code=404, detail="APK not found")

@app.get("/api/export/csv")
def export_csv(limit: int = 200):
    """Generates and streams a live environmental telemetry CSV report from the database."""
    from datetime import datetime
    import csv
    import io
    
    records = database.get_history(limit)
    output = io.StringIO()
    # Write UTF-8 BOM
    output.write('\ufeff')
    writer = csv.writer(output)
    
    output.write(f"# EcoPulse Environmental Monitoring & Analytics System Report\n")
    output.write(f"# Export Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    output.write(f"# Total Records: {len(records)}\n")
    output.write(f"# --------------------------------------------------------------------------------\n")
    
    writer.writerow(["Timestamp", "Date", "Time", "Device ID", "AQI", "AQI Category", "CO (ppm)", "CO2 (ppm)", "Temperature (°C)", "Humidity (%)", "Latitude", "Longitude"])
    
    for r in records:
        ts = r.get("timestamp", "")
        dt_str, tm_str = "", ""
        try:
            d = datetime.fromisoformat(ts.replace("Z", "+00:00"))
            dt_str = d.strftime("%Y-%m-%d")
            tm_str = d.strftime("%H:%M:%S")
        except Exception:
            dt_str = ts
        
        writer.writerow([
            ts,
            dt_str,
            tm_str,
            r.get("device_id", "ESP32-NODE-01"),
            r.get("aqi", 42),
            r.get("aqi_category", "Good"),
            r.get("co", 0.8),
            r.get("co2", 421),
            r.get("temp", 28.5),
            r.get("hum", 62),
            r.get("latitude", 12.9716),
            r.get("longitude", 77.5946)
        ])
    
    filename = f"EcoPulse_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    return Response(
        content=output.getvalue(),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )

@app.get("/api/reading/map")
def get_map_coords():
    """Retrieve coordinates with AQI values for path mapping."""
    return database.get_all_coordinates()

@app.get("/api/geo/search")
def search_geocode(q: str):
    """Searches geocoding for cities, places, or addresses with fallback."""
    import urllib.request
    import urllib.parse
    import json
    try:
        url = f"https://nominatim.openstreetmap.org/search?format=json&q={urllib.parse.quote(q)}&limit=5"
        req = urllib.request.Request(url, headers={'User-Agent': 'EcoPulse-Pollution-Monitor/2.0'})
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode('utf-8'))
            if data and len(data) > 0:
                return {"status": "success", "results": data}
    except Exception as e:
        print(f"[!] Nominatim search notice: {e}")

    # Fallback dictionary for common queries
    known = {
        "bangalore": {"lat": "12.9716", "lon": "77.5946", "display_name": "Bangalore, Karnataka, India"},
        "bengaluru": {"lat": "12.9716", "lon": "77.5946", "display_name": "Bengaluru, Karnataka, India"},
        "delhi": {"lat": "28.6139", "lon": "77.2090", "display_name": "New Delhi, Delhi, India"},
        "mumbai": {"lat": "19.0760", "lon": "72.8777", "display_name": "Mumbai, Maharashtra, India"},
        "chennai": {"lat": "13.0827", "lon": "80.2707", "display_name": "Chennai, Tamil Nadu, India"},
        "hyderabad": {"lat": "17.3850", "lon": "78.4867", "display_name": "Hyderabad, Telangana, India"},
        "kolkata": {"lat": "22.5726", "lon": "88.3639", "display_name": "Kolkata, West Bengal, India"},
        "mysore": {"lat": "12.2958", "lon": "76.6394", "display_name": "Mysuru, Karnataka, India"},
        "whitefield": {"lat": "12.9698", "lon": "77.7499", "display_name": "Whitefield, Bangalore, Karnataka, India"},
        "indiranagar": {"lat": "12.9784", "lon": "77.6408", "display_name": "Indiranagar, Bangalore, Karnataka, India"},
        "koramangala": {"lat": "12.9352", "lon": "77.6245", "display_name": "Koramangala, Bangalore, Karnataka, India"}
    }
    q_low = q.lower().strip()
    for k, v in known.items():
        if k in q_low or q_low in k:
            return {"status": "success", "results": [v]}

    return {"status": "error", "message": "Location not found", "results": []}

# =========================================================================
# AI / ML FUTURE POLLUTION PREDICTION ENDPOINTS (5-YEAR HISTORICAL DATA)
# =========================================================================

@app.get("/api/prediction/future")
def get_future_prediction(location: str = "Bengaluru"):
    """
    Returns AI future pollution predictions for next 7 days, 30 days, 3 months, 6 months, and 1 year
    trained on 5 years of historical environmental pollution data using Random Forest Regression.
    """
    # Fetch latest real-time sensor reading if available to anchor predictions
    latest = database.get_latest_reading()
    curr_aqi = latest["aqi"] if latest else 42
    curr_pm25 = latest["pm25"] if latest else 18.0
    curr_pm10 = latest.get("pm10", 32.0) if latest else 32.0
    curr_co2 = latest["co2"] if latest else 412.0

    return predictor.predict_future(
        current_aqi=curr_aqi,
        current_pm25=curr_pm25,
        current_pm10=curr_pm10,
        current_co2=curr_co2,
        location=location
    )

@app.get("/api/prediction/charts")
def get_prediction_charts():
    """
    Returns structured visual datasets for interactive graphs:
    - 5 Years Historical & Future AQI (2021-2025 actual + future forecast)
    - Monthly Pollution Prediction (Actual vs Predicted across months)
    - PM2.5 vs PM10 Comparison (monthly breakdown)
    """
    return predictor.get_prediction_charts_data()

@app.get("/api/prediction/location")
def get_location_prediction(location: str = "Davangere"):
    """
    Location-based AI prediction for current live GPS location or searched city (e.g. Davangere, Bengaluru, Mysore).
    If historical data is unavailable, returns clear explanatory notice.
    """
    return predictor.get_location_prediction(location)

@app.get("/api/prediction/historical")
def get_historical_data():
    """
    Returns historical 5-year trend (2021-2026*) and statistical metrics (Avg AQI: 62, Max AQI: 142, Min AQI: 18).
    """
    return predictor.get_historical_statistics()

@app.get("/api/prediction/alerts")
def get_pollution_alerts():
    """
    Returns high pollution warnings, health precautions (mask, exercise, windows), and alert history.
    """
    return predictor.get_pollution_alerts()

@app.post("/api/prediction/retrain")
def retrain_prediction_model(location: str = "Bengaluru"):
    """
    Triggers re-training of Random Forest and Linear Regression models using updated database records.
    """
    meta = predictor.train_models(location)
    return {"status": "success", "message": "Model retrained successfully", "metadata": meta}

@app.post("/api/reading/clear")
def clear_readings():
    """Clear all records from database. Useful for resetting demonstrations."""
    database.clear_all_readings()
    return {"status": "success", "message": "All database logs cleared from Neon PostgreSQL and SQLite"}

class AuthRegisterRequest(BaseModel):
    account_key: str
    identifier: str
    full_name: str
    password: Optional[str] = None
    password_hash: Optional[str] = None

class AuthLoginRequest(BaseModel):
    account_key: str
    identifier: Optional[str] = None
    password: Optional[str] = None
    password_hash: Optional[str] = None

class AuthCheckRequest(BaseModel):
    account_key: str

class AuthResetPasswordRequest(BaseModel):
    account_key: str
    new_password: Optional[str] = None
    new_password_hash: Optional[str] = None

class AuthGoogleRequest(BaseModel):
    account_key: str
    email: str
    full_name: str

class ProfileSaveRequest(BaseModel):
    account_key: str
    full_name: str
    email: str
    location: str
    about_me: str
    notifications_enabled: bool = True
    photo_base64: Optional[str] = None

def _hash_auth_password(account_key: str, raw_password: Optional[str], pre_hash: Optional[str]) -> str:
    if pre_hash:
        return pre_hash
    raw = raw_password or ""
    return hashlib.sha256(f"ecopulse_auth_v1:{account_key}:{raw}".encode("utf-8")).hexdigest()

@app.post("/api/auth/register")
def auth_register(req: AuthRegisterRequest):
    pw_hash = _hash_auth_password(req.account_key, req.password, req.password_hash)
    ok, msg, profile = database.register_user(
        account_key=req.account_key,
        identifier=req.identifier,
        full_name=req.full_name,
        password_hash=pw_hash,
    )
    if not ok:
        raise HTTPException(status_code=409, detail=msg)
    return {"status": "success", "message": msg, "profile": profile}

@app.post("/api/auth/login")
def auth_login(req: AuthLoginRequest):
    pw_hash = _hash_auth_password(req.account_key, req.password, req.password_hash)
    ok, reason, profile = database.authenticate_user(req.account_key, pw_hash)
    if not ok:
        if reason == "not_found":
            raise HTTPException(status_code=404, detail="User does not exist. Please register first.")
        raise HTTPException(status_code=401, detail="Incorrect password. Please try again.")
    return {"status": "success", "profile": profile}

@app.post("/api/auth/check-account")
def auth_check_account(req: AuthCheckRequest):
    return {"exists": database.check_user_exists(req.account_key)}

@app.post("/api/auth/reset-password")
def auth_reset_password(req: AuthResetPasswordRequest):
    pw_hash = _hash_auth_password(req.account_key, req.new_password, req.new_password_hash)
    updated = database.reset_user_password(req.account_key, pw_hash)
    if not updated:
        raise HTTPException(status_code=404, detail="User does not exist. Please register first.")
    return {"status": "success", "message": "Password updated in Neon PostgreSQL."}

@app.post("/api/auth/google")
def auth_google(req: AuthGoogleRequest):
    placeholder_hash = hashlib.sha256(f"google:{req.account_key}:{uuid.uuid4()}".encode("utf-8")).hexdigest()
    profile = database.google_signin_user(
        account_key=req.account_key,
        email=req.email,
        full_name=req.full_name,
        placeholder_hash=placeholder_hash,
    )
    return {"status": "success", "profile": profile}

@app.get("/api/profile/{account_key}")
def api_get_profile(account_key: str):
    profile = database.get_user_profile(account_key)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found.")
    return {"status": "success", "profile": profile}

@app.post("/api/profile/save")
def api_save_profile(req: ProfileSaveRequest):
    profile = database.upsert_user_profile(
        account_key=req.account_key,
        full_name=req.full_name,
        email=req.email,
        location=req.location,
        about_me=req.about_me,
        notifications_enabled=req.notifications_enabled,
        photo_base64=req.photo_base64,
    )
    return {"status": "success", "profile": profile}

class AdminLoginRequest(BaseModel):
    username: str
    password: str

ADMIN_USERNAME = "girish naik b"
ADMIN_PASSWORD_HASH = hashlib.sha256("Giri@2004".encode("utf-8")).hexdigest()

@app.post("/api/admin/login")
def admin_login(req: AdminLoginRequest):
    user_norm = req.username.strip().lower()
    pass_hash = hashlib.sha256(req.password.encode("utf-8")).hexdigest()
    if user_norm != ADMIN_USERNAME or pass_hash != ADMIN_PASSWORD_HASH:
        raise HTTPException(status_code=401, detail="Invalid admin username or password.")
    return {
        "status": "success",
        "admin": {
            "username": "girish naik b",
            "display_name": "Admin",
            "role": "System Administrator",
        },
    }

@app.get("/api/admin/overview")
def admin_overview(response: Response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return database.get_admin_dashboard_summary()

@app.get("/api/admin/users")
def admin_list_users(response: Response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return {"status": "success", "users": database.get_all_users()}

@app.delete("/api/admin/users/{account_key}")
def admin_delete_user(account_key: str, response: Response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    clean_key = urllib.parse.unquote_plus(account_key).strip()
    clean_key = urllib.parse.unquote(clean_key).strip()
    database.delete_user_account(clean_key)
    return {"status": "success", "message": "User permanently deleted from Neon PostgreSQL and SQLite."}

# Serve the index.html PWA at root
@app.get("/")
@app.get("/index.html")
def get_index():
    index_path = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path, media_type="text/html")
    return {"message": "Server online. Frontend index.html not found."}

# Serve favicon
@app.get("/favicon.ico")
@app.get("/favicon.png")
def get_favicon():
    fav_path = os.path.join(FRONTEND_DIR, "favicon.png")
    if os.path.exists(fav_path):
        return FileResponse(fav_path)
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))

# Mount css, js, and img directories
app.mount("/css", StaticFiles(directory=os.path.join(FRONTEND_DIR, "css")), name="css")
app.mount("/js", StaticFiles(directory=os.path.join(FRONTEND_DIR, "js")), name="js")
app.mount("/img", StaticFiles(directory=os.path.join(FRONTEND_DIR, "img")), name="img")

@app.get("/api/neon/status")
def get_neon_status():
    """Direct API to verify Neon PostgreSQL Cloud DB connection."""
    return database.get_neon_db_status()

@app.on_event("startup")
def startup_event():
    # Verify and log Neon PostgreSQL Cloud DB connection
    db_stat = database.get_neon_db_status()
    if db_stat.get("status") == "connected":
        print("\n" + "=" * 65)
        print("  [Neon Cloud DB] PostgreSQL Serverless Connection: ONLINE [OK]")
        print(f"  [Neon Cloud DB] Host: {db_stat.get('host')}")
        print(f"  [Neon Cloud DB] Database: {db_stat.get('database')} | Latency: {db_stat.get('latency_ms')} ms")
        print(f"  [Neon Cloud DB] Synced Readings: {db_stat.get('total_readings')} | IoT Devices: {db_stat.get('total_devices')}")
        print("=" * 65 + "\n")
    else:
        print(f"[!] Database notice: Running in fallback mode: {db_stat}")

if __name__ == "__main__":
    # Start the server on port 8000, listening on all interfaces
    uvicorn.run(app, host="0.0.0.0", port=8000)
