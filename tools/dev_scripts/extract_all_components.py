import os
from PIL import Image

src_path = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793976949566_2045b958.jpg"
im = Image.open(src_path)
W, H = im.size
print(f"Opening asset sheet: {W} x {H}")

# Directories to save assets
assets_root = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\assets\ui_components"
dirs = {
    "backgrounds": os.path.join(assets_root, "backgrounds"),
    "icons": os.path.join(assets_root, "icons"),
    "illustrations": os.path.join(assets_root, "illustrations"),
    "buttons": os.path.join(assets_root, "buttons"),
    "charts": os.path.join(assets_root, "charts"),
    "components": os.path.join(assets_root, "components"),
}
res_drawable = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable"

for d in dirs.values():
    os.makedirs(d, exist_ok=True)
os.makedirs(res_drawable, exist_ok=True)

# List of components: (category, filename, (left, top, right, bottom))
crops = [
    # 1. Backgrounds
    ("backgrounds", "home_background.png", (8, 26, 166, 207)),
    ("backgrounds", "map_background.png", (172, 26, 318, 207)),
    ("backgrounds", "prediction_background.png", (328, 26, 474, 207)),
    ("backgrounds", "history_background.png", (490, 26, 638, 207)),
    ("backgrounds", "profile_background.png", (648, 26, 822, 207)),

    # 2. Pollution & Weather Icons
    ("icons", "aqi_gauge.png", (8, 240, 148, 385)),
    ("icons", "pm25_icon.png", (168, 245, 242, 312)),
    ("icons", "pm10_icon.png", (252, 245, 326, 312)),
    ("icons", "co2_icon.png", (168, 316, 242, 385)),
    ("icons", "no2_icon.png", (252, 316, 326, 385)),
    ("icons", "temperature_icon.png", (348, 245, 470, 312)),
    ("icons", "humidity_icon.png", (348, 316, 470, 385)),

    # 3. Navigation Icons (App Icons Set)
    ("icons", "home_icon.png", (832, 43, 868, 77)),
    ("icons", "map_icon.png", (872, 43, 908, 77)),
    ("icons", "prediction_icon.png", (912, 43, 948, 77)),
    ("icons", "history_icon.png", (950, 43, 986, 77)),
    ("icons", "profile_icon.png", (988, 43, 1018, 77)),

    # 4. Other App Icons
    ("icons", "leaf_icon.png", (832, 85, 868, 120)),
    ("icons", "notification_icon.png", (872, 85, 908, 120)),
    ("icons", "settings_icon.png", (912, 85, 948, 120)),
    ("icons", "information_icon.png", (950, 85, 986, 120)),
    ("icons", "logout_icon.png", (988, 85, 1018, 120)),
    ("icons", "chart_icon.png", (832, 130, 868, 165)),
    ("icons", "location_icon.png", (872, 130, 908, 165)),
    ("icons", "download_icon.png", (950, 130, 986, 165)),
    ("icons", "search_icon.png", (988, 130, 1018, 165)),
    ("icons", "calendar_icon.png", (950, 43, 986, 77)),

    # 5. Buttons
    ("buttons", "check_aqi_button.png", (495, 240, 672, 276)),
    ("buttons", "download_excel_button.png", (495, 280, 672, 316)),
    ("buttons", "search_location_button.png", (495, 320, 672, 354)),
    ("buttons", "view_prediction_button.png", (495, 356, 672, 392)),
    ("buttons", "prediction_period_buttons.png", (685, 240, 835, 360)),

    # 6. Chart Components
    ("charts", "aqi_historical_chart.png", (8, 395, 248, 510)),
    ("charts", "pm25_pm10_chart.png", (256, 395, 515, 510)),
    ("charts", "prediction_chart.png", (8, 395, 248, 510)),

    # 7. Card Components
    ("components", "dataset_card.png", (872, 395, 1015, 510)),
    ("components", "location_card.png", (698, 395, 865, 510)),
    ("components", "model_information_card.png", (525, 395, 692, 510)),
    ("components", "pollution_alert_card.png", (850, 240, 1015, 285)),
    ("components", "aqi_status_card.png", (8, 240, 148, 385)),

    # 8. Environmental Illustrations
    ("illustrations", "leaves_illustration.png", (8, 540, 110, 595)),
    ("illustrations", "tree_illustration.png", (115, 530, 180, 595)),
    ("illustrations", "earth_globe.png", (185, 530, 240, 595)),
    ("illustrations", "city_illustration.png", (245, 530, 440, 595)),
    ("illustrations", "wind_turbine.png", (445, 520, 512, 595)),
    ("illustrations", "profile_avatar.png", (10, 600, 82, 672)),
    ("illustrations", "forest_illustration.png", (648, 26, 822, 207)),
]

count = 0
for cat, fname, box in crops:
    cropped = im.crop(box)
    out_path = os.path.join(dirs[cat], fname)
    cropped.save(out_path, "PNG")
    count += 1

    # Also save to res/drawable for Android XML use
    res_name = fname.lower().replace("-", "_")
    cropped.save(os.path.join(res_drawable, res_name), "PNG")

print(f"Extracted {count} individual components successfully into assets and drawables!")
