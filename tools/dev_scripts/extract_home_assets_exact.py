import os
from PIL import Image

p2 = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793986731013_2841ec0f.jpg"
p1 = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793986640681_9f104e6d.jpg"

im2 = Image.open(p2)
im1 = Image.open(p1)

res_dir = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable"
os.makedirs(res_dir, exist_ok=True)

# 1. Home Background from Image 2 top-left (full-bleed background)
# Bounding box: left: 10, top: 15, right: 164, bottom: 205
home_bg = im2.crop((10, 15, 164, 205))
home_bg.save(os.path.join(res_dir, "home_screen_bg.png"), "PNG")

# 2. Earth globe in hands (Image 2 top right)
# Box: left: 810, top: 12, right: 996, bottom: 205
earth_globe = im2.crop((810, 12, 996, 205))
earth_globe.save(os.path.join(res_dir, "earth_globe_hands.png"), "PNG")

# 3. Check AQI Button (Image 2)
# Box: left: 212, top: 220, right: 445, bottom: 275
check_aqi = im2.crop((212, 220, 445, 275))
check_aqi.save(os.path.join(res_dir, "btn_check_aqi_asset.png"), "PNG")

# 4. Circular AQI Gauge (Image 2)
# Box: left: 15, top: 212, right: 188, bottom: 372
aqi_gauge = im2.crop((15, 212, 188, 372))
aqi_gauge.save(os.path.join(res_dir, "aqi_gauge_asset.png"), "PNG")

# 5. Pollution & Weather Cards from Image 2
# PM2.5 Card: (212, 285, 328, 370)
im2.crop((212, 285, 328, 370)).save(os.path.join(res_dir, "card_pm25.png"), "PNG")

# PM10 Card: (334, 285, 450, 370)
im2.crop((334, 285, 450, 370)).save(os.path.join(res_dir, "card_pm10.png"), "PNG")

# CO2 Card: (465, 285, 590, 370)
im2.crop((465, 285, 590, 370)).save(os.path.join(res_dir, "card_co2.png"), "PNG")

# NO2 Card: (598, 285, 724, 370)
im2.crop((598, 285, 724, 370)).save(os.path.join(res_dir, "card_no2.png"), "PNG")

# Temp Card: (732, 285, 858, 370)
im2.crop((732, 285, 858, 370)).save(os.path.join(res_dir, "card_temp.png"), "PNG")

# Humidity Card: (866, 285, 992, 370)
im2.crop((866, 285, 992, 370)).save(os.path.join(res_dir, "card_humidity.png"), "PNG")

# 6. City Forest bottom landscape (Image 2 bottom-left)
# Box: (5, 580, 440, 672)
city_forest = im2.crop((5, 580, 440, 672))
city_forest.save(os.path.join(res_dir, "city_forest_bottom.png"), "PNG")

# 7. Notification Bell from Image 1 top right
# Image 1 is 503 x 1024. Notification bell is at top-right
bell = im1.crop((435, 32, 485, 82))
bell.save(os.path.join(res_dir, "icon_bell_white.png"), "PNG")

print("All exact Home assets cropped and saved successfully!")
