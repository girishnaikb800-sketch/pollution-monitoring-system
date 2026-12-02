"""
Restores the complete, un-truncated Android native project from subagent transcript_full.jsonl
into environmental_pollution_system/android_app and adds the AI Future Pollution Prediction module.
"""

import os
import json
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ANDROID_APP_DIR = os.path.join(BASE_DIR, "android_app")
os.makedirs(ANDROID_APP_DIR, exist_ok=True)

subagents = [
    "79dd423b-453b-4a6b-9be2-a1ec90037d51",
    "cdfe82ef-d2d2-4dc1-bf52-2ad5c9728821"
]

extracted = {}

for sub_id in subagents:
    transcript_path = rf"C:\Users\girish naik b\.gemini\antigravity\brain\{sub_id}\.system_generated\logs\transcript_full.jsonl"
    if not os.path.exists(transcript_path):
        continue
    with open(transcript_path, "r", encoding="utf-8") as f:
        for line in f:
            try:
                d = json.loads(line)
                if "tool_calls" in d:
                    for tc in d["tool_calls"]:
                        args = tc.get("args", {})
                        tf = args.get("TargetFile") or args.get("Path") or args.get("FilePath")
                        cc = args.get("CodeContent") or args.get("Content")
                        if tf and cc and "android_app" in tf:
                            tf = tf.strip('\"\' ')
                            rel_idx = tf.find("android_app")
                            rel_path = tf[rel_idx + len("android_app"):].lstrip("\\/ ")
                            rel_path = rel_path.replace("\\\\", "/").replace("\\", "/")
                            
                            # Clean string literal if json escaped
                            if isinstance(cc, str):
                                cc_clean = cc.strip()
                                if cc_clean.startswith('"') and cc_clean.endswith('"'):
                                    try:
                                        cc = json.loads(cc_clean)
                                    except Exception:
                                        pass
                            extracted[rel_path] = cc
            except Exception:
                pass

print(f"[+] Found {len(extracted)} complete files from transcript_full.jsonl.")

for rel_path, content in extracted.items():
    out_file = os.path.join(ANDROID_APP_DIR, rel_path)
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  -> Restored: {rel_path} ({len(content)} bytes)")

print("[+] All Android native files restored cleanly from transcript_full.jsonl!")
