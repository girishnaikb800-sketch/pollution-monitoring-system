import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
CORDOVA_WWW = os.path.join(BASE_DIR, "cordova_app", "www")
POLLUTION_DIR = os.path.join(BASE_DIR, "pollution-Monitoring-System")

targets = [CORDOVA_WWW, POLLUTION_DIR]

for target in targets:
    if os.path.exists(target):
        print(f"[*] Syncing to {target}...")
        # Copy index.html
        shutil.copy2(os.path.join(FRONTEND_DIR, "index.html"), os.path.join(target, "index.html"))
        # Copy css
        os.makedirs(os.path.join(target, "css"), exist_ok=True)
        shutil.copy2(os.path.join(FRONTEND_DIR, "css", "styles.css"), os.path.join(target, "css", "styles.css"))
        # Copy js
        os.makedirs(os.path.join(target, "js"), exist_ok=True)
        shutil.copy2(os.path.join(FRONTEND_DIR, "js", "app.js"), os.path.join(target, "js", "app.js"))
        print(f"[+] Successfully synced to {target}")

# Also copy to root index.html and styles.css if present in environmental_pollution_system
root_index = os.path.join(BASE_DIR, "index.html")
root_styles = os.path.join(BASE_DIR, "styles.css")
if os.path.exists(root_index):
    shutil.copy2(os.path.join(FRONTEND_DIR, "index.html"), root_index)
if os.path.exists(root_styles):
    shutil.copy2(os.path.join(FRONTEND_DIR, "css", "styles.css"), root_styles)

print("[+] All targets synchronized successfully!")
