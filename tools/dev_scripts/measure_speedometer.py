from PIL import Image
import numpy as np

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\master_gauge_card_crop.png")
arr = np.array(im)

# In inspect_hub_cap: x from 250 to 500, y from 250 to 450
# Let's find the silver cap: it has high brightness in gray (R~G~B > 180 and saturation < 25)
# surrounded by a dark navy/black circle (brightness < 60)
sub = arr[250:450, 250:500]
r, g, b = sub[:, :, 0].astype(float), sub[:, :, 1].astype(float), sub[:, :, 2].astype(float)
sat = np.max(sub[:, :, :3], axis=2) - np.min(sub[:, :, :3], axis=2)
dark = np.mean(sub[:, :, :3], axis=2) < 60
silver = (r > 160) & (g > 160) & (b > 160) & (sat < 20)

# Center of silver cap
y_idx, x_idx = np.where(silver)
cx = 250 + np.mean(x_idx)
cy = 250 + np.mean(y_idx)
print(f"Pivot Center: cx={cx:.1f}, cy={cy:.1f}")

# Now let's find the radius to the outer edge of the colored arch:
# Look along vertical line going up from cx: y from 0 to cy
col = arr[0:int(cy), int(cx), :3]
# Arc top is where color is bright yellow (sat > 60)
top_y = np.where(np.max(col, axis=1) - np.min(col, axis=1) > 60)[0]
print(f"Arc top Y range: {top_y.min()} to {top_y.max()}")
arc_outer_r = cy - top_y.min()
arc_inner_r = cy - top_y.max()
print(f"Arc outer radius: {arc_outer_r:.1f}, inner radius: {arc_inner_r:.1f}, thickness: {arc_outer_r - arc_inner_r:.1f}")
