import os
from PIL import Image, ImageDraw, ImageFont

art_dir = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8"
img1_path = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793975206026_87576f7b.jpg"

im1 = Image.open(img1_path)
# In Image 1, Screen 1 (Home) is x: 0 to 205, y: 0 to 682
screen1_target = im1.crop((0, 0, 205, 682))
screen1_target.save(os.path.join(art_dir, "home_screen_target_image1.png"), "PNG")

print("Saved home_screen_target_image1.png in artifacts!")
