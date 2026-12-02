from PIL import Image
import numpy as np

card = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\exact_uploaded_aqi_card.png").convert("RGBA")
w, h = card.size
print(f"Card size: {w}x{h}")

# 1. First, make the corners outside the card transparent!
# The card has rounded corners. Let's inspect the corner pixels:
arr = np.array(card)
# The area outside the card is sky-blue gradient (R~140-190, G~215-240, B~255)
# While the card itself is white (R>240, G>240, B>240) with a blue border/glow
# Let's create an alpha mask for the card shape:
from PIL import ImageDraw

# Rounded rectangle mask matching the card dimensions
mask = Image.new("L", (w, h), 0)
draw = ImageDraw.Draw(mask)
# Card corner radius is ~50px
draw.rounded_rectangle([0, 0, w - 1, h - 1], radius=48, fill=255)

card_rgba = Image.new("RGBA", (w, h), (0, 0, 0, 0))
card_rgba.paste(card, (0, 0), mask=mask)
card_rgba.save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\card_with_transparent_corners.png")
print("Saved card_with_transparent_corners.png")
