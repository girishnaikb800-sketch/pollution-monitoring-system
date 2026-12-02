from PIL import Image

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\inspect_home_full_bg.png')
w, h = im.size
print('Width:', w, 'Height:', h)
# Check top 300px, middle 300px, bottom 300px
im.crop((0, 0, w, 300)).save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\bg_top.png')
im.crop((0, h//2 - 150, w, h//2 + 150)).save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\bg_mid.png')
im.crop((0, h - 400, w, h)).save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\bg_bot.png')
print('Saved crops')
