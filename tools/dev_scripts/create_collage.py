from PIL import Image
import os

draw_dir = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable'
art_dir = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8'

icons = ['pm25_icon.png', 'pm10_icon.png', 'co2_icon.png', 'no2_icon.png', 'temperature_icon.png', 'humidity_icon.png']
# Create a collage: 2 rows of 3 icons on white background
canvas = Image.new('RGBA', (192 * 3, 192 * 2), (255, 255, 255, 255))
for i, name in enumerate(icons):
    p = os.path.join(draw_dir, name)
    im = Image.open(p)
    x = (i % 3) * 192
    y = (i // 3) * 192
    canvas.paste(im, (x, y), im)

canvas.save(os.path.join(art_dir, 'current_icons_collage.png'))
print('Saved current_icons_collage.png')
