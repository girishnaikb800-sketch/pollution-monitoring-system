from PIL import Image
import numpy as np

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\city_forest_top_100.png')
# Check if there are dark blue pixels in the top of city_forest (text like Temp, Humidity)
arr = np.array(im)
dark_blue_pts = []
for y in range(im.size[1]):
    for x in range(im.size[0]):
        r, g, b = arr[y, x][:3]
        if r < 40 and g < 60 and b < 100:
            dark_blue_pts.append((x, y))

print('Dark blue text pixels in city_forest top 100:', len(dark_blue_pts))
