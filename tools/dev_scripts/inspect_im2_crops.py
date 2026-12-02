from PIL import Image
import os

art_dir = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8'
for f in ['im2_pm25.png', 'im2_pm10.png', 'im2_co2.png', 'im2_no2.png', 'im2_temp.png', 'im2_humidity.png']:
    p = os.path.join(art_dir, f)
    if os.path.exists(p):
        im = Image.open(p)
        print(f, im.size, im.mode)
