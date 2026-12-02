from PIL import Image
import numpy as np

strip = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\icons_strip_preview.png')
w, h = strip.size
names = ['PM2.5 (blue)', 'PM10 (orange)', 'CO2 (green)', 'NO2 (purple)', 'Temp (red)', 'Humidity (blue drop)']

for i, name in enumerate(names):
    crop = strip.crop((i * 192, 0, (i + 1) * 192, 192))
    arr = np.array(crop)
    # Find non-white pixels
    non_white = []
    for y in range(192):
        for x in range(192):
            r, g, b, a = arr[y, x]
            if not (r > 240 and g > 240 and b > 240):
                non_white.append((r, g, b))
    if non_white:
        avg_r = int(np.mean([p[0] for p in non_white]))
        avg_g = int(np.mean([p[1] for p in non_white]))
        avg_b = int(np.mean([p[2] for p in non_white]))
        print(f'{name}: avg colored pixel=({avg_r}, {avg_g}, {avg_b}), count={len(non_white)}')
    else:
        print(f'{name}: EMPTY!')
