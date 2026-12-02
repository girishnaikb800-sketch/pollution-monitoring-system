import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Let's simulate a standard card on mobile:
# width = 360dp -> 720px (at 2x) or 1080px (at 3x).
# Let's use 720 x 440 px (aspect ratio ~1.64)
w, h = 720, 440
im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
draw = ImageDraw.Draw(im)

# 1. White rounded card
card_pad = 16
card_rect = [card_pad, card_pad, w - card_pad, h - card_pad]
draw.rounded_rectangle(card_rect, radius=36, fill=(255, 255, 255, 255), outline=(200, 229, 249, 255), width=3)

# 2. Geometric bounds:
# All elements must be strictly inside [card_pad + 12, card_pad + 12, w - card_pad - 12, h - card_pad - 12]
# Safe bounds: X in [28, 692], Y in [28, 412]

cx = w / 2.0
# Let's calculate cy and outerRadius so that:
# Top label (at cy - outerRadius - labelHeight) is >= 32
# Bottom of badge is <= 405
# Leftmost label (at cx - outerRadius - labelWidth) is >= 32
# Rightmost label (at cx + outerRadius + labelWidth) is <= 688

# Outer radius:
# Left/right constraint: cx - (outerRadius + 45) >= 32 => outerRadius <= 360 - 77 = 283
# Let's choose outerRadius = 240 px
outer_r = 230.0
band_thickness = 34.0
arc_r = outer_r - band_thickness / 2.0
inner_r = outer_r - band_thickness

# Top constraint: cy - outer_r - 28 >= 32 => cy >= 290
# Bottom constraint:
# cy = 300
cy = 295.0

print(f"Card safe bounds: X=[28, 692], Y=[28, 412]")
print(f"Arc top: {cy - outer_r}")
print(f"Arc bottom: {cy}")
print(f"Left end: {cx - outer_r}, Right end: {cx + outer_r}")

colors = [
    (22, 163, 74),   # Green
    (132, 204, 22),  # Lime
    (234, 179, 8),   # Yellow
    (249, 115, 22),  # Orange
    (220, 38, 38),   # Red
    (153, 27, 27)    # Maroon
]

labels = ["Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"]
scale_nums = ["0", "50", "100", "200", "300", "400", "500"]

# Draw 6 color bands
for i in range(6):
    start_deg = 180.0 + i * 30.0
    end_deg = start_deg + 30.0
    draw.arc([cx - outer_r, cy - outer_r, cx + outer_r, cy + outer_r],
             start=start_deg, end=end_deg, fill=colors[i], width=int(band_thickness))

# Draw white dividers
for i in range(1, 6):
    rad = math.radians(180.0 + i * 30.0)
    x1 = cx + inner_r * math.cos(rad)
    y1 = cy + inner_r * math.sin(rad)
    x2 = cx + outer_r * math.cos(rad)
    y2 = cy + outer_r * math.sin(rad)
    draw.line([(x1, y1), (x2, y2)], fill=(255, 255, 255), width=3)

# Inner blue line
draw.arc([cx - inner_r, cy - inner_r, cx + inner_r, cy + inner_r],
         start=180, end=360, fill=(96, 165, 250), width=2)

# Check bounds of labels
for i in range(6):
    mid_deg = 180.0 + i * 30.0 + 15.0
    rad = math.radians(mid_deg)
    lr = outer_r + 20.0
    lx = cx + lr * math.cos(rad)
    ly = cy + lr * math.sin(rad)
    print(f"Label '{labels[i]}' center: ({lx:.1f}, {ly:.1f})")

# Badge at bottom
badge_y = cy + 40.0
badge_h = 38.0
badge_w = 140.0
print(f"Badge bottom Y: {badge_y + badge_h} (safe <= 412: {badge_y + badge_h <= 412})")

im.save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\test_safe_speedometer.png")
print("Saved test_safe_speedometer.png successfully!")
