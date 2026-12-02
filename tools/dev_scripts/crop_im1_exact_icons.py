from PIL import Image

for i, (name, fname) in enumerate([
    ('pm25', 'card1_pm25.png'),
    ('pm10', 'card2_pm10.png'),
    ('co2', 'card3_co2.png'),
    ('no2', 'card4_no2.png'),
    ('temp', 'card5_temp.png'),
    ('hum', 'card6_hum.png')
]):
    c = Image.open(rf'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\{fname}')
    # In each card of size (210, 80), the icon is roughly in x in [10, 65], y in [15, 65]
    ic = c.crop((10, 15, 65, 65))
    ic.save(rf'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\im1_ic_{name}.png')
    print(name, 'icon crop size:', ic.size)
