from PIL import Image

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793988536150_d9a04f76.jpg')
w, h = im.size

# In Image 1, cards are located between y=0.58 and y=0.81
# Row 1: y ~ 0.58 to 0.66
# Row 2: y ~ 0.66 to 0.74
# Row 3: y ~ 0.74 to 0.81
# Col 1: x ~ 0.04 to 0.48
# Col 2: x ~ 0.52 to 0.96

# Let's crop the 6 icon positions
crops = {
    'im1_pm25': (int(w * 0.05), int(h * 0.58), int(w * 0.20), int(h * 0.65)),
    'im1_pm10': (int(w * 0.52), int(h * 0.58), int(w * 0.67), int(h * 0.65)),
    'im1_co2': (int(w * 0.05), int(h * 0.66), int(w * 0.20), int(h * 0.73)),
    'im1_no2': (int(w * 0.52), int(h * 0.66), int(w * 0.67), int(h * 0.73)),
    'im1_temp': (int(w * 0.05), int(h * 0.74), int(w * 0.20), int(h * 0.81)),
    'im1_hum': (int(w * 0.52), int(h * 0.74), int(w * 0.67), int(h * 0.81)),
}

for name, box in crops.items():
    c = im.crop(box)
    c.save(rf'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\{name}.png')
    print(name, c.size)
