from PIL import Image

im = Image.open(r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable\btn_check_aqi_pill.png')
print('Pill button size:', im.size, im.mode)
# Let's check non-transparent pixels
alpha = im.split()[3]
bbox = alpha.getbbox()
print('Pill bounding box:', bbox)
crop = im.crop(bbox)
crop.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\tight_pill_btn.png')
print('Saved tight_pill_btn.png', crop.size)
