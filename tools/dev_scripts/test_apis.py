import urllib.request
import json

lat, lon = 12.9716, 77.5946
aqUrl = f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&current=european_aqi,us_aqi,pm10,pm2_5,carbon_monoxide,nitrogen_dioxide"
req = urllib.request.Request(aqUrl, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req, timeout=5) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        print('Air Quality API Response:')
        print(json.dumps(data.get('current', {}), indent=2))
except Exception as e:
    print('AQ API failed:', e)

weatherUrl = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m"
req2 = urllib.request.Request(weatherUrl, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req2, timeout=5) as resp:
        wdata = json.loads(resp.read().decode('utf-8'))
        print('Weather API Response:')
        print(json.dumps(wdata.get('current', {}), indent=2))
except Exception as e:
    print('Weather API failed:', e)
