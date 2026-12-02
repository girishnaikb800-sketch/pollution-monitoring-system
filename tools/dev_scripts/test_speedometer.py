import math
from PIL import Image, ImageDraw

w, h = 600, 220
im = Image.new('RGBA', (w, h), (255, 255, 255, 255))
draw = ImageDraw.Draw(im)

cx = w / 2.0
cy = h - 50.0  # Base of speedometer arch
radius = 110.0
stroke_w = 16.0

# 180 deg speedometer arch (from 180 to 360)
start_angle = 180.0
sweep_angle = 180.0
steps = 200

colors = [
    (34, 197, 94),   # Green
    (132, 204, 22),  # Lime
    (250, 204, 21),  # Yellow
    (251, 146, 60),  # Orange
    (239, 68, 68),   # Red
    (217, 70, 239),  # Magenta
    (168, 85, 247)   # Purple
]

def get_c(t):
    n = len(colors) - 1
    idx = int(t * n)
    idx = min(idx, n - 1)
    frac = (t * n) - idx
    c1, c2 = colors[idx], colors[idx + 1]
    return (
        int(c1[0] + (c2[0] - c1[0]) * frac),
        int(c1[1] + (c2[1] - c1[1]) * frac),
        int(c1[2] + (c2[2] - c1[2]) * frac),
        255
    )

for i in range(steps + 1):
    t = i / float(steps)
    ang = math.radians(start_angle + t * sweep_angle)
    x = cx + radius * math.cos(ang)
    y = cy + radius * math.sin(ang)
    draw.ellipse([x - stroke_w/2, y - stroke_w/2, x + stroke_w/2, y + stroke_w/2], fill=get_c(t))

# Needle dot at 52 (frac = 52 / 300 = ~0.173)
ang_52 = math.radians(180 + 0.173 * 180)
nx = cx + radius * math.cos(ang_52)
ny = cy + radius * math.sin(ang_52)
draw.ellipse([nx - 9, ny - 9, nx + 9, ny + 9], fill=(255, 255, 255, 255), outline=(21, 128, 61, 255), width=3)

im.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\simulated_speedometer.png')
print('Saved simulated_speedometer.png')
