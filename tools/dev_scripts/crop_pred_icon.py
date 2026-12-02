from PIL import Image

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\nav_pred.png')
# The icon is in the upper part of nav_pred.png
ic = im.crop((20, 10, 72, 60))
ic.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\exact_pred_icon.png')
print('Saved exact_pred_icon.png', ic.size)
