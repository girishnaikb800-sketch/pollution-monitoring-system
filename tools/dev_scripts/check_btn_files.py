from PIL import Image
import os

p1 = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable\check_aqi_button.png'
p2 = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable\btn_check_aqi_pill.png'

for p in [p1, p2]:
    if os.path.exists(p):
        im = Image.open(p)
        print(os.path.basename(p), im.size, im.mode)
