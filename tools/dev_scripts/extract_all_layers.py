"""
LAYER-BY-LAYER ASSET EXTRACTION FROM IMAGE 2
Extracts all individual assets from Image 2 (asset sheet) for the Home screen.

Image 2 (1024x682) layout:
  Row 1 (y: ~20-205):  Backgrounds (Home, Map, Prediction, History, Profile) + Earth Globe
  Row 2 (y: ~210-375): AQI Gauge + Buttons area + Check AQI + Status tags
  Row 3 (y: ~290-380): Pollution indicator cards (PM2.5, PM10, CO2, NO2, Temp, Humidity)
  Row 4 (y: ~380-490): Buttons + Search + Other icons
  Row 5 (y: ~490-575): Navigation bar preview
  Row 6 (y: ~575-682): Environment elements (city, trees, leaves, globe, turbine, solar)
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

IM2_PATH = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793986731013_2841ec0f.jpg"
IM1_PATH = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793986640681_9f104e6d.jpg"

RES = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable"
os.makedirs(RES, exist_ok=True)

im2 = Image.open(IM2_PATH)
im1 = Image.open(IM1_PATH)
w2, h2 = im2.size  # 1024x682
w1, h1 = im1.size  # 503x1024

print(f"Image 2: {w2}x{h2}")
print(f"Image 1: {w1}x{h1}")

def save(img, name, target_w=None, target_h=None):
    """Save image with optional resize, preserving aspect ratio."""
    if target_w and target_h:
        img = img.resize((target_w, target_h), Image.Resampling.LANCZOS)
    elif target_w:
        ratio = target_w / img.width
        img = img.resize((target_w, int(img.height * ratio)), Image.Resampling.LANCZOS)
    elif target_h:
        ratio = target_h / img.height
        img = img.resize((int(img.width * ratio), target_h), Image.Resampling.LANCZOS)
    path = os.path.join(RES, name)
    img.save(path, "PNG")
    print(f"  SAVED: {name}  ({img.size})")
    return img

def remove_white_bg(img, threshold=235):
    """Convert white/near-white pixels to transparent."""
    rgba = img.convert("RGBA")
    arr = np.array(rgba, dtype=np.float32)
    r, g, b, a = arr[:,:,0], arr[:,:,1], arr[:,:,2], arr[:,:,3]
    # White-ish: all channels high and roughly equal
    is_white = (r > threshold) & (g > threshold) & (b > threshold) & (np.abs(r-g) < 25) & (np.abs(g-b) < 25)
    # Soft edge: blend alpha based on how white the pixel is
    whiteness = np.minimum.reduce([r, g, b]) - 128
    alpha_reduce = np.clip(whiteness / (255 - threshold), 0, 1) * 255
    arr[:,:,3] = np.where(is_white, 0, np.maximum(a - alpha_reduce, 0))
    return Image.fromarray(arr.astype(np.uint8))

# ═══════════════════════════════════════════════════════════════
# LAYER 1: HOME BACKGROUND
# Source: Image 1 full screen minus nav bar  (best quality)
# ═══════════════════════════════════════════════════════════════
print("\n── LAYER 1: HOME BACKGROUND ──")
# Full sky hero from Image 1 (top to just above cards)
home_bg = im1.crop((0, 0, w1, 120))  # Top sky area
save(home_bg.resize((1080, 258), Image.Resampling.LANCZOS), "home_background.png")

# ═══════════════════════════════════════════════════════════════
# LAYER 2: NOTIFICATION ICON (bell)
# Source: Image 1, top-right corner
# ═══════════════════════════════════════════════════════════════
print("\n── LAYER 2: NOTIFICATION ICON ──")
bell = im1.crop((438, 36, 480, 78)).convert("RGBA")
# Upscale 4x for crispness
bell_hd = bell.resize((bell.width * 4, bell.height * 4), Image.Resampling.LANCZOS)
save(bell_hd.resize((96, 96), Image.Resampling.LANCZOS), "notification_icon.png")

# ═══════════════════════════════════════════════════════════════
# LAYER 3: EARTH GLOBE IN HANDS
# Source: Image 2 top-right panel (the hands-holding-earth illustration)
# ═══════════════════════════════════════════════════════════════
print("\n── LAYER 3: EARTH GLOBE ──")
# In Image 2 the Earth globe with hands is at approx x:800-1000, y:20-200
earth_raw = im2.crop((798, 18, 1010, 205))
earth_hd = earth_raw.resize((earth_raw.width * 2, earth_raw.height * 2), Image.Resampling.LANCZOS)
save(earth_hd, "earth_globe.png")

# ALSO: Earth+city hero from Image 1 (full width, includes city & forest flanks)
earth_hero = im1.crop((0, 110, w1, 302))
save(earth_hero.resize((1080, int(192 * 1080 / w1)), Image.Resampling.LANCZOS), "earth_city_forest_hero.png")

# ═══════════════════════════════════════════════════════════════
# LAYER 4: CHECK AQI BUTTON
# Source: Image 2, Buttons section
# ═══════════════════════════════════════════════════════════════
print("\n── LAYER 4: CHECK AQI BUTTON ──")
# In Image 2, "Check AQI" button is at approx x:210-446, y:218-278
btn_raw = im2.crop((210, 218, 446, 278))
btn_hd = btn_raw.resize((btn_raw.width * 2, btn_raw.height * 2), Image.Resampling.LANCZOS)
save(btn_hd, "check_aqi_button.png")

# Also create programmatically for clean rendering
W, H = 540, 112
btn_gen = Image.new("RGBA", (W, H), (0,0,0,0))
draw = ImageDraw.Draw(btn_gen)
for x in range(W):
    t = x / W
    r_c = int(22 + (12 - 22) * t)
    g_c = int(160 + (200 - 160) * t)
    b_c = int(60 + (80 - 60) * t)
    draw.rectangle([(x, 0), (x, H)], fill=(max(0,r_c), g_c, b_c, 255))
mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask).rounded_rectangle([(0,0),(W-1,H-1)], radius=H//2, fill=255)
btn_gen.putalpha(mask)
# Draw white check circle
cx2, cy2, cr2 = int(W * 0.13), H//2, 26
ImageDraw.Draw(btn_gen).ellipse([(cx2-cr2, cy2-cr2),(cx2+cr2, cy2+cr2)], fill=(255,255,255,230))
# Checkmark
pts = [(cx2-13, cy2+1),(cx2-4, cy2+10),(cx2+13, cy2-10)]
ImageDraw.Draw(btn_gen).line(pts, fill=(22,160,60), width=5)
save(btn_gen, "btn_check_aqi_pill.png")

# ═══════════════════════════════════════════════════════════════
# LAYER 5: AQI GAUGE
# Source: Image 2, left column (gauge box)
# ═══════════════════════════════════════════════════════════════
print("\n── LAYER 5: AQI GAUGE ──")
# In Image 2, gauge is at approx x:14-192, y:210-375
gauge_raw = im2.crop((14, 210, 194, 376))
gauge_hd = gauge_raw.resize((gauge_raw.width * 2, gauge_raw.height * 2), Image.Resampling.LANCZOS)
save(gauge_hd, "aqi_gauge.png")

# ═══════════════════════════════════════════════════════════════
# LAYER 6 & 7: POLLUTION & WEATHER ICONS
# Source: Image 2 indicator section + Image 1 (from card icons)
# ═══════════════════════════════════════════════════════════════
print("\n── LAYERS 6&7: POLLUTION & WEATHER ICONS ──")

# From Image 1 (actual cards, cleaner icons, better positioned)
# Card row 1: y=565-638; Row 2: y=643-715; Row 3: y=720-791
# Left col: x=16-246; Right col: x=256-486
# Icon occupies left ~45px of each card

icon_boxes_im1 = {
    "pm25_icon":     (28, 575, 82, 629),
    "pm10_icon":     (268, 575, 322, 629),
    "co2_icon":      (28, 653, 88, 707),
    "no2_icon":      (268, 653, 322, 707),
    "temperature_icon": (40, 728, 80, 788),
    "humidity_icon": (276, 728, 316, 788),
}

for name, box in icon_boxes_im1.items():
    crop = im1.crop(box).convert("RGBA")
    # 4x upscale then remove white bg
    hd = crop.resize((crop.width * 4, crop.height * 4), Image.Resampling.LANCZOS)
    hd_clean = remove_white_bg(hd, threshold=230)
    save(hd_clean.resize((96, 96), Image.Resampling.LANCZOS), f"{name}.png")

# ═══════════════════════════════════════════════════════════════
# LAYER 8: CITY FOREST BOTTOM LANDSCAPE
# Source: Image 1 (y: 790-920) — cleaner than Image 2 strip
# ═══════════════════════════════════════════════════════════════
print("\n── LAYER 8: CITY FOREST BOTTOM ──")
city_forest = im1.crop((0, 790, w1, 920))
save(city_forest.resize((1080, int(130 * 1080 / w1)), Image.Resampling.LANCZOS), "city_forest.png")
save(city_forest.resize((1080, int(130 * 1080 / w1)), Image.Resampling.LANCZOS), "city_forest_bottom_hero.png")

# Also crop the full Image 2 environment strip for city scene
env_strip = im2.crop((0, 575, 530, 682))
save(env_strip.resize((1080, int(env_strip.height * 1080 / env_strip.width)), Image.Resampling.LANCZOS), "city_forest_im2.png")

print("\n✅ All assets extracted and saved!")
