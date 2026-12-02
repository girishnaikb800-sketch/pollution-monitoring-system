from PIL import Image

im2 = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793986731013_2841ec0f.jpg')
w, h = im2.size
# Crop 4 quadrants or sections:
# Top-left, top-right, bottom-left, bottom-right
im2.crop((0, 0, w//2, h//2)).save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\im2_tl.png')
im2.crop((w//2, 0, w, h//2)).save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\im2_tr.png')
im2.crop((0, h//2, w//2, h)).save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\im2_bl.png')
im2.crop((w//2, h//2, w, h)).save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\im2_br.png')
print('Cropped 4 quadrants')
