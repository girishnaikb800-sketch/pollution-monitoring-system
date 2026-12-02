from PIL import Image
import os, glob

user_dir = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded'
for p in glob.glob(os.path.join(user_dir, '*.*')):
    if p.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        try:
            im = Image.open(p)
            print(os.path.basename(p), im.size, im.mode)
        except Exception as e:
            pass
