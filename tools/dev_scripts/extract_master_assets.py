from PIL import Image
import os

ref_path = r'C:\Users\girish naik b\.gemini\antigravity\brain\6ebfe72c-63c6-47cf-8c2c-3a5e8aae35d8\.user_uploaded\media_1794068162988_9cfc1db9.jpg'
out_dir = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\drawable'
im = Image.open(ref_path)
w, h = im.size
print(f'Processing reference image {w}x{h}...')

# Let's crop individual UI components
# 1. Top left leaves: x: 10..120, y: 15..115
leaves_top = im.crop((10, 15, 120, 115))
leaves_top.save(os.path.join(out_dir, 'ic_leaves_top.png'))

# 2. Bell with badge: x: 570..670, y: 20..120
bell_badge = im.crop((570, 20, 670, 120))
bell_badge.save(os.path.join(out_dir, 'ic_bell_badge.png'))

# 3. Check AQI button: x: 120..560, y: 245..335
check_btn = im.crop((120, 245, 560, 335))
check_btn.save(os.path.join(out_dir, 'btn_check_aqi_master.png'))

# 4. Air Quality Monitoring banner left icon: x: 45..140, y: 145..235
aq_icon = im.crop((45, 145, 140, 235))
aq_icon.save(os.path.join(out_dir, 'ic_aq_leaf_badge.png'))

# 5. Air Quality Monitoring banner right signal: x: 575..645, y: 155..225
signal_icon = im.crop((575, 155, 645, 225))
signal_icon.save(os.path.join(out_dir, 'ic_signal_bars.png'))

# 6. Six card icons:
# Row 1: PM2.5 (x: 45..135, y: 575..660), PM10 (x: 360..455, y: 575..660)
# Row 2: CO2 (x: 45..140, y: 685..765), NO2 (x: 365..455, y: 685..765)
# Row 3: Temp (x: 55..130, y: 785..875), Humidity (x: 375..445, y: 785..875)
im.crop((45, 575, 135, 660)).save(os.path.join(out_dir, 'master_ic_pm25.png'))
im.crop((360, 575, 455, 660)).save(os.path.join(out_dir, 'master_ic_pm10.png'))
im.crop((45, 685, 140, 765)).save(os.path.join(out_dir, 'master_ic_co2.png'))
im.crop((365, 685, 455, 765)).save(os.path.join(out_dir, 'master_ic_no2.png'))
im.crop((55, 785, 130, 875)).save(os.path.join(out_dir, 'master_ic_temp.png'))
im.crop((375, 785, 445, 875)).save(os.path.join(out_dir, 'master_ic_hum.png'))

# 7. Bottom environmental curves: x: 0..682, y: 840..925
bot_curves = im.crop((0, 840, w, 925))
bot_curves.save(os.path.join(out_dir, 'bg_bottom_environmental_waves.png'))

print('All master assets extracted!')
