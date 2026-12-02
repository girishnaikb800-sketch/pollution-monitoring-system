from PIL import Image
import numpy as np

# Let's see what is inside Image 2:
# Image 2 has separate components:
# Let's scan Image 2: what objects are there?
im2 = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793986731013_2841ec0f.jpg')
print('im2 size:', im2.size)

# Also let's check media_1793988536150_d9a04f76.jpg:
im1 = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1793988536150_d9a04f76.jpg')
print('im1 size:', im1.size)
