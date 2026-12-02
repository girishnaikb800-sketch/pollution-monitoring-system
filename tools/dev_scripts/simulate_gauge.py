import math
from PIL import Image, ImageDraw, ImageFont
import numpy as np

# Simulate rendering AqiGaugeView
w, h = 460, 220
im = Image.new('RGBA', (w, h), (244, 249, 253, 255))
draw = ImageDraw.Draw(im)

cx, cy = w / 2, h / 2 + 10
radius = 80
stroke_w = 18

# Draw arc in small segments to simulate sweep gradient
start_angle = 145
sweep_angle = 250
num_steps = 250

colors = [
    (34, 197, 94),   # Green
    (132, 204, 22),  # Lime
    (250, 204, 21),  # Yellow
    (251, 146, 60),  # Orange
    (239, 68, 68),   # Red
    (236, 72, 153),  # Pink
    (168, 85, 247)   # Purple
]

def get_color(t):
    # t in [0, 1]
    n = len(colors) - 1
    idx = int(t * n)
    idx = min(idx, n - 1)
    frac = (t * n) - idx
    c1 = colors[idx]
    c2 = colors[idx + 1]
    r = int(c1[0] + (c2[0] - c1[0]) * frac)
    g = int(c1[1] + (c2[1] - c1[1]) * frac)
    b = int(c1[2] + (c2[2] - c1[2]) * frac)
    return (r, g, b, 255)

for i in range(num_steps):
    t = i / num_steps
    ang_deg = start_angle + t * sweep_angle
    ang_rad = math.radians(ang_deg)
    x = cx + radius * math.cos(ang_rad)
    y = cy + radius * math.sin(ang_rad)
    c = get_color(t)
    draw.ellipse([x - stroke_w/2, y - stroke_w/2, x + stroke_w/2, y + stroke_w/2], fill=c)

# Draw needle pointer dot at AQI 42 (fraction = 42/300 = 0.14)
frac = 42 / 300
ang = math.radians(start_angle + frac * sweep_angle)
nx = cx + radius * math.cos(ang)
ny = cy + radius * math.sin(ang)
# White pointer circle with dark border
draw.ellipse([nx - 9, ny - 9, nx + 9, ny + 9], fill=(255, 255, 255, 255), outline=(10, 37, 64, 255), width=2)

im.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\simulated_gauge.png')
print('Saved simulated_gauge.png')
