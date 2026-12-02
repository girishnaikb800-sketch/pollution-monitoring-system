import os
import shutil
import socket
import re
import sys

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def main():
    print("=" * 60)
    print("        ECOPULSE ANDROID APK BUILDING HELPER")
    print("=" * 60)
    
    local_ip = get_local_ip()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    cordova_dir = os.path.join(base_dir, "cordova_app")
    frontend_dir = os.path.join(base_dir, "frontend")
    
    print(f"[+] Detected PC Server IP: {local_ip}")
    print("[+] Targets:")
    print(f"    - Source: {frontend_dir}")
    print(f"    - Output Cordova folder: {cordova_dir}")
    print("-" * 60)
    
    # 1. Check NPM installation
    npm_check = shutil.which("npm")
    if not npm_check:
        print("[!] Warning: 'npm' (Node.js Package Manager) was not found in your system PATH.")
        print("    To build the APK locally using Cordova, you will need to install Node.js from:")
        print("    https://nodejs.org/")
        print("    If you do not have Node.js, please refer to 'apk_builder_guide.md' for cloud compilation options.")
        print("-" * 60)
    
    # 2. Check if Cordova is installed globally, else suggest local install
    cordova_check = shutil.which("cordova")
    
    # 3. Create or clean target Cordova directories
    if os.path.exists(cordova_dir):
        print("[*] Cleaning existing cordova project directory...")
        try:
            shutil.rmtree(cordova_dir)
        except Exception as e:
            print(f"[!] Error cleaning folder: {e}. Close any files using it and retry.")
            sys.exit(1)
            
    # 4. Automate Cordova setup commands if Cordova is available
    if cordova_check:
        print("[+] Creating Apache Cordova Android container...")
        try:
            subprocess.run(["cordova", "create", "cordova_app", "com.ecopulse.app", "EcoPulse"], cwd=base_dir, check=True)
            print("[+] Cordova project initialized successfully.")
        except Exception as e:
            print(f"[!] Failed to run cordova create: {e}")
            cordova_check = False # fallback to manual directory setup
            
    if not cordova_check:
        # Create folder structure manually so user has it ready
        print("[*] Creating Cordova asset structure folder manually...")
        os.makedirs(os.path.join(cordova_dir, "www", "css"), exist_ok=True)
        os.makedirs(os.path.join(cordova_dir, "www", "js"), exist_ok=True)
        
    # 5. Copy frontend assets to cordova www directory
    print("[+] Copying HTML, CSS, and JS assets to compilation pool...")
    shutil.copy2(os.path.join(frontend_dir, "index.html"), os.path.join(cordova_dir, "www", "index.html"))
    shutil.copy2(os.path.join(frontend_dir, "css", "styles.css"), os.path.join(cordova_dir, "www", "css", "styles.css"))
    
    # Copy JS and patch the endpoint URL
    src_js = os.path.join(frontend_dir, "js", "app.js")
    dest_js = os.path.join(cordova_dir, "www", "js", "app.js")
    
    with open(src_js, "r", encoding="utf-8") as f:
        js_content = f.read()
        
    # Replace relative API paths with absolute IP endpoint address so the mobile app can reach the PC server
    patched_js = js_content.replace("fetch('/api/reading/latest')", f"fetch('http://{local_ip}:8000/api/reading/latest')")
    patched_js = patched_js.replace("fetch('/api/reading/history?limit=30')", f"fetch('http://{local_ip}:8000/api/reading/history?limit=30')")
    patched_js = patched_js.replace("fetch('/api/reading/map')", f"fetch('http://{local_ip}:8000/api/reading/map')")
    patched_js = patched_js.replace("fetch('/api/reading/clear'", f"fetch('http://{local_ip}:8000/api/reading/clear'")
    
    with open(dest_js, "w", encoding="utf-8") as f:
        f.write(patched_js)
        
    print("[+] Patched JS API endpoints to use absolute PC IP address.")
    
    # Write a config.xml template if folder created manually
    config_xml_path = os.path.join(cordova_dir, "config.xml")
    if not os.path.exists(config_xml_path):
        config_xml_content = f"""<?xml version='1.0' encoding='utf-8'?>
<widget id="com.ecopulse.app" version="1.0.0" xmlns="http://www.w3.org/ns/widgets" xmlns:cdv="http://cordova.apache.org/ns/1.0">
    <name>EcoPulse</name>
    <description>Smart Mobile-Based Environmental Pollution Monitoring System</description>
    <author email="dev@ecopulse.com" href="http://ecopulse.com">EcoPulse Team</author>
    <content src="index.html" />
    <access origin="*" />
    <allow-intent href="http://*/*" />
    <allow-intent href="https://*/*" />
    <allow-navigation href="*" />
    <preference name="KeepRunning" value="true" />
    <preference name="BackgroundColor" value="0xff0b0d19" />
</widget>
"""
        with open(config_xml_path, "w", encoding="utf-8") as f:
            f.write(config_xml_content)
            
    print("=" * 60)
    print("                     SUCCESS!")
    print("=" * 60)
    print("[+] Mobile asset preparation complete.")
    print(f"[+] Output Folder: {os.path.join(cordova_dir, 'www')}")
    print("\nNext Steps:")
    print("1. Read 'apk_builder_guide.md' for compilation commands.")
    print("2. If using Cordova locally, run:")
    print("   cd cordova_app")
    print("   cordova platform add android")
    print("   cordova build android")
    print("=" * 60)

if __name__ == "__main__":
    main()
