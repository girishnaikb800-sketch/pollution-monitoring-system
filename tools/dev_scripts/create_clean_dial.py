from PIL import Image, ImageDraw
import numpy as np

card = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\card_with_transparent_corners.png").convert("RGBA")
w, h = card.size

# Let's inspect where the needle and "52" and "Good" pill are:
# Needle tip: around x=155, y=275
# Hub cap: cx=340, cy=318
# "52": x from 370 to 560, y from 265 to 335
# "Good" badge: x from 315 to 610, y from 340 to 385

# First let's extract the needle + hub cap before removing them!
needle_crop = card.crop((140, 260, 370, 340))
needle_crop.save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\needle_extracted.png")

# Now let's create a clean dial face where the inner area is clean white,
# but the arc, tick marks, numbers (0, 50, 100, 200, 300, 400, 500),
# outer labels ("Good", "Satisfactory", "Moderate", "Poor", "Very Poor", "Severe"),
# and "AQI" remain intact!
clean_dial = card.copy()
draw = ImageDraw.Draw(clean_dial)

# The inner area is bounded by the thin blue arc:
# Let's see: the needle, "52", and "Good" pill are all in the center region
# x between 150 and 650, y between 245 and 400 (well below the blue arc and tick marks!)
# Let's test filling just the needle, "52", and the badge with the clean white background color (#F8FAFC)
# Let's check the background color around the inner dial:
bg_color = (250, 252, 255, 255)

# Wait! Does the user want the exact cluster as in the image?
# Yes! And the image already has "52" and "Good"!
# Let's also check if we can have the clean dial version so it updates dynamically.
print("Needle crop saved.")
