import os
import glob
import numpy as np
from PIL import Image

drawable_dir = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable"

for name in ["master_ic_co2.png", "master_ic_hum.png", "master_ic_no2.png", "master_ic_pm10.png", "master_ic_pm25.png", "master_ic_temp.png"]:
    f = os.path.join(drawable_dir, name)
    im = Image.open(f).convert("RGBA")
    arr = np.array(im, dtype=np.float32)
    
    # Calculate distance from white/light background
    # Background in the card is white/light pastel (R > 230, G > 230, B > 230)
    # The actual icon contents have rich saturated colors:
    # - PM2.5: bright blue circles
    # - PM10: bright orange/amber sun dots
    # - CO2: vivid green cloud
    # - NO2: vibrant purple molecule
    # - Temp: bright red/orange thermometer
    # - Hum: rich cyan/blue water drop
    
    # High brightness threshold
    brightness = (arr[:, :, 0] + arr[:, :, 1] + arr[:, :, 2]) / 3.0
    
    # Saturation
    max_c = np.maximum(np.maximum(arr[:, :, 0], arr[:, :, 1]), arr[:, :, 2])
    min_c = np.minimum(np.minimum(arr[:, :, 0], arr[:, :, 1]), arr[:, :, 2])
    diff_c = max_c - min_c
    
    # Where brightness is very high and color difference is very low -> card background
    # Smooth alpha feathering
    alpha = np.ones((im.height, im.width), dtype=np.float32) * 255.0
    
    for y in range(im.height):
        for x in range(im.width):
            b = brightness[y, x]
            d = diff_c[y, x]
            
            # If bright and neutral
            if b > 240 and d < 20:
                alpha[y, x] = 0
            elif b > 215 and d < 30:
                # Feathering transition
                factor = (b - 215.0) / 25.0
                alpha[y, x] = max(0.0, 255.0 * (1.0 - factor))
            else:
                alpha[y, x] = 255.0
                
    arr[:, :, 3] = alpha
    res_im = Image.fromarray(arr.astype(np.uint8), mode="RGBA")
    res_im.save(f)
    print(f"Processed {name}: RGBA with transparent background saved!")

