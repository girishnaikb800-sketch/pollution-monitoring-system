from PIL import Image

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\inspect_cards_region.png')
print('Cards region size:', im.size)
# The cards region is (460, 256)
# There are 3 rows:
# Row 1: y from 0 to 80
# Row 2: y from 80 to 160
# Row 3: y from 160 to 240
# Col 1: x from 15 to 225
# Col 2: x from 235 to 445

c1 = im.crop((15, 0, 225, 80))
c1.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\card1_pm25.png')
c2 = im.crop((235, 0, 445, 80))
c2.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\card2_pm10.png')
c3 = im.crop((15, 80, 225, 160))
c3.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\card3_co2.png')
c4 = im.crop((235, 80, 445, 160))
c4.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\card4_no2.png')
c5 = im.crop((15, 160, 225, 240))
c5.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\card5_temp.png')
c6 = im.crop((235, 160, 445, 240))
c6.save(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\card6_hum.png')
print('Saved all 6 card crops!')
