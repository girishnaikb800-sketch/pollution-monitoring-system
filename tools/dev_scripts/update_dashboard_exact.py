p = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\java\com\ecopulse\app\DashboardFragment.kt'
with open(p, 'r', encoding='utf-8') as f:
    code = f.read()

code = code.replace('tvGreeting.text = "Girish Naik B"', 'tvGreeting.text = "Girish Naik B 👋"')

old_part = 'tvPm25.text = String.format(Locale.US, "%.1f μg/m³", pm25)'
new_part = 'tvPm25.text = String.format(Locale.US, "%.0f μg/m³", pm25)'
code = code.replace(old_part, new_part)

old_part2 = 'tvPm10.text = String.format(Locale.US, "%.1f μg/m³", pm10)'
new_part2 = 'tvPm10.text = String.format(Locale.US, "%.0f μg/m³", pm10)'
code = code.replace(old_part2, new_part2)

old_part3 = 'tvNo2.text = String.format(Locale.US, "%.1f μg/m³", no2)'
new_part3 = 'tvNo2.text = String.format(Locale.US, "%.0f μg/m³", no2)'
code = code.replace(old_part3, new_part3)

old_part4 = 'tvTemperature.text = String.format(Locale.US, "%.1f°C", temperature)'
new_part4 = 'tvTemperature.text = String.format(Locale.US, "%.0f°C", temperature)'
code = code.replace(old_part4, new_part4)

with open(p, 'w', encoding='utf-8') as f:
    f.write(code)

print('Successfully patched DashboardFragment.kt!')
