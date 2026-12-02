from PIL import Image
import numpy as np

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\master_gauge_card_crop.png")
arr = np.array(im)
w, h = im.size

# Find left-most and right-most points of the arc:
# Colored pixels: sat > 60
sat = np.max(arr[:, :, :3], axis=2).astype(float) - np.min(arr[:, :, :3], axis=2).astype(float)
# filter out leaves (leaves are at top-left x<150 and top-right x>w-150)
arc_mask = (sat > 60) & (arr[:, :, 1] > 80) # colored
ys, xs = np.where(arc_mask)

# filter xs between 80 and w-80
valid = (xs > 80) & (xs < w - 80) & (ys > 30)
arc_xs = xs[valid]
arc_ys = ys[valid]

print(f"Arc bounds: X=[{arc_xs.min()}, {arc_xs.max()}], Y=[{arc_ys.min()}, {arc_ys.max()}]")
print(f"Arc geometric center X: {(arc_xs.min() + arc_xs.max()) / 2:.1f}")

# And where is the silver hub cap?
# It's at (368.8, 331.8)!
# Why? Because in this illustration, the needle is attached at (368, 331), pointing to 50!
