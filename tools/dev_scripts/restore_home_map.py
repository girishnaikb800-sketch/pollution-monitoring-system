import os

base_dir = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects"
app_res = os.path.join(base_dir, "environmental_pollution_system", "android_app", "app", "src", "main", "res", "layout")
app_java = os.path.join(base_dir, "environmental_pollution_system", "android_app", "app", "src", "main", "java", "com", "ecopulse", "app")

# 1. Restore fragment_dashboard.xml
orig_dash_xml = os.path.join(base_dir, "orig_fragment_dashboard.xml")
dest_dash_xml = os.path.join(app_res, "fragment_dashboard.xml")

with open(orig_dash_xml, "r", encoding="utf-8") as f:
    dash_content = f.read()

# Add clipToPadding and comfortable bottom padding for 100% scrolling
dash_content = dash_content.replace('android:fillViewport="true"', 'android:fillViewport="true"\n    android:clipToPadding="false"')
dash_content = dash_content.replace('android:paddingBottom="24dp"', 'android:paddingBottom="48dp"')

# Add click id to aqi gauge section and motivational card
dash_content = dash_content.replace(
    '<!-- AQI Gauge Section -->\n        <LinearLayout',
    '<!-- AQI Gauge Section -->\n        <LinearLayout\n            android:id="@+id/layout_aqi_dial"\n            android:clickable="true"\n            android:focusable="true"'
)
dash_content = dash_content.replace(
    '<!-- Motivational Bottom Card -->\n            <androidx.cardview.widget.CardView',
    '<!-- Motivational Bottom Card -->\n            <androidx.cardview.widget.CardView\n                android:id="@+id/card_motivational"\n                android:clickable="true"\n                android:focusable="true"'
)

with open(dest_dash_xml, "w", encoding="utf-8") as f:
    f.write(dash_content)

print(f"[+] Restored original fragment_dashboard.xml ({len(dash_content)} bytes)")

# 2. Restore fragment_map.xml
orig_map_xml = os.path.join(base_dir, "orig_fragment_map.xml")
dest_map_xml = os.path.join(app_res, "fragment_map.xml")

with open(orig_map_xml, "r", encoding="utf-8") as f:
    map_content = f.read()

# In the bottom sheet card, add click id to station_details so clicking it navigates to prediction
map_content = map_content.replace(
    'android:id="@+id/tv_station_details"',
    'android:id="@+id/tv_station_details"\n                    android:clickable="true"\n                    android:focusable="true"'
)

with open(dest_map_xml, "w", encoding="utf-8") as f:
    f.write(map_content)

print(f"[+] Restored original fragment_map.xml ({len(map_content)} bytes)")
