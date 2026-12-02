from PIL import Image

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\inspect_earth_hero.png')
w, h = im.size
top = im.crop((0, 0, w, 100))
top.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\earth_hero_top_100.png')
print('Saved earth_hero_top_100.png')
