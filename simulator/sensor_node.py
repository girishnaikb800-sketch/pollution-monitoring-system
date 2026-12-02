import time
import random
import math
import urllib.request
import json
import sys

# Backend URL
API_URL = "http://localhost:8000/api/reading"

# Starting location coordinates (Bangalore center by default, can be anywhere)
START_LAT = 12.9716
START_LNG = 77.5946

# Simulator Settings
STEPS = 200            # Number of steps in the path simulation
UPDATE_INTERVAL = 3.0  # Seconds between sensor reports

# Pollution Hotspots (Latitude, Longitude, Radius, Intensity multiplier)
HOTSPOTS = [
    {"lat": 12.9730, "lng": 77.5970, "radius": 0.0015, "factor": 5.0, "name": "Heavy Traffic Intersection"},
    {"lat": 12.9695, "lng": 77.5925, "radius": 0.0012, "factor": 6.5, "name": "Industrial Exhaust Plume"},
    {"lat": 12.9750, "lng": 77.5930, "radius": 0.0010, "factor": 4.0, "name": "Construction Dust Site"}
]

def calculate_distance(lat1, lng1, lat2, lng2):
    """Calculates flat distance approximation (sufficient for micro-degree differences)."""
    return math.sqrt((lat1 - lat2) ** 2 + (lng1 - lng2) ** 2)

def generate_sensor_data(step, lat, lng):
    """Generates realistic sensor data influenced by local hotspots and noise."""
    # Base background pollution levels (Good range)
    base_co = random.uniform(0.5, 1.8)     # ppm
    base_co2 = random.uniform(390.0, 480.0) # ppm
    base_pm25 = random.uniform(5.0, 11.5)   # ug/m3
    
    # Base climate values
    temp = 27.5 + 2.0 * math.sin(step / 20.0) + random.uniform(-0.3, 0.3)
    hum = 60.0 - 5.0 * math.sin(step / 20.0) + random.uniform(-1.0, 1.0)
    
    hotspot_triggered = None
    hotspot_multiplier = 1.0
    
    # Calculate proximity to each hotspot
    for hs in HOTSPOTS:
        dist = calculate_distance(lat, lng, hs["lat"], hs["lng"])
        if dist < hs["radius"]:
            # Proximity factor increases the closer the simulator is to the center
            proximity = (hs["radius"] - dist) / hs["radius"]
            hotspot_multiplier += (hs["factor"] - 1.0) * proximity
            hotspot_triggered = hs["name"]
            break
            
    # Apply hotspot multiplier to pollutants
    co = base_co * hotspot_multiplier
    co2 = base_co2 + (400.0 * (hotspot_multiplier - 1.0)) # CO2 spikes near hotspots
    pm25 = base_pm25 * hotspot_multiplier
    
    return {
        "co": round(co, 2),
        "co2": round(co2, 1),
        "pm25": round(pm25, 2),
        "temp": round(temp, 1),
        "hum": round(hum, 1),
        "hotspot": hotspot_triggered
    }

def run_simulator():
    print("=" * 60)
    print("      SMART ENVIRONMENTAL POLLUTION MONITOR SENSOR NODE")
    print("=" * 60)
    print(f"Target Backend API: {API_URL}")
    print(f"Starting Coordinates: Lat {START_LAT}, Lng {START_LNG}")
    print("Press Ctrl+C to stop simulation.")
    print("-" * 60)
    
    # Generate a parametric spiral/loop route starting and ending at START_LAT/LNG
    path = []
    for i in range(STEPS):
        # Parametric equations to create a nice looping track through the hotspots
        angle = (i / STEPS) * (2 * math.pi * 3.5) # 3.5 loops
        radius = 0.004 * (1.0 - 0.4 * math.sin(i / 15.0)) # expanding/contracting path
        
        lat_offset = radius * math.sin(angle)
        lng_offset = radius * math.cos(angle)
        
        path.append((START_LAT + lat_offset, START_LNG + lng_offset))
        
    step = 0
    try:
        while True:
            # Loop back through the path if we reach the end
            lat, lng = path[step % STEPS]
            
            # Generate simulated reading at current coordinates
            data = generate_sensor_data(step, lat, lng)
            
            # Prepare payload
            payload = {
                "co": data["co"],
                "co2": data["co2"],
                "pm25": data["pm25"],
                "temp": data["temp"],
                "hum": data["hum"],
                "latitude": lat,
                "longitude": lng,
                "device_id": "ESP32-NODE-01"
            }
            
            # Print console dashboard
            hotspot_msg = f" | \033[93mZONE: {data['hotspot']}\033[0m" if data["hotspot"] else ""
            print(f"[Step {step:03d}] Pos: ({lat:.5f}, {lng:.5f}) | PM2.5: {data['pm25']} ug/m3 | CO: {data['co']} ppm | CO2: {data['co2']} ppm{hotspot_msg}")
            
            # Send payload via HTTP POST using python's built-in urllib
            try:
                json_data = json.dumps(payload).encode('utf-8')
                req = urllib.request.Request(
                    API_URL, 
                    data=json_data, 
                    headers={'Content-Type': 'application/json'}
                )
                with urllib.request.urlopen(req, timeout=3) as response:
                    res_body = response.read().decode('utf-8')
                    res_json = json.loads(res_body)
                    aqi = res_json.get("calculated_aqi", 0)
                    cat = res_json.get("category", "Good")
                    
                    # Highlight based on AQI level
                    if aqi <= 50:
                        color = "\033[92m" # Green
                    elif aqi <= 100:
                        color = "\033[93m" # Yellow
                    elif aqi <= 150:
                        color = "\033[33m" # Orange (moderate/warning)
                    else:
                        color = "\033[91m" # Red
                        
                    print(f"       -> Sent! Server Response: AQI = {color}{aqi} ({cat})\033[0m\n")
            except urllib.error.URLError as e:
                print(f"       -> \033[91mAPI Error: Could not connect to backend server. Is it running? ({e.reason})\033[0m\n")
            except Exception as e:
                print(f"       -> \033[91mError posting data: {e}\033[0m\n")
                
            step += 1
            time.sleep(UPDATE_INTERVAL)
            
    except KeyboardInterrupt:
        print("\n[Simulator] Stopped by user.")
        sys.exit(0)

if __name__ == "__main__":
    run_simulator()
