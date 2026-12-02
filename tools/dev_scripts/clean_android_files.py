import os
import json

android_dir = r"environmental_pollution_system\android_app"
cleaned = 0

for root, dirs, files in os.walk(android_dir):
    for f in files:
        p = os.path.join(root, f)
        try:
            with open(p, "r", encoding="utf-8") as fh:
                content = fh.read().strip()
            if content.startswith('"') and content.endswith('"'):
                try:
                    dec = json.loads(content)
                    with open(p, "w", encoding="utf-8") as fh:
                        fh.write(dec)
                    cleaned += 1
                except Exception:
                    pass
        except Exception:
            pass

print(f"[+] Cleaned {cleaned} escaped files in {android_dir} successfully!")
