import os
import glob
import numpy as np
from PIL import Image

drawable_dir = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable"

for name in ["ic_bell_badge.png", "ic_leaves_top.png", "btn_check_aqi_master.png", "ic_gauge_leaf_left.png", "ic_gauge_leaves_right.png", "ic_neon_database.png"]:
    f = os.path.join(drawable_dir, name)
    if os.path.exists(f):
        im = Image.open(f)
        print(name, im.size, im.mode, "has_alpha:", "A" in im.getbands())
        if "A" in im.getbands():
            arr = np.array(im)
            print("  Alpha corners:", arr[0,0,3], arr[0,-1,3], arr[-1,0,3], arr[-1,-1,3])
