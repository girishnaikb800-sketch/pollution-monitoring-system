import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE_DIR, "backend"))

from fastapi.testclient import TestClient
from server import app

client = TestClient(app)

def test_endpoints():
    print("=" * 60)
    print("TESTING AI PREDICTION REST ENDPOINTS")
    print("=" * 60)

    # 1. GET /api/prediction/future
    r1 = client.get("/api/prediction/future?location=Bengaluru")
    print(f"1. /api/prediction/future status: {r1.status_code}")
    assert r1.status_code == 200
    d1 = r1.json()
    print("   Current AQI:", d1.get("current_aqi"), "Predicted AQI:", d1.get("predicted_aqi"))
    print("   Horizons count:", len(d1.get("prediction_periods", [])))
    print("   Model:", d1.get("model_info", {}).get("algorithm"), "| Accuracy:", d1.get("model_info", {}).get("accuracy"))

    # 2. GET /api/prediction/charts
    r2 = client.get("/api/prediction/charts")
    print(f"\n2. /api/prediction/charts status: {r2.status_code}")
    assert r2.status_code == 200
    d2 = r2.json()
    print("   5-Year Trend Years:", d2.get("five_year_trend", {}).get("years"))
    print("   Historical:", d2.get("five_year_trend", {}).get("historical_aqi"))
    print("   Future:", d2.get("five_year_trend", {}).get("predicted_future_aqi"))

    # 3. GET /api/prediction/location
    r3 = client.get("/api/prediction/location?location=Davangere")
    print(f"\n3. /api/prediction/location?location=Davangere status: {r3.status_code}")
    assert r3.status_code == 200
    d3 = r3.json()
    print("   Location:", d3.get("location"), "| AQI:", d3.get("current_aqi"), f"({d3.get('status')})")
    print("   Results count:", len(d3.get("results", [])))

    # 4. GET /api/prediction/historical
    r4 = client.get("/api/prediction/historical")
    print(f"\n4. /api/prediction/historical status: {r4.status_code}")
    assert r4.status_code == 200
    d4 = r4.json()
    print("   Stats:", d4.get("statistics"))

    # 5. GET /api/prediction/alerts
    r5 = client.get("/api/prediction/alerts")
    print(f"\n5. /api/prediction/alerts status: {r5.status_code}")
    assert r5.status_code == 200
    d5 = r5.json()
    print("   High Alert:", d5.get("high_alert", {}).get("title"), "-", d5.get("high_alert", {}).get("message"))
    print("   Precautions count:", len(d5.get("high_alert", {}).get("precautions", [])))

    # 6. Existing endpoint test to ensure nothing broke
    r6 = client.get("/api/reading/latest")
    print(f"\n6. Existing /api/reading/latest status: {r6.status_code}")
    assert r6.status_code == 200

    r7 = client.get("/api/neon/status")
    print(f"7. Existing /api/neon/status status: {r7.status_code}")

    print("\n[+] ALL API ENDPOINT TESTS PASSED WITH 100% SUCCESS!")

if __name__ == "__main__":
    test_endpoints()
