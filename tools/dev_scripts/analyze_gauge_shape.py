from PIL import Image
import numpy as np

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\master_gauge_card.png')
w, h = im.size
arr = np.array(im)

# Let's find pixels belonging to the rainbow arc
# Rainbow colors: saturated colors (max - min > 50)
arc_pixels = []
for y in range(h):
    for x in range(w):
        r, g, b = arr[y, x][:3]
        if max(r, g, b) - min(r, g, b) > 50 and max(r, g, b) > 100:
            arc_pixels.append((x, y))

xs = [p[0] for p in arc_pixels]
ys = [p[1] for p in arc_pixels]
print(f'Arc bounds: x=[{min(xs)}, {max(xs)}], y=[{min(ys)}, {max(ys)}]')
cx = (min(xs) + max(xs)) / 2.0
print(f'Center X: {cx}, Arc Width: {max(xs) - min(xs)}')

# Check the two bottom ends of the arc:
# Find leftmost pixel and rightmost pixel
left_pt = min(arc_pixels, key=lambda p: p[0])
right_pt = max(arc_pixels, key=lambda p: p[0])
top_pt = min(arc_pixels, key=lambda p: p[1])
print(f'Leftmost point: {left_pt}')
print(f'Rightmost point: {right_pt}')
print(f'Topmost point: {top_pt}')

# Radius is approximately (right_pt[0] - left_pt[0]) / 2
radius = (right_pt[0] - left_pt[0]) / 2.0
# Center Y is approximately top_pt[1] + radius:
cy = top_pt[1] + radius
print(f'Estimated Center: ({cx}, {cy}), Estimated Radius: {radius}')
# Check angle of left_pt and right_pt relative to (cx, cy)
import math
left_ang = math.degrees(math.atan2(left_pt[1] - cy, left_pt[0] - cx))
right_ang = math.degrees(math.atan2(right_pt[1] - cy, right_pt[0] - cx))
print(f'Left angle: {left_ang} deg, Right angle: {right_ang} deg')
