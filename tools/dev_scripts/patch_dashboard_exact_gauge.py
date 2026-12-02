path = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\layout\fragment_dashboard.xml"

with open(path, "r", encoding="utf-8") as f:
    xml = f.read()

# 1. OverScroll mode never
xml = xml.replace('android:scrollbars="none">', 'android:scrollbars="none"\n    android:overScrollMode="never">')

# 2. Replace layout_aqi_dial with pixel-perfect AqiGaugeView
old_aqi_block = """            <!-- ── 4. VEHICLE SPEEDOMETER AQI GAUGE CARD ── -->
            <com.google.android.material.card.MaterialCardView
                android:id="@+id/layout_aqi_dial"
                android:layout_width="match_parent"
                android:layout_height="215dp"
                android:layout_marginStart="14dp"
                android:layout_marginEnd="14dp"
                android:layout_marginTop="10dp"
                app:cardCornerRadius="22dp"
                app:cardElevation="3dp"
                app:cardBackgroundColor="#FFFFFF"
                app:strokeColor="#C8E5F9"
                app:strokeWidth="1.5dp">

                <FrameLayout
                    android:layout_width="match_parent"
                    android:layout_height="match_parent">

                    <!-- Left decorative leaf (100% transparent) -->
                    <ImageView
                        android:layout_width="38dp"
                        android:layout_height="38dp"
                        android:layout_gravity="start|center_vertical"
                        android:layout_marginStart="8dp"
                        android:src="@drawable/ic_gauge_leaf_left"
                        android:scaleType="fitCenter"
                        android:contentDescription="@null" />

                    <!-- Right decorative leaves (100% transparent) -->
                    <ImageView
                        android:layout_width="34dp"
                        android:layout_height="38dp"
                        android:layout_gravity="end|center_vertical"
                        android:layout_marginEnd="8dp"
                        android:src="@drawable/ic_gauge_leaves_right"
                        android:scaleType="fitCenter"
                        android:contentDescription="@null" />

                    <!-- Semicircular Speedometer Gauge View -->
                    <com.ecopulse.app.AqiGaugeView
                        android:id="@+id/aqi_gauge"
                        android:layout_width="match_parent"
                        android:layout_height="match_parent"
                        android:layout_gravity="center" />
                </FrameLayout>
            </com.google.android.material.card.MaterialCardView>"""

new_aqi_block = """            <!-- ── 4. VEHICLE SPEEDOMETER AQI GAUGE CLUSTER (Pixel-Perfect Master Match) ── -->
            <com.ecopulse.app.AqiGaugeView
                android:id="@+id/aqi_gauge"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginStart="14dp"
                android:layout_marginEnd="14dp"
                android:layout_marginTop="6dp"
                android:adjustViewBounds="true"
                android:contentDescription="AQI Speedometer" />

            <View
                android:id="@+id/layout_aqi_dial"
                android:layout_width="0dp"
                android:layout_height="0dp"
                android:visibility="gone" />"""

norm_xml = xml.replace("\r\n", "\n")
norm_old = old_aqi_block.replace("\r\n", "\n")
norm_new = new_aqi_block.replace("\r\n", "\n")

if norm_old in norm_xml:
    norm_xml = norm_xml.replace(norm_old, norm_new)
    print("Replaced AQI gauge block successfully!")
else:
    print("Could not find old AQI block!")

# 3. Compact paddings and heights to eliminate void spaces
norm_xml = norm_xml.replace('android:paddingBottom="24dp"', 'android:paddingBottom="8dp"')
norm_xml = norm_xml.replace('android:paddingTop="20dp"', 'android:paddingTop="12dp"')
norm_xml = norm_xml.replace('android:layout_height="64dp"', 'android:layout_height="58dp"')
norm_xml = norm_xml.replace('android:layout_height="72dp"', 'android:layout_height="64dp"')
norm_xml = norm_xml.replace('android:layout_marginTop="10dp"', 'android:layout_marginTop="6dp"')
norm_xml = norm_xml.replace('android:layout_marginTop="8dp"', 'android:layout_marginTop="6dp"')

with open(path, "w", encoding="utf-8") as f:
    f.write(norm_xml)

print("Saved updated fragment_dashboard.xml")
