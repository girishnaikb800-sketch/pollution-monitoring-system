from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import os

ref_path = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794068162988_9cfc1db9.jpg'
out_dir = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable'
im = Image.open(ref_path)
w, h = im.size

target_w, target_h = 1080, 2200

# 1. Base gradient:
# Top: [175, 225, 255] (light sky blue)
# Mid: [220, 242, 255] (soft light sky)
# Bot: [200, 235, 255] (soft sky above curves)
arr = np.zeros((target_h, target_w, 3), dtype=np.uint8)
c_top = np.array([170, 222, 255], dtype=float)
c_mid = np.array([220, 243, 255], dtype=float)
c_bot = np.array([195, 235, 255], dtype=float)

for y in range(target_h):
    if y < 800:
        t = y / 800.0
        c = c_top * (1 - t) + c_mid * t
    else:
        t = (y - 800.0) / (target_h - 800.0)
        c = c_mid * (1 - t) + c_bot * t
    arr[y, :] = c.astype(np.uint8)

bg = Image.fromarray(arr)

# 2. Extract bottom waves from reference image:
# In im (682, 1024), bottom waves are from y=830 to 925
waves = im.crop((0, 830, w, 925))
# Scale waves to target_w, height ~ 260px
waves_scaled = waves.resize((target_w, 260), Image.LANCZOS)
# Paste at bottom of background:
bg.paste(waves_scaled, (0, target_h - 260))

# 3. Floating decorative leaves from reference:
# Top-left leaves (x: 10..120, y: 15..115)
tl_leaves = im.crop((10, 15, 120, 115))
# Remove light background to make transparent
tl_arr = np.array(tl_leaves.convert('RGBA'))
for y in range(tl_arr.shape[0]):
    for x in range(tl_arr.shape[1]):
        r, g, b, a = tl_arr[y, x]
        if r > 150 and g > 200 and b > 230:
            tl_arr[y, x, 3] = 0
tl_clean = Image.fromarray(tl_arr)
tl_clean.save(os.path.join(out_dir, 'ic_top_left_leaves_clean.png'))

# Save continuous background
bg_path = os.path.join(out_dir, 'bg_master_continuous.png')
bg.save(bg_path, quality=95)
# Also overwrite home_continuous_bg.png and home_background.png
bg.save(os.path.join(out_dir, 'home_continuous_bg.png'), quality=95)
bg.save(os.path.join(out_dir, 'home_background.png'), quality=95)
print('Saved bg_master_continuous.png successfully!')
