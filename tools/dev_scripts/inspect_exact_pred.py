from PIL import Image
import numpy as np

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\exact_pred_icon.png')
arr = np.array(im)
# Find white pixels (the icon is white on dark navy background)
white_pts = []
for y in range(im.size[1]):
    for x in range(im.size[0]):
        r, g, b = arr[y, x][:3]
        if r > 180 and g > 180 and b > 180:
            white_pts.append((x, y))

print('White pixel count:', len(white_pts))
if white_pts:
    min_x = min(p[0] for p in white_pts)
    max_x = max(p[0] for p in white_pts)
    min_y = min(p[1] for p in white_pts)
    max_y = max(p[1] for p in white_pts)
    print(f'Icon bounds: [{min_x}, {max_x}], [{min_y}, {max_y}]')
