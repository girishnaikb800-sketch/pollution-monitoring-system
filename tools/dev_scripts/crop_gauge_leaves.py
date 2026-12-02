from PIL import Image
import os

ref_path = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794068162988_9cfc1db9.jpg'
out_dir = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable'
im = Image.open(ref_path)

# Left leaf beside gauge:
im.crop((55, 360, 145, 455)).save(os.path.join(out_dir, 'ic_gauge_leaf_left.png'))
# Right leaves beside gauge:
im.crop((585, 370, 660, 460)).save(os.path.join(out_dir, 'ic_gauge_leaves_right.png'))
print('Cropped side leaves!')
