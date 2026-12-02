import urllib.request, json, re, os

# 1. Test Backend API
try:
    resp = urllib.request.urlopen('http://127.0.0.1:8000/api/reading/latest', timeout=3)
    data = json.loads(resp.read().decode())
    print("BACKEND_API_OK: reading AQI =", data.get('aqi'), "PM2.5 =", data.get('pm25'))
except Exception as e:
    print("BACKEND_API_ERROR:", e)

# 2. Check HTML Element IDs vs JS getElementById references
with open('frontend/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

with open('frontend/js/app.js', 'r', encoding='utf-8') as f:
    js = f.read()

html_ids = set(re.findall(r'id=[\'"]([^\'"]+)[\'"]', html))
js_ids = set(re.findall(r'document\.getElementById\([\'"]([^\'"]+)[\'"]\)', js))

missing = [jid for jid in js_ids if jid not in html_ids]
print(f"DOM_IDS: {len(html_ids)} HTML IDs, {len(js_ids)} JS references.")
if missing:
    print("MISSING_IDS:", missing)
else:
    print("ALL_JS_IDS_PRESENT_IN_HTML: True")

# 3. Check Screens
screen_ids = re.findall(r'id=[\'"](screen[A-Za-z0-9_]+)[\'"]', html)
print("SCREENS_FOUND:", screen_ids)

# 4. Check Map Features
with open('frontend/css/styles.css', 'r', encoding='utf-8') as f:
    css = f.read()

checks = {
    "APK Header in HTML": "Live Pollution Map" in html and "apk-header-title" in html,
    "Search Bar in HTML": "apk-search-bar-card" in html and "mapSearchInput" in html,
    "3-Pill Filter Tabs in HTML": "apk-filter-pill-tab" in html and "setMapFilterMode('AQI', this)" in html,
    "Leaflet Map Canvas in HTML": "leafletMap" in html,
    "Floating Controls in HTML": "apk-floating-map-controls" in html and "apk-locate-btn" in html,
    "APK Tile Layer in JS": "basemaps.cartocdn.com" in js or "openstreetmap.org" in js,
    "Leaflet OpenStreetMap Attribution": "OpenStreetMap" in js and "Leaflet" in js
}

for name, passed in checks.items():
    print(f"CHECK [{name}]: {passed}")
