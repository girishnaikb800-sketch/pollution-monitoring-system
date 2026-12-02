from PIL import Image

im = Image.open(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794068162988_9cfc1db9.jpg")
w, h = im.size

# Let's crop the AQI card precisely
# Let's find where the white card starts and ends
# In inspect_master_aqi_crop.png, let's examine lines
crop = im.crop((20, int(h * 0.33), w - 20, int(h * 0.55)))
crop.save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\exact_master_aqi_card.png")
print("Saved exact_master_aqi_card.png, size:", crop.size)
