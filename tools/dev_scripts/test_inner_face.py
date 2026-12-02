from PIL import Image
import numpy as np

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\exact_uploaded_aqi_card.png")
arr = np.array(im)

# Let's inspect the pixels inside the dial face:
# for example at x=463, y=180 (below the arc, above "AQI"):
print("Pixel above AQI (x=463, y=180):", arr[180, 463][:3])
print("Pixel left of needle (x=200, y=250):", arr[250, 200][:3])
print("Pixel right of 52 (x=600, y=280):", arr[280, 600][:3])
