from PIL import Image
import numpy as np

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794073632413_28a26d48.jpg")
w, h = im.size
print("Size:", w, h)

# Let's crop just the white speedometer card:
# Looking at the image, the card starts below the "Check AQI" button and ends above the city skyline.
# Let's find the card's bounding box
arr = np.array(im)

# The card has a white/light-blue background
# Let's crop roughly from y=190 to y=740, x=15 to w-15
card_crop = im.crop((15, 195, w - 15, 740))
card_crop.save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\master_gauge_card_crop.png")
print("Saved master_gauge_card_crop.png, size:", card_crop.size)
