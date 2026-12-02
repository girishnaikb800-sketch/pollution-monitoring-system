import sys, os
sys.stdout.reconfigure(encoding='utf-8')

p = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\java\com\ecopulse\app\DashboardFragment.kt'
with open(p, 'r', encoding='utf-8') as f:
    code = f.read()

# FIX: Dynamic greeting based on time of day + user name from login email
old_greeting = '''    private fun setGreeting() {
        val hour = Calendar.getInstance().get(Calendar.HOUR_OF_DAY)
        val greeting = when {
            hour < 12 -> getString(R.string.greeting_morning)
            hour < 18 -> getString(R.string.greeting_afternoon)
            else -> getString(R.string.greeting_evening)
        }
        view?.findViewById<TextView>(R.id.tv_greeting_label)?.text = "Good Morning,"
        tvGreeting.text = "Girish Naik B \ud83d\udc4b"
    }'''

new_greeting = '''    private fun setGreeting() {
        val hour = Calendar.getInstance().get(Calendar.HOUR_OF_DAY)
        val greetingText = when {
            hour < 12 -> "Good Morning,"
            hour < 17 -> "Good Afternoon,"
            hour < 21 -> "Good Evening,"
            else -> "Good Night,"
        }
        view?.findViewById<TextView>(R.id.tv_greeting_label)?.text = greetingText

        // Try to get user name from SharedPreferences or login
        val prefs = requireContext().getSharedPreferences("ecopulse_prefs", 0)
        val userName = prefs.getString("user_name", null)
        if (!userName.isNullOrEmpty()) {
            tvGreeting.text = "$userName \ud83d\udc4b"
        } else {
            tvGreeting.text = "Girish Naik B \ud83d\udc4b"
        }
    }'''

if old_greeting in code:
    code = code.replace(old_greeting, new_greeting)
    print("Greeting function replaced successfully!")
else:
    print("WARNING: Could not find exact greeting function. Trying line-by-line...")
    # Fallback: replace key lines
    code = code.replace(
        'view?.findViewById<TextView>(R.id.tv_greeting_label)?.text = "Good Morning,"',
        '''val hour2 = Calendar.getInstance().get(Calendar.HOUR_OF_DAY)
        val greetText = when {
            hour2 < 12 -> "Good Morning,"
            hour2 < 17 -> "Good Afternoon,"
            hour2 < 21 -> "Good Evening,"
            else -> "Good Night,"
        }
        view?.findViewById<TextView>(R.id.tv_greeting_label)?.text = greetText'''
    )
    # Get user name dynamically
    code = code.replace(
        'tvGreeting.text = "Girish Naik B \ud83d\udc4b"',
        '''val prefs = requireContext().getSharedPreferences("ecopulse_prefs", 0)
        val savedName = prefs.getString("user_name", null)
        tvGreeting.text = if (!savedName.isNullOrEmpty()) "$savedName \ud83d\udc4b" else "Girish Naik B \ud83d\udc4b"'''
    )
    print("Fallback line replacements done.")

# FIX: Check AQI button - only call fetchLatestReading once
code = code.replace(
    '''view.findViewById<View>(R.id.btn_check_aqi)?.setOnClickListener {
            fetchLatestReading()
            fetchLatestReading()
        }''',
    '''view.findViewById<View>(R.id.btn_check_aqi)?.setOnClickListener {
            fetchLatestReading()
        }'''
)

with open(p, 'w', encoding='utf-8') as f:
    f.write(code)

print("DashboardFragment.kt updated!")
