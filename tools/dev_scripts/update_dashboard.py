path = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\java\com\ecopulse\app\DashboardFragment.kt"
with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lines = []
for line in lines:
    if 'tvGreeting.text = greeting' in line:
        new_lines.append('        view?.findViewById<TextView>(R.id.tv_greeting_label)?.text = "Good Morning,"\n')
        new_lines.append('        tvGreeting.text = "Girish Naik B 👋"\n')
    elif 'ivRefresh.setOnClickListener {' in line:
        new_lines.append(line)
        new_lines.append('        }\n')
        new_lines.append('        view.findViewById<View>(R.id.btn_check_aqi)?.setOnClickListener {\n')
        new_lines.append('            fetchLatestReading()\n')
    else:
        new_lines.append(line)

with open(path, "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print("DashboardFragment.kt updated successfully!")
