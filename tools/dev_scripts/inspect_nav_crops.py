from PIL import Image

for name in ['nav_home', 'nav_map', 'nav_pred', 'nav_hist', 'nav_prof']:
    im = Image.open(rf'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\{name}.png')
    print(name, im.size)
