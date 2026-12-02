from PIL import Image
import numpy as np

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\exact_uploaded_aqi_card.png")
w, h = im.size
print(f"Card size: {w}x{h}")

# In exact_uploaded_aqi_card:
# The arc has outer labels:
# "Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"
# The scale numbers: 0, 50, 100, 200, 300, 400, 500
# Center text: "AQI"
# Below AQI: "52"
# Below 52: "Good" pill
# Left of 52: red needle pointing to 50
