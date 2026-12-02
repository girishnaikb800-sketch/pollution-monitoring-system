from PIL import Image
import numpy as np

for name in ['bg_top', 'bg_mid', 'bg_bot']:
    im = Image.open(rf'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\{name}.png')
    arr = np.array(im)
    print(name, 'shape:', arr.shape, 'mean color:', arr.mean(axis=(0, 1)))
