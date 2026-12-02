from PIL import Image

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793986731013_2841ec0f.jpg')
print('Image 2 size:', im.size)
# Let's save a reduced version or inspect grid
im.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\im2_full.png')
print('Saved im2_full.png')
