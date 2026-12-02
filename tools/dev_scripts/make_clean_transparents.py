from PIL import Image, ImageDraw
import numpy as np
import os

ref_path = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794068162988_9cfc1db9.jpg'
out_dir = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable'
im = Image.open(ref_path)
w, h = im.size

# 1. Clean Bell with Circular White Background & 100% Transparent Corners
# In im: bell is at x: 575..665, y: 25..115 (size 90x90)
bell_crop = im.crop((575, 25, 665, 115)).convert('RGBA')
bw, bh = bell_crop.size
# Create circular mask:
circle_mask = Image.new('L', (bw, bh), 0)
draw = ImageDraw.Draw(circle_mask)
draw.ellipse([0, 0, bw, bh], fill=255)
bell_clean = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
bell_clean.paste(bell_crop, (0, 0), circle_mask)
bell_clean.save(os.path.join(out_dir, 'ic_bell_badge_clean.png'))
bell_clean.save(os.path.join(out_dir, 'ic_bell_badge.png'))
print('1. Saved ic_bell_badge.png with 100% transparent corners!')

# 2. Clean Leaves beside greeting (Zero white background, ONLY green leaves)
# In im: leaves are at x: 15..120, y: 15..110
leaves_crop = im.crop((15, 15, 120, 110)).convert('RGBA')
l_arr = np.array(leaves_crop)
# The leaves are green: (r < 140, g > 130, b < 100) or high green/red ratio
# Background is sky blue: (r > 150, g > 200, b > 230)
for y in range(l_arr.shape[0]):
    for x in range(l_arr.shape[1]):
        r, g, b, a = l_arr[y, x]
        # If pixel is sky-blue or whiteish, make transparent
        if (b > 180 and g > 180 and r > 120 and (b > g * 0.9 or r > 200)) or (r > 210 and g > 220 and b > 220):
            l_arr[y, x, 3] = 0
        elif g > r * 1.15 and g > b * 1.15 and g > 80:
            # Solid green leaf
            l_arr[y, x, 3] = 255
        elif g > 100 and (r < 160 and b < 160):
            # Anti-aliased leaf edge
            l_arr[y, x, 3] = 255
        else:
            # Check greenness
            if g < 110 or b > g:
                l_arr[y, x, 3] = 0

leaves_clean = Image.fromarray(l_arr)
leaves_clean.save(os.path.join(out_dir, 'ic_leaves_top_clean.png'))
leaves_clean.save(os.path.join(out_dir, 'ic_leaves_top.png'))
print('2. Saved ic_leaves_top.png with 100% transparent background!')

# 3. Clean Check AQI Pill Button (Zero square background corners, 100% transparent outside pill)
# In im: button is at x: 125..555, y: 248..332
btn_crop = im.crop((125, 248, 555, 332)).convert('RGBA')
btn_w, btn_h = btn_crop.size
# Create rounded pill mask (radius = btn_h / 2)
pill_mask = Image.new('L', (btn_w, btn_h), 0)
draw = ImageDraw.Draw(pill_mask)
draw.rounded_rectangle([0, 0, btn_w, btn_h], radius=int(btn_h / 2), fill=255)
btn_clean = Image.new('RGBA', (btn_w, btn_h), (0, 0, 0, 0))
btn_clean.paste(btn_crop, (0, 0), pill_mask)
btn_clean.save(os.path.join(out_dir, 'btn_check_aqi_master.png'))
btn_clean.save(os.path.join(out_dir, 'btn_check_aqi_pill.png'))
print('3. Saved btn_check_aqi_master.png with 100% transparent pill corners!')

# 4. Clean Decorative Leaves beside gauge (x: 55..140, y: 360..450 and x: 590..660, y: 370..455)
# Left leaf:
leaf_l = im.crop((55, 360, 140, 450)).convert('RGBA')
arr_l = np.array(leaf_l)
for y in range(arr_l.shape[0]):
    for x in range(arr_l.shape[1]):
        r, g, b, a = arr_l[y, x]
        if g > r * 1.1 and g > b * 1.1 and g > 70:
            arr_l[y, x, 3] = 255
        else:
            arr_l[y, x, 3] = 0
Image.fromarray(arr_l).save(os.path.join(out_dir, 'ic_gauge_leaf_left.png'))

# Right leaves:
leaf_r = im.crop((590, 370, 660, 455)).convert('RGBA')
arr_r = np.array(leaf_r)
for y in range(arr_r.shape[0]):
    for x in range(arr_r.shape[1]):
        r, g, b, a = arr_r[y, x]
        if g > r * 1.1 and g > b * 1.1 and g > 70:
            arr_r[y, x, 3] = 255
        else:
            arr_r[y, x, 3] = 0
Image.fromarray(arr_r).save(os.path.join(out_dir, 'ic_gauge_leaves_right.png'))
print('4. Saved side leaves with 100% transparency!')

# 5. Neon Database Icon (Vector / high-res database cylinder icon)
db_icon = Image.new('RGBA', (128, 128), (0, 0, 0, 0))
draw = ImageDraw.Draw(db_icon)
# Draw cylinder layers in vibrant cyan/emerald
# Top ellipse
draw.ellipse([24, 18, 104, 46], fill=(16, 185, 129, 255), outline=(5, 150, 105, 255), width=3)
# Middle body
draw.rectangle([24, 32, 104, 76], fill=(16, 185, 129, 255))
draw.line([(24, 32), (24, 76)], fill=(5, 150, 105, 255), width=3)
draw.line([(104, 32), (104, 76)], fill=(5, 150, 105, 255), width=3)
draw.ellipse([24, 62, 104, 90], fill=(16, 185, 129, 255), outline=(5, 150, 105, 255), width=3)
# Bottom body
draw.rectangle([24, 76, 104, 104], fill=(5, 150, 105, 255))
draw.line([(24, 76), (24, 104)], fill=(4, 120, 87, 255), width=3)
draw.line([(104, 76), (104, 104)], fill=(4, 120, 87, 255), width=3)
draw.ellipse([24, 90, 104, 118], fill=(5, 150, 105, 255), outline=(4, 120, 87, 255), width=3)
db_icon.save(os.path.join(out_dir, 'ic_neon_database.png'))
print('5. Saved ic_neon_database.png!')
