path = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\values\themes.xml"
with open(path, "r", encoding="utf-8") as f:
    c = f.read()

snippet = """
    <style name="NavActiveIndicator" parent="Widget.Material3.BottomNavigationView.ActiveIndicator">
        <item name="android:color">#16A34A</item>
        <item name="android:width">44dp</item>
        <item name="android:height">32dp</item>
        <item name="shapeAppearance">@style/NavIndicatorShape</item>
    </style>

    <style name="NavIndicatorShape" parent="">
        <item name="cornerSize">10dp</item>
    </style>
</resources>"""

if "</resources>" in c and "NavActiveIndicator" not in c:
    c = c.replace("</resources>", snippet)
    with open(path, "w", encoding="utf-8") as f:
        f.write(c)
    print("themes.xml updated successfully!")
else:
    print("Already updated!")
