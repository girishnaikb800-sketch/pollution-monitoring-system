# 1. Update fragment_dashboard.xml
dash_xml = 'environmental_pollution_system/android_app/app/src/main/res/layout/fragment_dashboard.xml'
with open(dash_xml, 'r', encoding='utf-8') as f:
    text = f.read()

old_gauge = '''                    <View
                        android:id="@+id/aqi_gauge"
                        android:layout_width="130dp"
                        android:layout_height="130dp"
                        android:background="@drawable/bg_alert_circle_green" />'''

new_gauge = '''                    <com.ecopulse.app.AqiGaugeView
                        android:id="@+id/aqi_gauge"
                        android:layout_width="140dp"
                        android:layout_height="140dp" />'''

if old_gauge in text:
    text = text.replace(old_gauge, new_gauge, 1)
else:
    # try normalized newlines
    import re
    text = re.sub(r'<View\s+android:id=\"@\+id/aqi_gauge\"[^>]+/>',
                  '<com.ecopulse.app.AqiGaugeView\n                        android:id="@+id/aqi_gauge"\n                        android:layout_width="140dp"\n                        android:layout_height="140dp" />', text)

with open(dash_xml, 'w', encoding='utf-8') as f:
    f.write(text)
print('fragment_dashboard.xml updated.')

# 2. Update LoginFragment.kt
login_kt = 'environmental_pollution_system/android_app/app/src/main/java/com/ecopulse/app/LoginFragment.kt'
with open(login_kt, 'r', encoding='utf-8') as f:
    kt_text = f.read()

kt_text = kt_text.replace('private lateinit var btnGoogle: Button', 'private lateinit var btnGoogle: android.view.View')
with open(login_kt, 'w', encoding='utf-8') as f:
    f.write(kt_text)
print('LoginFragment.kt updated.')
