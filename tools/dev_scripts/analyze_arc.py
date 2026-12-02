from PIL import Image
import numpy as np

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\inspect_aqi_card.png')
w, h = im.size

# Find arc endpoints and top peak
# Pixels that are colorful (rainbow):
# Let's find bounding box of colorful arc
arr = np.array(im)
colorful = []
for y in range(h):
    for x in range(w):
        r, g, b = arr[y, x][:3]
        # Rainbow colors have high saturation
        mx = max(r, g, b)
        mn = min(r, g, b)
        if mx - mn > 40 and mx > 120 and (y < h * 0.9):
            colorful.append((x, y))

xs = [p[0] for p in colorful]
ys = [p[1] for p in colorful]
print(f'Rainbow arc bounding box: x in [{min(xs)}, {max(xs)}], y in [{min(ys)}, {max(ys)}]')
print(f'Arc width: {max(xs)-min(xs)}, Arc height: {max(ys)-min(ys)}')
print(f'Center x: {(min(xs)+max(xs))/2}')
