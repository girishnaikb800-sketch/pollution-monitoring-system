import os

d_dir = 'environmental_pollution_system/android_app/app/src/main/res/drawable'

drawables = {
    'bg_dark_card.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#101D2B" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#1D3349" />
</shape>''',

    'bg_dark_sensor_card.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#132235" />
    <corners android:radius="14dp" />
    <stroke android:width="1dp" android:color="#1E354F" />
</shape>''',

    'bg_location_pill.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#143825" />
    <corners android:radius="24dp" />
    <stroke android:width="1dp" android:color="#22C55E" />
</shape>''',

    'bg_neon_green_button.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#22C55E" />
    <corners android:radius="28dp" />
</shape>''',

    'bg_banner_green.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#0D2818" />
    <corners android:radius="16dp" />
    <stroke android:width="1dp" android:color="#22C55E" />
</shape>''',

    'bg_future_card.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#0F1E2E" />
    <corners android:radius="12dp" />
    <stroke android:width="1dp" android:color="#1B334B" />
</shape>''',

    'bg_pill_range.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#1B3045" />
    <corners android:radius="16dp" />
</shape>''',

    'bg_warning_yellow.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#FEF3C7" />
    <corners android:radius="12dp" />
    <stroke android:width="1dp" android:color="#F59E0B" />
</shape>''',

    'bg_more_item.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <solid android:color="#FFFFFF" />
    <corners android:radius="12dp" />
    <stroke android:width="1dp" android:color="#E2E8F0" />
</shape>''',

    'bg_avatar_circle.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <solid android:color="#143825" />
    <stroke android:width="2dp" android:color="#22C55E" />
</shape>''',

    'bg_earth_footer.xml': '''<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android">
    <gradient
        android:angle="0"
        android:startColor="#064E3B"
        android:endColor="#047857" />
    <corners android:radius="16dp" />
</shape>'''
}

for name, xml in drawables.items():
    with open(os.path.join(d_dir, name), 'w', encoding='utf-8') as f:
        f.write(xml)

print(f'Created {len(drawables)} drawables successfully.')
