from PIL import Image
import numpy as np

master_path = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794068162988_9cfc1db9.jpg"
im = Image.open(master_path)
w, h = im.size

# Let's crop into 4 segments to clearly see:
# 1. Top greeting + Air quality card + Check AQI button
im.crop((0, 0, w, int(h * 0.35))).save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\seg1_top.png")

# 2. AQI card
im.crop((0, int(h * 0.32), w, int(h * 0.58))).save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\seg2_gauge.png")

# 3. The 6 cards
im.crop((0, int(h * 0.54), w, int(h * 0.88))).save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\seg3_cards.png")

# 4. Bottom nav
im.crop((0, int(h * 0.85), w, h)).save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\seg4_bottom.png")

print("Cropped segments 1-4")
