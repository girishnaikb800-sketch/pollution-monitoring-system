p = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\java\com\ecopulse\app\ProfileFragment.kt'
with open(p, 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace(
    'tvName.text = "Girish Naik B"',
    '''val prefs = context?.getSharedPreferences("ecopulse_prefs", android.content.Context.MODE_PRIVATE)
        val userName = prefs?.getString("user_name", null) ?: "Girish Naik B"
        tvName.text = userName'''
)

with open(p, 'w', encoding='utf-8') as f:
    f.write(c)

print('Updated ProfileFragment.kt successfully!')
