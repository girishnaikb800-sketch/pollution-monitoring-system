from PIL import Image

master_path = r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794068162988_9cfc1db9.jpg"
im = Image.open(master_path)
w, h = im.size
print(f"Master image size: {w}x{h}")

# In the master image, let's crop the AQI card area
# It's roughly between 30% and 55% of height
aqi_crop = im.crop((0, int(h * 0.30), w, int(h * 0.58)))
aqi_crop.save(r"C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\inspect_master_aqi_crop.png")
print("Saved inspect_master_aqi_crop.png")
