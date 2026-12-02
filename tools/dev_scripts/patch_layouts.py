import os

# 1. Patch fragment_alerts.xml
alerts_xml_path = r'environmental_pollution_system/android_app/app/src/main/res/layout/fragment_alerts.xml'
with open(alerts_xml_path, 'r', encoding='utf-8') as f:
    axml = f.read()

axml = axml.replace('android:text="All"', 'android:id="@+id/filter_all"\n                android:text="All"', 1)
axml = axml.replace('android:text="Air Quality"', 'android:id="@+id/filter_air_quality"\n                android:text="Air Quality"', 1)
axml = axml.replace('android:text="Sensor Alerts"', 'android:id="@+id/filter_sensor"\n                android:text="Sensor Alerts"', 1)
axml = axml.replace('android:text="System"', 'android:id="@+id/filter_system"\n                android:text="System"', 1)

old_alerts_cont = '''    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="16dp">'''
new_alerts_cont = '''    <LinearLayout
        android:id="@+id/alerts_container"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="16dp">'''
axml = axml.replace(old_alerts_cont, new_alerts_cont, 1)

with open(alerts_xml_path, 'w', encoding='utf-8') as f:
    f.write(axml)
print('fragment_alerts.xml patched.')

# 2. Patch fragment_history.xml
hist_xml_path = r'environmental_pollution_system/android_app/app/src/main/res/layout/fragment_history.xml'
with open(hist_xml_path, 'r', encoding='utf-8') as f:
    hxml = f.read()

hxml = hxml.replace('android:text="10 Sep 2025 - 16 Sep 2025"', 'android:id="@+id/tv_date_range"\n                    android:text="10 Sep 2025 - 16 Sep 2025"', 1)
hxml = hxml.replace('android:text="Daily"', 'android:id="@+id/tab_daily"\n                android:text="Daily"', 1)
hxml = hxml.replace('android:text="Weekly"', 'android:id="@+id/tab_weekly"\n                android:text="Weekly"', 1)
hxml = hxml.replace('android:text="Monthly"', 'android:id="@+id/tab_monthly"\n                android:text="Monthly"', 1)
hxml = hxml.replace('android:text="Download / Export Report"', 'android:id="@+id/btn_download_report"\n            android:text="Download / Export Report"', 1)

with open(hist_xml_path, 'w', encoding='utf-8') as f:
    f.write(hxml)
print('fragment_history.xml patched.')

# 3. Patch fragment_login.xml
login_xml_path = r'environmental_pollution_system/android_app/app/src/main/res/layout/fragment_login.xml'
with open(login_xml_path, 'r', encoding='utf-8') as f:
    lxml = f.read()

lxml = lxml.replace('android:text="Login"', 'android:id="@+id/tab_login"\n                    android:text="Login"', 1)
lxml = lxml.replace('android:text="SignUp"', 'android:id="@+id/tab_signup"\n                    android:text="SignUp"', 1)
lxml = lxml.replace('android:hint="Email or Mobile Number"', 'android:id="@+id/et_email"\n                    android:hint="Email or Mobile Number"', 1)
lxml = lxml.replace('android:hint="Password"', 'android:id="@+id/et_password"\n                    android:hint="Password"', 1)
lxml = lxml.replace('android:src="@android:drawable/ic_menu_view"', 'android:id="@+id/iv_toggle_password"\n                    android:src="@android:drawable/ic_menu_view"', 1)
lxml = lxml.replace('android:text="Forgot Password?"', 'android:id="@+id/tv_forgot_password"\n                    android:text="Forgot Password?"', 1)
lxml = lxml.replace('android:text="Login →"', 'android:id="@+id/btn_login"\n                android:text="Login →"', 1)
lxml = lxml.replace('android:background="@drawable/bg_google_button"', 'android:id="@+id/btn_google"\n                android:background="@drawable/bg_google_button"', 1)
lxml = lxml.replace('android:text="Sign Up"', 'android:id="@+id/tv_create_account"\n                    android:text="Sign Up"', 1)

confirm_pwd_xml = '''
            <LinearLayout
                android:id="@+id/layout_confirm_password"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="horizontal"
                android:background="@drawable/bg_input_field"
                android:padding="12dp"
                android:layout_marginTop="12dp"
                android:visibility="gone"
                android:gravity="center_vertical">

                <ImageView
                    android:layout_width="24dp"
                    android:layout_height="24dp"
                    android:src="@android:drawable/ic_lock_lock"
                    app:tint="#757575" />

                <EditText
                    android:id="@+id/et_confirm_password"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="8dp"
                    android:background="@null"
                    android:hint="Confirm Password"
                    android:textColorHint="#757575"
                    android:textColor="#1A1A1A"
                    android:textSize="15sp"
                    android:inputType="textPassword" />
            </LinearLayout>
'''
target_for_confirm = '''            <Space
                android:layout_width="match_parent"
                android:layout_height="12dp" />

            <LinearLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:orientation="horizontal"
                android:gravity="center_vertical">'''

if target_for_confirm in lxml:
    lxml = lxml.replace(target_for_confirm, confirm_pwd_xml + '\n' + target_for_confirm, 1)

with open(login_xml_path, 'w', encoding='utf-8') as f:
    f.write(lxml)
print('fragment_login.xml patched.')
