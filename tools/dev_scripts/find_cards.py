from PIL import Image
import numpy as np

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794068162988_9cfc1db9.jpg")
w, h = im.size
arr = np.array(im)

# Look for the card boundaries:
# In column 50, where does it turn white?
col = arr[:, 50, :3]
is_white = (col[:, 0] > 245) & (col[:, 1] > 245) & (col[:, 2] > 245)

# Find connected white regions
from scipy.ndimage import label
labeled, num = label(is_white)
for i in range(1, num + 1):
    ys = np.where(labeled == i)[0]
    print(f"White card {i}: Y range {ys.min()} to {ys.max()} (height {len(ys)})")
