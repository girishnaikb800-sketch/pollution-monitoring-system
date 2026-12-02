from PIL import Image
import numpy as np

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\master_gauge_card_crop.png")
w, h = im.size
print(f"Crop size: {w}x{h}")

# Let's find the center pivot of the needle
# The needle pivot has a silver/chrome cap:
# Let's find pixels near the center that have the chrome cap (silver/gray circular region)
# Let's inspect the region x: [300, 450], y: [250, 400]
crop_center = im.crop((250, 250, 500, 450))
crop_center.save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\inspect_hub_cap.png")
print("Saved inspect_hub_cap.png")
