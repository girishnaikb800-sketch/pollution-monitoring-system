p = r'c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\java\com\ecopulse\app\LoginFragment.kt'
with open(p, 'r', encoding='utf-8') as f:
    c = f.read()

target = 'findNavController().navigate(R.id.action_login_to_dashboard)'
replacement = '''saveUserName(email)
        findNavController().navigate(R.id.action_login_to_dashboard)'''

c = c.replace(target, replacement)

save_func = '''
    private fun saveUserName(email: String) {
        val name = if (email.contains("@")) {
            email.substringBefore("@")
                .replace(".", " ")
                .replace("_", " ")
                .split(" ")
                .filter { it.isNotEmpty() }
                .joinToString(" ") { it.replaceFirstChar { ch -> ch.uppercase() } }
        } else if (email.isNotEmpty()) {
            email.replaceFirstChar { it.uppercase() }
        } else {
            "Girish Naik B"
        }
        val prefs = requireContext().getSharedPreferences("ecopulse_prefs", android.content.Context.MODE_PRIVATE)
        prefs.edit().putString("user_name", name).apply()
    }
}
'''
last_brace = c.rfind('}')
if last_brace != -1:
    c = c[:last_brace] + save_func

with open(p, 'w', encoding='utf-8') as f:
    f.write(c)

print('Updated LoginFragment.kt successfully!')
