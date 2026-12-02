from PIL import Image

im = Image.open(r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\nav_map.png')
w, h = im.size
arr = im.load()
for y in range(h):
    line = ''
    for x in range(w):
        r, g, b = arr[x, y][:3]
        line += '#' if (r > 150 and g > 150 and b > 150) else ' '
    if line.strip():
        print(line)
