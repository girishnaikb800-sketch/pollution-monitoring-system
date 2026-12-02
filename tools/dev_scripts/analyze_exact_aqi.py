from PIL import Image
import numpy as np

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\exact_master_aqi_card.png")
w, h = im.size
print("Card width:", w, "height:", h)

# Let's find the card's inner background and elements
# Let's check horizontal slice through center (y = h // 2)
# and vertical slice through center (x = w // 2)
arr = np.array(im)
print("Center pixel RGB (x=w//2, y=h//2):", arr[h//2, w//2][:3])
print("Top-left pixel RGB:", arr[5, 5][:3])

# Let's see the colors in the arc
# Find colored pixels (saturation > 50)
sat = np.max(arr[:, :, :3], axis=2).astype(float) - np.min(arr[:, :, :3], axis=2).astype(float)
colored_y, colored_x = np.where(sat > 60)
print(f"Colored arc pixel bounds: X=[{colored_x.min()}, {colored_x.max()}], Y=[{colored_y.min()}, {colored_y.max()}]")
print(f"Arc width: {colored_x.max() - colored_x.min()}, height: {colored_y.max() - colored_y.min()}")
print(f"Center X of arc: {(colored_x.min() + colored_x.max()) / 2}")
print(f"Ratio of arc height to width: {(colored_y.max() - colored_y.min()) / (colored_x.max() - colored_x.min())}")

# Let's find the dark text pixels (brightness < 60) in the center
brightness = np.mean(arr[:, :, :3], axis=2)
text_y, text_x = np.where((brightness < 70) & (arr[:, :, 3] == 255 if arr.shape[2] == 4 else True))
print(f"Dark text bounds: X=[{text_x.min()}, {text_x.max()}], Y=[{text_y.min()}, {text_y.max()}]")

# Let's save an annotated slice
