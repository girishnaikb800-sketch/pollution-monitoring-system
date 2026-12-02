from PIL import Image

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794073632413_28a26d48.jpg")
w, h = im.size

# Let's crop from above the card (y ~ 190) to below the card (y ~ 740)
# Notice the card has white rounded border with blue glow
card = im.crop((16, 202, w - 16, 735))
card.save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\exact_uploaded_aqi_card.png")
print("Card cropped:", card.size)
