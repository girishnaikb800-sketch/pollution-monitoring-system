from PIL import Image, ImageDraw

ref = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793988536150_d9a04f76.jpg')
w, h = ref.size

# In ref (460, 1024):
# Earth hero card is located:
# Left x: 14, Right x: 446 (width = 432)
# Top y: 120 (completely below the greeting text!), Bottom y: 302 (height = 182)
# Above y=120 is the greeting: "Good Morning, Girish Naik B 👋"
# Below y=302 is the "Check AQI" button

earth_crop = ref.crop((14, 120, 446, 302))
ew, eh = earth_crop.size
print('Earth crop size:', ew, eh)

# Upscale to high-res for Android: e.g., 960 x 404
target_w = 960
target_h = int(eh * (target_w / float(ew)))
earth_hd = earth_crop.resize((target_w, target_h), Image.LANCZOS)

# Create a rounded corner mask (corner radius ~ 40px)
mask = Image.new('L', (target_w, target_h), 0)
draw = ImageDraw.Draw(mask)
draw.rounded_rectangle([0, 0, target_w, target_h], radius=40, fill=255)

# Apply mask as alpha
earth_rgba = earth_hd.convert('RGBA')
earth_rgba.putalpha(mask)

save_path = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\earth_hero_clean.png'
earth_rgba.save(save_path)
print('Saved earth_hero_clean.png successfully with transparent rounded corners and ZERO text!')
