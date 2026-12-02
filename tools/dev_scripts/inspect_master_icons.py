import os
import glob
import numpy as np
from PIL import Image

drawable_dir = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable"

for f in glob.glob(os.path.join(drawable_dir, "master_ic*.png")):
    im = Image.open(f).convert("RGBA")
    arr = np.array(im, dtype=np.float32)
    
    # In the master cards, the background was white or very pale blue/gray (R>235, G>235, B>235 or similar)
    # Let's inspect corners
    c_tl = arr[0, 0]
    c_br = arr[-1, -1]
    print(os.path.basename(f), "Corner TL:", c_tl[:3], "BR:", c_br[:3])
