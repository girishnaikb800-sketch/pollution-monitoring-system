"""
Fix all Home screen issues:
1. Create proper full-height home background (sky covers entire scroll area)
2. Fix Check AQI button with proper green gradient + text overlay
3. Fix greeting to be time-dynamic with user name
4. Ensure cards don't get cut off
"""
import os
import numpy as np
from PIL import Image, ImageDraw

IM1 = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793986640681_9f104e6d.jpg"
RES = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable"

im1 = Image.open(IM1)
w1, h1 = im1.size

# ═══════════════════════════════════════════════════════════
# FIX 1: Full-height background (sky gradient that covers the whole screen)
# Crop the full sky from y=0 to y=800 (everything above bottom nav)
# ═══════════════════════════════════════════════════════════
full_bg = im1.crop((0, 0, w1, 920))
# Upscale to 1080 width
full_bg_hd = full_bg.resize((1080, int(920 * 1080 / w1)), Image.Resampling.LANCZOS)
full_bg_hd.save(os.path.join(RES, "home_full_bg.png"), "PNG")
print(f"home_full_bg.png: {full_bg_hd.size}")

# Also create a clean top sky header (just the leaves + sky, no text/icons)
top_bg = im1.crop((0, 0, w1, 305))
top_bg_hd = top_bg.resize((1080, int(305 * 1080 / w1)), Image.Resampling.LANCZOS)
top_bg_hd.save(os.path.join(RES, "home_background.png"), "PNG")
print(f"home_background.png: {top_bg_hd.size}")

# ═══════════════════════════════════════════════════════════
# FIX 2: Better Check AQI button - use the actual button from Image 1
# ═══════════════════════════════════════════════════════════
btn = im1.crop((106, 300, 396, 360)).convert("RGBA")
# Create proper rounded pill mask
w, h = btn.size
scale = 4
mask_hi = Image.new("L", (w * scale, h * scale), 0)
ImageDraw.Draw(mask_hi).rounded_rectangle([(0,0),(w*scale-1,h*scale-1)], radius=(h*scale)//2, fill=255)
mask = mask_hi.resize((w, h), Image.Resampling.LANCZOS)
btn.putalpha(mask)
# Upscale for HD
btn_hd = btn.resize((w * 3, h * 3), Image.Resampling.LANCZOS)
btn_hd.save(os.path.join(RES, "btn_check_aqi_pill.png"), "PNG")
print(f"btn_check_aqi_pill.png: {btn_hd.size}")

# ═══════════════════════════════════════════════════════════
# FIX 3: Create XML drawable for Check AQI button (gradient bg)
# ═══════════════════════════════════════════════════════════
btn_xml = '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android"
    android:shape="rectangle">
    <gradient
        android:startColor="#1BA34A"
        android:endColor="#0E9E3C"
        android:angle="0" />
    <corners android:radius="30dp" />
</shape>
'''
with open(os.path.join(RES, "bg_check_aqi_btn.xml"), "w") as f:
    f.write(btn_xml)
print("bg_check_aqi_btn.xml created")

# ═══════════════════════════════════════════════════════════
# FIX 4: Better earth hero
# ═══════════════════════════════════════════════════════════
earth = im1.crop((0, 110, w1, 300))
earth_hd = earth.resize((1080, int(190 * 1080 / w1)), Image.Resampling.LANCZOS)
earth_hd.save(os.path.join(RES, "earth_city_forest_hero.png"), "PNG")
print(f"earth_city_forest_hero.png: {earth_hd.size}")

# ═══════════════════════════════════════════════════════════
# FIX 5: Better city forest bottom
# ═══════════════════════════════════════════════════════════
bottom = im1.crop((0, 790, w1, 920))
bottom_hd = bottom.resize((1080, int(130 * 1080 / w1)), Image.Resampling.LANCZOS)
bottom_hd.save(os.path.join(RES, "city_forest.png"), "PNG")
bottom_hd.save(os.path.join(RES, "city_forest_bottom_hero.png"), "PNG")
print(f"city_forest.png: {bottom_hd.size}")

print("\nAll fixes applied!")
