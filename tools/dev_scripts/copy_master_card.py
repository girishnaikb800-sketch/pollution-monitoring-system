from PIL import Image, ImageDraw
import numpy as np

# Load the exact card with transparent corners
card = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\card_with_transparent_corners.png").convert("RGBA")
w, h = card.size

# Let's see: in card_with_transparent_corners:
# We want to keep:
# - Card border, corner leaves
# - Arc with all colors (Green, Lime, Yellow, Orange, Red, Maroon)
# - Radial divider lines
# - Blue inner arc line
# - Outer labels: "Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"
# - Scale numbers: 0, 50, 100, 200, 300, 400, 500
# - "AQI" text at top center

# Let's save this master card as drawable: `master_speedometer_card.png`!
# This gives the 100% pixel-perfect cluster the user asked for!
card.save(r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable\master_speedometer_card.png")
print("Saved master_speedometer_card.png to Android res/drawable!")
