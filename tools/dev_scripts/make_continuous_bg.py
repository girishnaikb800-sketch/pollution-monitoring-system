from PIL import Image, ImageFilter
import numpy as np

# Load the approved reference image
ref = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793988536150_d9a04f76.jpg')
w, h = ref.size
print('Reference image size:', w, h)

# We want a continuous background of size (1080, 2200)
bg_w, bg_h = 1080, 2200
bg = Image.new('RGB', (bg_w, bg_h), (214, 241, 254))

# 1. Top section: Sky with leaves, clouds, birds
# In ref, top sky is from y=0 to y=120 (before greeting text)
# And the leaves on top-left (x: 0..120, y: 0..200) and top-right (x: 340..460, y: 0..200)
# Let's upscale ref to 1080 width
scale = bg_w / w
ref_scaled = ref.resize((bg_w, int(h * scale)), Image.LANCZOS)
rw, rh = ref_scaled.size
print('Scaled ref size:', rw, rh)

# 2. Bottom scenery: City skyline + green forest + wind turbines
# In ref, bottom scenery is from y=790 to 925 (above nav bar at 925)
# In scaled ref, this corresponds to y=int(790*scale) to int(925*scale)
y_bot_start = int(790 * scale)
y_bot_end = int(925 * scale)
bot_scenery = ref_scaled.crop((0, y_bot_start, rw, y_bot_end))
# Resize bot_scenery height to around 480px at the bottom of our canvas
bot_scenery = bot_scenery.resize((bg_w, 480), Image.LANCZOS)

# 3. Top sky with leaves:
# In ref, y=0 to y=110 has the sky and corner leaves.
# Let's take y=0 to y=150
top_sky = ref_scaled.crop((0, 0, rw, int(150 * scale)))
# Inpaint any greeting text in the center:
# The greeting text in top_sky is in center (x from 250 to 830, y from 60 to 280)
# In ref_scaled, top sky background color is sky blue: [40, 155, 235] to [120, 200, 255]
top_arr = np.array(top_sky)
# We can fill the center text area with smooth sky blue gradient
for y in range(top_arr.shape[0]):
    # Sample clean sky from left (x=160) and right (x=920)
    left_c = top_arr[y, 160].astype(float)
    right_c = top_arr[y, 920].astype(float)
    for x in range(160, 920):
        t = (x - 160) / (920 - 160)
        c = left_c * (1 - t) + right_c * t
        top_arr[y, x] = c.astype(np.uint8)

clean_top = Image.fromarray(top_arr)
# Resize clean_top height to 380px
clean_top = clean_top.resize((bg_w, 380), Image.LANCZOS)

# 4. Fill the entire canvas with a beautiful, seamless vertical gradient
# from top sky blue (30, 150, 240) -> soft mid sky (214, 241, 254) -> soft horizon (200, 235, 252)
c_top = np.array([30, 150, 240], dtype=float)
c_mid = np.array([214, 241, 254], dtype=float)
c_bot = np.array([190, 232, 252], dtype=float)

canvas_arr = np.zeros((bg_h, bg_w, 3), dtype=np.uint8)
for y in range(bg_h):
    if y < 600:
        t = y / 600.0
        c = c_top * (1 - t) + c_mid * t
    else:
        t = (y - 600.0) / (bg_h - 600.0)
        c = c_mid * (1 - t) + c_bot * t
    canvas_arr[y, :] = c.astype(np.uint8)

bg = Image.fromarray(canvas_arr)

# Paste clean_top at (0, 0)
bg.paste(clean_top, (0, 0))

# Smoothly blend the transition between clean_top and mid gradient
# y from 300 to 380
blend_h = 80
for i in range(blend_h):
    alpha = i / float(blend_h)
    y = 380 - blend_h + i
    row_top = np.array(clean_top)[380 - blend_h + i]
    row_mid = canvas_arr[y]
    blended = (row_top * (1 - alpha) + row_mid * alpha).astype(np.uint8)
    bg.paste(Image.fromarray(blended.reshape(1, bg_w, 3)), (0, y))

# Paste bottom scenery at bottom: y = bg_h - 480
y_bot_paste = bg_h - 480
bg.paste(bot_scenery, (0, y_bot_paste))

# Blend transition above bottom scenery (sky to skyline):
for i in range(60):
    alpha = i / 60.0
    y = y_bot_paste + i
    row_sky = canvas_arr[y]
    row_bot = np.array(bot_scenery)[i]
    blended = (row_sky * (1 - alpha) + row_bot * alpha).astype(np.uint8)
    bg.paste(Image.fromarray(blended.reshape(1, bg_w, 3)), (0, y))

bg_path = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\home_continuous_bg.png'
bg.save(bg_path, quality=95)
print('Saved home_continuous_bg.png successfully!')
