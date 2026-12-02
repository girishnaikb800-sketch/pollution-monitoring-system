from PIL import Image
import os

draw_dir = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable'

files = [
    'home_background.png',
    'earth_city_forest_hero.png',
    'city_forest.png',
    'city_skyline_footer.png',
    'city_forest_bottom.png',
    'earth_globe.png',
    'earth_globe_hands.png',
    'home_full_bg.png',
    'home_screen_bg.png'
]

for f in files:
    p = os.path.join(draw_dir, f)
    if os.path.exists(p):
        im = Image.open(p)
        print(f, im.size, im.mode)
    else:
        print(f, 'DOES NOT EXIST')
