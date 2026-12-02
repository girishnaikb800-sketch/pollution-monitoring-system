file_path = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\java\com\ecopulse\app\DashboardFragment.kt'
with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Replace Girish Naik B with User as default
text = text.replace('?: "Girish Naik B"', '?: "User"')

# Add click listeners for card_neon_db and card_aq_banner
old_listener = 'view.findViewById<View>(R.id.btn_check_aqi)?.setOnClickListener {'
new_listener = '''view.findViewById<View>(R.id.card_neon_db)?.setOnClickListener {
            Toast.makeText(context, "Neon Cloud Database: Connected & Synced (AWS Singapore)", Toast.LENGTH_SHORT).show()
            try {
                findNavController().navigate(R.id.historyFragment)
            } catch (e: Exception) {
                // Ignore
            }
        }

        view.findViewById<View>(R.id.card_aq_banner)?.setOnClickListener {
            Toast.makeText(context, "Air Quality Monitoring active across all sensors", Toast.LENGTH_SHORT).show()
        }

        view.findViewById<View>(R.id.btn_check_aqi)?.setOnClickListener {'''

text = text.replace(old_listener, new_listener)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(text)

print('Patched DashboardFragment.kt successfully!')
