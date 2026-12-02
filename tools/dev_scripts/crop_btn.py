from PIL import Image

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793988536150_d9a04f76.jpg')
w, h = im.size
crop = im.crop((int(w * 0.15), int(h * 0.29), int(w * 0.85), int(h * 0.38)))
crop.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\inspect_check_aqi_btn.png')
print('Saved inspect_check_aqi_btn.png')
