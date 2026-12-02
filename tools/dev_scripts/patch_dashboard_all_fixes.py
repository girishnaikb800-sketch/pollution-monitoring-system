path = r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\src\main\res\layout\fragment_dashboard.xml"

with open(path, "r", encoding="utf-8") as f:
    xml = f.read()

# 1. Background on NestedScrollView & remove FrameLayout + 2200px ImageView
# Old structure:
# <androidx.core.widget.NestedScrollView ...>
#     <FrameLayout ...>
#         <ImageView ... android:src="@drawable/bg_master_continuous" ... />
#         <LinearLayout ...>
#             ...
#         </LinearLayout>
#     </FrameLayout>
# </androidx.core.widget.NestedScrollView>

# Let's replace NestedScrollView opening to include background and remove FrameLayout & ImageView:
old_scroll_head = """<androidx.core.widget.NestedScrollView
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:fillViewport="true"
    android:clipToPadding="false"
    android:scrollbars="none"
    android:overScrollMode="never">

    <!-- ONE CONTINUOUS BACKGROUND CONTAINER -->
    <FrameLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content">

        <!-- 1. The ONE Continuous Environmental Background Image -->
        <ImageView
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:src="@drawable/bg_master_continuous"
            android:scaleType="fitXY"
            android:contentDescription="@null" />

        <!-- 2. Content Layout on top of background -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical"
            android:paddingBottom="8dp">"""

new_scroll_head = """<androidx.core.widget.NestedScrollView
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:fillViewport="true"
    android:clipToPadding="false"
    android:scrollbars="none"
    android:overScrollMode="never"
    android:background="@drawable/bg_master_continuous">

    <!-- Content Layout strictly sized to components with ZERO void space -->
    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:paddingBottom="12dp">"""

# Replace closing tags: </LinearLayout> </FrameLayout> </androidx.core.widget.NestedScrollView>
old_scroll_tail = """        </LinearLayout>
    </FrameLayout>
</androidx.core.widget.NestedScrollView>"""

new_scroll_tail = """    </LinearLayout>
</androidx.core.widget.NestedScrollView>"""

norm_xml = xml.replace("\r\n", "\n")
norm_xml = norm_xml.replace(old_scroll_head.replace("\r\n", "\n"), new_scroll_head.replace("\r\n", "\n"))
norm_xml = norm_xml.replace(old_scroll_tail.replace("\r\n", "\n"), new_scroll_tail.replace("\r\n", "\n"))

# 2. Bell icon: change to ic_header_bell_clean (NO red 2 badge)
norm_xml = norm_xml.replace(
    'android:src="@drawable/ic_bell_badge"',
    'android:src="@drawable/ic_header_bell_clean"'
)

# 3. Air Quality leaf badge: change to ic_aq_leaf_badge_vector (crystal clear)
norm_xml = norm_xml.replace(
    'android:src="@drawable/ic_aq_leaf_badge"',
    'android:src="@drawable/ic_aq_leaf_badge_vector"'
)

# 4. Check AQI Button: replace stretched ImageView with crisp native gradient pill
old_btn = """            <!-- ── 3. CHECK AQI BUTTON (100% transparent pill corners) ── -->
            <ImageView
                android:id="@+id/btn_check_aqi"
                android:layout_width="260dp"
                android:layout_height="52dp"
                android:layout_gravity="center_horizontal"
                android:layout_marginTop="6dp"
                android:src="@drawable/btn_check_aqi_master"
                android:scaleType="fitCenter"
                android:clickable="true"
                android:focusable="true"
                android:background="?attr/selectableItemBackgroundBorderless"
                android:contentDescription="Check AQI" />"""

new_btn = """            <!-- ── 3. CHECK AQI BUTTON (Crystal-Clear Native Gradient Pill) ── -->
            <LinearLayout
                android:id="@+id/btn_check_aqi"
                android:layout_width="260dp"
                android:layout_height="48dp"
                android:layout_gravity="center_horizontal"
                android:layout_marginTop="6dp"
                android:background="@drawable/bg_btn_check_aqi_gradient"
                android:orientation="horizontal"
                android:gravity="center"
                android:elevation="3dp"
                android:clickable="true"
                android:focusable="true">

                <ImageView
                    android:layout_width="22dp"
                    android:layout_height="22dp"
                    android:src="@drawable/ic_check_circle_white"
                    android:contentDescription="@null" />

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:layout_marginStart="8dp"
                    android:text="Check AQI"
                    android:textColor="#FFFFFF"
                    android:textSize="16.5sp"
                    android:textStyle="bold"
                    android:fontFamily="sans-serif-medium" />
            </LinearLayout>"""

norm_xml = norm_xml.replace(old_btn.replace("\r\n", "\n"), new_btn.replace("\r\n", "\n"))

# 5. Neon PostgreSQL Card styling & font colors
old_neon = """                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Neon PostgreSQL Cloud"
                            android:textColor="#0B2046"
                            android:textSize="13.5sp"
                            android:textStyle="bold"
                            android:singleLine="true" />

                        <TextView
                            android:id="@+id/tv_db_status_sub"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="1dp"
                            android:text="AWS Singapore • 4,000+ Live Records"
                            android:textColor="#64748B"
                            android:textSize="11.5sp"
                            android:singleLine="true" />
                    </LinearLayout>

                    <!-- Online Badge -->
                    <TextView
                        android:id="@+id/tv_db_badge"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="🟢 Connected"
                        android:textColor="#16A34A"
                        android:textSize="11sp"
                        android:textStyle="bold"
                        android:background="@drawable/bg_badge_green"
                        android:paddingStart="8dp"
                        android:paddingEnd="8dp"
                        android:paddingTop="4dp"
                        android:paddingBottom="4dp" />"""

new_neon = """                        <TextView
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:text="Neon PostgreSQL Cloud"
                            android:textColor="#0F172A"
                            android:textSize="14sp"
                            android:textStyle="bold"
                            android:singleLine="true" />

                        <TextView
                            android:id="@+id/tv_db_status_sub"
                            android:layout_width="wrap_content"
                            android:layout_height="wrap_content"
                            android:layout_marginTop="2dp"
                            android:text="Neon Serverless Cloud • 4,094 Synced"
                            android:textColor="#047857"
                            android:textSize="12sp"
                            android:singleLine="true" />
                    </LinearLayout>

                    <!-- Online Badge -->
                    <TextView
                        android:id="@+id/tv_db_badge"
                        android:layout_width="wrap_content"
                        android:layout_height="wrap_content"
                        android:text="● Connected"
                        android:textColor="#065F46"
                        android:textSize="11.5sp"
                        android:textStyle="bold"
                        android:background="@drawable/bg_badge_emerald_pill"
                        android:paddingStart="10dp"
                        android:paddingEnd="10dp"
                        android:paddingTop="4dp"
                        android:paddingBottom="4dp" />"""

norm_xml = norm_xml.replace(old_neon.replace("\r\n", "\n"), new_neon.replace("\r\n", "\n"))

with open(path, "w", encoding="utf-8") as f:
    f.write(norm_xml)

print("Updated fragment_dashboard.xml successfully!")
