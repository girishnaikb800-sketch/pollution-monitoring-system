from PIL import Image

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793988536150_d9a04f76.jpg')
w, h = im.size
# Bottom nav is from y = 0.90 to 1.0
nav = im.crop((0, int(h * 0.90), w, h))
nav.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\nav_bar_approved.png')
print('Saved nav_bar_approved.png', nav.size)

# Crop each of the 5 nav items:
# Width is 460. Each item is ~92 px wide.
for i, name in enumerate(['nav_home', 'nav_map', 'nav_pred', 'nav_hist', 'nav_prof']):
    x1 = int(i * (w / 5.0))
    x2 = int((i + 1) * (w / 5.0))
    item = nav.crop((x1, 0, x2, nav.size[1]))
    item.save(rf'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\{name}.png')
    print(name, x1, x2)
