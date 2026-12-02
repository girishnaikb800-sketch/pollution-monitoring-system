import shutil
import os

src = r"C:\Users\girish naik b\.ecopulse_build\EcoPulse\app\outputs\apk\debug\app-debug.apk"
targets = [
    r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\EcoPulse_Pollution_Monitor.apk",
    r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\EcoPulse_Pollution_Monitor.apk",
    r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\frontend\EcoPulse_Pollution_Monitor.apk",
    r"c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app\app\build\outputs\apk\debug\app-debug.apk"
]

print("Starting APK copy...")
for t in targets:
    os.makedirs(os.path.dirname(t), exist_ok=True)
    shutil.copyfile(src, t)
    print(f"SUCCESS: Copied {os.path.getsize(t)} bytes to {t}")
print("All copies completed successfully!")
