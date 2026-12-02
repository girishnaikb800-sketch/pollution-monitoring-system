from PIL import Image
import numpy as np

for name in ['im1_pm25', 'im1_pm10', 'im1_co2', 'im1_no2', 'im1_temp', 'im1_hum']:
    im = Image.open(rf'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\{name}.png')
    arr = np.array(im)
    # The card background is around (240-255, 245-255, 255)
    # Let's find pixels where color differs significantly from white/light-blue
    mask = []
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b = arr[y, x][:3]
            # If distance from card bg (245, 250, 255) > 40
            dist = np.sqrt((r-245)**2 + (g-250)**2 + (b-255)**2)
            if dist > 40:
                mask.append((x, y))
    if mask:
        min_x = min(p[0] for p in mask)
        max_x = max(p[0] for p in mask)
        min_y = min(p[1] for p in mask)
        max_y = max(p[1] for p in mask)
        print(f'{name}: icon bounds x=[{min_x}, {max_x}], y=[{min_y}, {max_y}], w={max_x-min_x}, h={max_y-min_y}')
    else:
        print(f'{name}: NO ICON FOUND')
