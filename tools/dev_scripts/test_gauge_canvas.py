import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Let's write a python test renderer to simulate the exact Canvas drawing of AqiGaugeView
w, h = 900, 560
im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
draw = ImageDraw.Draw(im)

# 1. Card background: white rounded rectangle with light blue stroke
card_rect = [10, 10, w - 10, h - 10]
# draw soft blue border
for i in range(4, 0, -1):
    alpha = int(40 / i)
    draw.rounded_rectangle([10 - i, 10 - i, w - 10 + i, h - 10 + i], radius=44 + i, outline=(190, 225, 250, alpha), width=1)
draw.rounded_rectangle(card_rect, radius=44, fill=(255, 255, 255, 255), outline=(195, 228, 250, 255), width=3)

# 2. Speedometer geometry
cx = w / 2.0
cy = h - 120.0
outer_r = 300.0
inner_r = 235.0
band_w = outer_r - inner_r

# Segments: 6 segments from 180° to 360°
# 0 to 50: 180 to 210
# 50 to 100: 210 to 240
# 100 to 200: 240 to 270
# 200 to 300: 270 to 300
# 300 to 400: 300 to 330
# 400 to 500: 330 to 360

colors = [
    (22, 163, 74),   # Green
    (132, 204, 22),  # Light Green / Lime
    (234, 179, 8),   # Yellow
    (249, 115, 22),  # Orange
    (220, 38, 38),   # Red
    (153, 27, 27)    # Dark Red / Maroon
]

labels = ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"]
scale_nums = ["0", "50", "100", "200", "300", "400", "500"]

# Draw curved color bands
mid_r = (outer_r + inner_r) / 2.0
for i in range(6):
    start_deg = 180.0 + i * 30.0
    end_deg = start_deg + 30.0
    # draw arc slice
    draw.arc([cx - outer_r, cy - outer_r, cx + outer_r, cy + outer_r],
             start=start_deg, end=end_deg, fill=colors[i], width=int(band_w))

im.save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\test_canvas_sim.png")
print("Saved test_canvas_sim.png")
