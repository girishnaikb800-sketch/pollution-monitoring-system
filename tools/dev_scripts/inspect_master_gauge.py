from PIL import Image
import os

ref_path = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794068162988_9cfc1db9.jpg'
art_dir = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8'
im = Image.open(ref_path)
w, h = im.size

# Gauge card is roughly x: 25..655, y: 345..555
gauge_card = im.crop((25, 345, 655, 555))
gauge_card.save(os.path.join(art_dir, 'master_gauge_card.png'))
print('Saved master_gauge_card.png', gauge_card.size)
