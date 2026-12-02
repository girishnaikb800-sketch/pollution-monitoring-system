from PIL import Image
import numpy as np

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\exact_master_aqi_card.png")
arr = np.array(im)
w, h = im.size

# Only look at center region for arc
center_arr = arr[:, 140:500]
sat = np.max(center_arr[:, :, :3], axis=2).astype(float) - np.min(center_arr[:, :, :3], axis=2).astype(float)
colored_y, colored_x = np.where(sat > 60)
colored_x += 140

print(f"ARC ONLY bounds: X=[{colored_x.min()}, {colored_x.max()}], Y=[{colored_y.min()}, {colored_y.max()}]")
print(f"Arc width: {colored_x.max() - colored_x.min()}, height: {colored_y.max() - colored_y.min()}")
print(f"Center X: {(colored_x.min() + colored_x.max()) / 2}")

# Where is the bottom of the arc?
# Let's see the lowest Y of the arc on left and right ends:
left_end_y = colored_y[colored_x < colored_x.min() + 30]
right_end_y = colored_y[colored_x > colored_x.max() - 30]
print(f"Left end of arc Y range: {left_end_y.min()} to {left_end_y.max()}")
print(f"Right end of arc Y range: {right_end_y.min()} to {right_end_y.max()}")
print(f"Top of arc Y: {colored_y.min()}")

# What about the card itself? Where does the white card start and end vertically?
# Along column x=320:
col = arr[:, 320, :3]
white_y = np.where((col[:, 0] > 240) & (col[:, 1] > 240) & (col[:, 2] > 240))[0]
print(f"White card vertical range along center: {white_y.min()} to {white_y.max()}")

# Where is the text "AQI"?
# In center x around 320:
dark_y = np.where(np.mean(arr[:, 300:340, :3], axis=(1, 2)) < 100)[0]
print(f"Dark pixels in center (text) Y: {dark_y}")
