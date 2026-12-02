import os

# Alerts
alerts_p = 'environmental_pollution_system/android_app/app/src/main/res/layout/fragment_alerts.xml'
with open(alerts_p, 'r', encoding='utf-8') as f:
    axml = f.read()

axml = axml.replace('android:text="Sensor"', 'android:id="@+id/filter_sensor"\n                android:text="Sensor"', 1)
target_alerts_cont = '''        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:padding="16dp">'''
replacement_alerts_cont = '''        <LinearLayout
            android:id="@+id/alerts_container"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:padding="16dp">'''
axml = axml.replace(target_alerts_cont, replacement_alerts_cont, 1)

with open(alerts_p, 'w', encoding='utf-8') as f:
    f.write(axml)

# Login
login_p = 'environmental_pollution_system/android_app/app/src/main/res/layout/fragment_login.xml'
with open(login_p, 'r', encoding='utf-8') as f:
    lxml = f.read()

lxml = lxml.replace('android:text="Create Account"', 'android:id="@+id/tv_create_account"\n                    android:text="Create Account"', 1)

with open(login_p, 'w', encoding='utf-8') as f:
    f.write(lxml)

print('Successfully applied final layout patches.')
