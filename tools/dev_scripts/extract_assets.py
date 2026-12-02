import os
from PIL import Image

base_dir = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable"
os.makedirs(base_dir, exist_ok=True)

img2_path = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793975320743_84a0ffac.jpg"
img1_path = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793975206026_87576f7b.jpg"

im2 = Image.open(img2_path)
im1 = Image.open(img1_path)

# Let's crop:
# 1. Home Background (Earth in hands with city & leaves) from Image 2
# Top row card 1: x: 8 to 171, y: 32 to 240
home_bg = im2.crop((8, 32, 171, 240))
home_bg.save(os.path.join(base_dir, "img_home_earth.png"), "PNG")

# 2. Prediction Background (sky, floating leaves, hills, city) from Image 2
pred_bg = im2.crop((330, 32, 480, 240))
pred_bg.save(os.path.join(base_dir, "img_prediction_bg.png"), "PNG")

# 3. History Background (green rolling hills & city skyline) from Image 2
hist_bg = im2.crop((490, 32, 645, 240))
hist_bg.save(os.path.join(base_dir, "img_history_bg.png"), "PNG")

# 4. Profile Background (rolling hills, stream, city, globe with Go Green Save Earth) from Image 2
prof_bg = im2.crop((655, 32, 810, 240))
prof_bg.save(os.path.join(base_dir, "img_profile_bg.png"), "PNG")

# 5. City skyline landscape footer (bottom of Image 2)
# Environment Elements city skyline: x: 242 to 445, y: 590 to 650
city_skyline = im2.crop((242, 590, 445, 650))
city_skyline.save(os.path.join(base_dir, "img_city_skyline_footer.png"), "PNG")

# 6. Profile Avatar from Image 1 Screen 5 (Profile Screen)
# In Image 1, Screen 5 is x ~ 820 to 1020. Profile header card is around y: 120 to 180, avatar is on the left
prof_avatar = im1.crop((835, 126, 888, 179))
prof_avatar.save(os.path.join(base_dir, "img_profile_avatar.png"), "PNG")

# 7. Check AQI Button from Image 2 (Buttons section)
# In Image 2, buttons column: x: 485 to 675, y: 265 to 310
check_aqi_btn = im2.crop((485, 273, 672, 314))
check_aqi_btn.save(os.path.join(base_dir, "img_check_aqi_btn.png"), "PNG")

# 8. AQI Gauge from Image 2
aqi_gauge = im2.crop((19, 275, 142, 395))
aqi_gauge.save(os.path.join(base_dir, "img_aqi_gauge_asset.png"), "PNG")

print("All assets extracted successfully!")
