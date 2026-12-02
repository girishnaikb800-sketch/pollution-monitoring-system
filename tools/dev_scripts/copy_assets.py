import shutil, os

art_dir = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8'
draw_dir = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable'

# 1. Background
src_bg = os.path.join(art_dir, 'home_continuous_bg.png')
shutil.copy2(src_bg, os.path.join(draw_dir, 'home_continuous_bg.png'))
shutil.copy2(src_bg, os.path.join(draw_dir, 'home_background.png'))
print('Copied continuous background!')

# 2. Earth Hero clean
src_earth = os.path.join(art_dir, 'earth_hero_clean.png')
shutil.copy2(src_earth, os.path.join(draw_dir, 'earth_hero_clean.png'))
shutil.copy2(src_earth, os.path.join(draw_dir, 'earth_city_forest_hero.png'))
print('Copied clean earth hero!')
