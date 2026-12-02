import os
from PIL import Image
import numpy as np

draw_dir = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable'
for name in ['pm25_icon.png', 'pm10_icon.png', 'co2_icon.png', 'no2_icon.png', 'temperature_icon.png', 'humidity_icon.png']:
    p = os.path.join(draw_dir, name)
    if os.path.exists(p):
        im = Image.open(p)
        arr = np.array(im)
        alpha = arr[:, :, 3]
        top_nonzero = np.count_nonzero(alpha[:15, :] > 10)
        bot_nonzero = np.count_nonzero(alpha[-15:, :] > 10)
        left_nonzero = np.count_nonzero(alpha[:, :15] > 10)
        right_nonzero = np.count_nonzero(alpha[:, -15:] > 10)
        print(f'{name}: edges nonzero: top={top_nonzero}, bot={bot_nonzero}, left={left_nonzero}, right={right_nonzero}')
