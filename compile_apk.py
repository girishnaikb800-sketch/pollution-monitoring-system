import os
import sys
import shutil
import urllib.request
import zipfile
import subprocess
import socket
import re

# Direct Download URLs for portable tools
JDK_URL = "https://api.adoptium.net/v3/binary/latest/17/ga/windows/x64/jdk/hotspot/normal/eclipse?project=jdk"
SDK_TOOLS_URL = "https://dl.google.com/android/repository/commandlinetools-win-10406996_latest.zip"
GRADLE_URL = "https://services.gradle.org/distributions/gradle-8.2-bin.zip"

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def download_file(url, filepath, description):
    print(f"[+] Downloading {description}...")
    print(f"    Source: {url}")
    print(f"    To: {filepath}")
    
    # Configure custom User-Agent to prevent HTTP 403 Forbidden errors
    opener = urllib.request.build_opener()
    opener.addheaders = [('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')]
    urllib.request.install_opener(opener)
    
    def progress_callback(blocks, block_size, total_size):
        downloaded = blocks * block_size
        percent = min(100, int(downloaded * 100 / total_size)) if total_size > 0 else 0
        sys.stdout.write(f"\r    Progress: {percent}% ({downloaded // (1024*1024)}MB / {total_size // (1024*1024)}MB)")
        sys.stdout.flush()
        
    urllib.request.urlretrieve(url, filepath, reporthook=progress_callback)
    print("\n[+] Download complete.")

def extract_zip(filepath, dest_dir):
    print(f"[+] Extracting {os.path.basename(filepath)} to {dest_dir}...")
    with zipfile.ZipFile(filepath, 'r') as zip_ref:
        zip_ref.extractall(dest_dir)
    print("[+] Extraction complete.")

def main():
    print("=" * 70)
    print("        AUTOMATED PORTABLE ANDROID APK COMPILER FOR ECOPULSE")
    print("=" * 70)
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    # Save tools in the user's home directory to avoid Windows MAX_PATH (260 char) limits in deep OneDrive folders
    home_dir = os.path.expanduser("~")
    tools_dir = os.path.join(home_dir, "EcoPulseTools")
    
    jdk_zip = os.path.join(tools_dir, "jdk17.zip")
    jdk_dir = os.path.join(tools_dir, "jdk17")
    
    sdk_zip = os.path.join(tools_dir, "sdk_tools.zip")
    sdk_dir = os.path.join(tools_dir, "android_sdk")
    
    gradle_zip = os.path.join(tools_dir, "gradle.zip")
    gradle_dir = os.path.join(tools_dir, "gradle-8.2")
    
    os.makedirs(tools_dir, exist_ok=True)
    
    # 1. Download & Extract Portable JDK 17
    if not os.path.exists(jdk_dir):
        if not os.path.exists(jdk_zip):
            download_file(JDK_URL, jdk_zip, "Eclipse Temurin JDK 17 (ZIP)")
        extract_zip(jdk_zip, tools_dir)
        
        # Temurin extracts into a folder named 'jdk-17.x.x+x'. Let's rename it to jdk17
        extracted_dirs = [d for d in os.listdir(tools_dir) if d.startswith("jdk-17")]
        if extracted_dirs:
            os.rename(os.path.join(tools_dir, extracted_dirs[0]), jdk_dir)
            print(f"[+] Configured JDK home: {jdk_dir}")
        else:
            print("[!] Error finding extracted JDK folder. Compilation may fail.")
    else:
        print("[+] JDK 17 already set up.")
        
    # Find java executable path
    java_exe = os.path.join(jdk_dir, "bin", "java.exe")
    if not os.path.exists(java_exe):
        print(f"[!] Error: java.exe not found at {java_exe}")
        sys.exit(1)
        
    # 2. Download & Extract Android Command Line SDK Tools
    sdk_cmdline_dir = os.path.join(sdk_dir, "cmdline-tools", "latest")
    if not os.path.exists(sdk_cmdline_dir):
        if not os.path.exists(sdk_zip):
            download_file(SDK_TOOLS_URL, sdk_zip, "Android SDK Command Line Tools")
        
        temp_sdk_extract = os.path.join(tools_dir, "temp_sdk")
        os.makedirs(temp_sdk_extract, exist_ok=True)
        extract_zip(sdk_zip, temp_sdk_extract)
        
        # Create final SDK cmdline-tools structure
        os.makedirs(os.path.join(sdk_dir, "cmdline-tools"), exist_ok=True)
        shutil.move(os.path.join(temp_sdk_extract, "cmdline-tools"), sdk_cmdline_dir)
        
        # Cleanup temp extract folder
        shutil.rmtree(temp_sdk_extract)
        print(f"[+] Configured Android SDK cmdline-tools: {sdk_cmdline_dir}")
    else:
        print("[+] Android SDK cmdline-tools already set up.")
        
    # 2b. Download & Extract Portable Gradle
    if not os.path.exists(gradle_dir):
        if not os.path.exists(gradle_zip):
            download_file(GRADLE_URL, gradle_zip, "Portable Gradle 8.2 (ZIP)")
        extract_zip(gradle_zip, tools_dir)
        print(f"[+] Configured Gradle home: {gradle_dir}")
    else:
        print("[+] Gradle already set up.")
        
    # 3. Patch local.properties in android_app to point to our portable SDK
    android_app_dir = os.path.join(base_dir, "android_app")
    local_properties = os.path.join(android_app_dir, "local.properties")
    sdk_path_escaped = sdk_dir.replace("\\", "/") # Gradle expects forward slashes
    with open(local_properties, "w", encoding="utf-8") as f:
        f.write(f"sdk.dir={sdk_path_escaped}\n")
    print(f"[+] Updated local.properties with SDK path.")
    
    # 4. Configure SDK Manager and download Android API platform
    sdkmanager_bat = os.path.join(sdk_cmdline_dir, "bin", "sdkmanager.bat")
    if not os.path.exists(sdkmanager_bat):
        print(f"[!] Error: sdkmanager.bat not found at {sdkmanager_bat}")
        sys.exit(1)
        
    # Prepare environment variables
    env = os.environ.copy()
    env["JAVA_HOME"] = jdk_dir
    # Add JDK bin to path
    env["PATH"] = os.path.join(jdk_dir, "bin") + ";" + env.get("PATH", "")
    
    # Accept Android SDK licenses
    print("[+] Accepting Android SDK licenses...")
    try:
        # Run license acceptance by piping y
        license_proc = subprocess.Popen(
            [sdkmanager_bat, f"--sdk_root={sdk_dir}", "--licenses"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
            text=True
        )
        # Send y to stdout for all licenses
        stdout, stderr = license_proc.communicate(input="y\ny\ny\ny\ny\ny\ny\ny\n", timeout=30)
        print("[+] Licenses accepted.")
    except Exception as e:
        print(f"[!] Error accepting licenses: {e}")
        
    # Download packages: platforms;android-34 and build-tools;34.0.0
    print("[+] Downloading Android API 34 platform & build-tools (approx 150MB)...")
    try:
        pkg_proc = subprocess.run(
            [sdkmanager_bat, f"--sdk_root={sdk_dir}", "platform-tools", "platforms;android-34", "build-tools;34.0.0"],
            env=env,
            check=False,
            capture_output=True,
            text=True
        )
        if pkg_proc.returncode == 0:
            print("[+] SDK packages installed successfully.")
        else:
            print(f"[!] SDK manager returned non-zero. Error: {pkg_proc.stderr}. Stdout: {pkg_proc.stdout}. Continuing anyway as packages may be installed.")
    except Exception as e:
        print(f"[!] SDK package installation encountered an error: {e}. Continuing anyway...")
        
    # 5. Patch IP Address in AppConfig.kt, DashboardFragment.kt & HistoryFragment.kt
    wifi_ip = get_local_ip()
    print(f"[+] Patching base URL and AppConfig default IP to active PC server IP: {wifi_ip}")
    
    app_config_path = os.path.join(android_app_dir, "app", "src", "main", "java", "com", "ecopulse", "app", "AppConfig.kt")
    if os.path.exists(app_config_path):
        with open(app_config_path, "r", encoding="utf-8") as f:
            content = f.read()
        patched_content = re.sub(
            r'const val DEFAULT_IP = "[^"]+"',
            f'const val DEFAULT_IP = "{wifi_ip}"',
            content
        )
        with open(app_config_path, "w", encoding="utf-8") as f:
            f.write(patched_content)
        print("[+] Patched AppConfig.kt default IP successfully.")

    dash_path = os.path.join(android_app_dir, "app", "src", "main", "java", "com", "ecopulse", "app", "DashboardFragment.kt")
    if os.path.exists(dash_path):
        with open(dash_path, "r", encoding="utf-8") as f:
            content = f.read()
        patched_content = re.sub(
            r'private (var|val) BASE_URL = "http://[^"]+"',
            f'private var BASE_URL = "http://{wifi_ip}:8000"',
            content
        )
        with open(dash_path, "w", encoding="utf-8") as f:
            f.write(patched_content)
        print("[+] Patched DashboardFragment.kt successfully.")

    hist_path = os.path.join(android_app_dir, "app", "src", "main", "java", "com", "ecopulse", "app", "HistoryFragment.kt")
    if os.path.exists(hist_path):
        with open(hist_path, "r", encoding="utf-8") as f:
            content = f.read()
        patched_content = re.sub(
            r'private (var|val) BASE_URL = "http://[^"]+"',
            f'private var BASE_URL = "http://{wifi_ip}:8000"',
            content
        )
        with open(hist_path, "w", encoding="utf-8") as f:
            f.write(patched_content)
        print("[+] Patched HistoryFragment.kt successfully.")

    user_db_path = os.path.join(android_app_dir, "app", "src", "main", "java", "com", "ecopulse", "app", "UserProfileDbHelper.kt")
    if os.path.exists(user_db_path):
        with open(user_db_path, "r", encoding="utf-8") as f:
            content = f.read()
        patched_content = re.sub(
            r'private (var|val) BASE_URL = "http://[^"]+"',
            f'private var BASE_URL = "http://{wifi_ip}:8000"',
            content
        )
        with open(user_db_path, "w", encoding="utf-8") as f:
            f.write(patched_content)
        print("[+] Patched UserProfileDbHelper.kt successfully.")

    # 6. Execute Gradle assembleDebug to build APK
    # Build in tools_dir (outside OneDrive) to prevent Windows/OneDrive file locking and MAX_PATH issues
    build_work_dir = os.path.join(tools_dir, "gradle_build")
    print(f"[+] Syncing Android project to local workspace outside OneDrive: {build_work_dir}...")
    import stat
    for root, dirs, files in os.walk(build_work_dir):
        for f in files:
            try:
                p = os.path.join(root, f)
                os.chmod(p, stat.S_IWRITE | stat.S_IREAD)
            except Exception:
                pass
    def ignore_patterns(src, names):
        return [n for n in names if n in ('.gradle', 'build')]
    os.makedirs(build_work_dir, exist_ok=True)
    shutil.copytree(android_app_dir, build_work_dir, ignore=ignore_patterns, dirs_exist_ok=True)
    
    # Ensure local.properties in build_work_dir is configured
    with open(os.path.join(build_work_dir, "local.properties"), "w", encoding="utf-8") as f:
        f.write(f"sdk.dir={sdk_path_escaped}\n")

    print("[+] Starting Gradle project compilation... This may take a minute...")
    gradle_bat = os.path.join(gradle_dir, "bin", "gradle.bat")
    if not os.path.exists(gradle_bat):
        print(f"[!] Error: gradle.bat not found at {gradle_bat}")
        sys.exit(1)
        
    try:
        compile_proc = subprocess.run(
            [gradle_bat, "clean", "assembleDebug", "--no-daemon"],
            cwd=build_work_dir,
            env=env,
            check=True,
            capture_output=True,
            text=True
        )
        print("[+] Gradle build succeeded!")
    except subprocess.CalledProcessError as e:
        print(f"[!] Gradle compilation failed: {e.stdout}\nError:\n{e.stderr}")
        sys.exit(1)
        
    # 7. Copy final APK to root folder and phone
    compiled_apk_1 = os.path.join(build_work_dir, "app", "build", "outputs", "apk", "debug", "app-debug.apk")
    compiled_apk_2 = os.path.join(android_app_dir, "app", "build", "outputs", "apk", "debug", "app-debug.apk")
    compiled_apk = compiled_apk_1 if os.path.exists(compiled_apk_1) else compiled_apk_2
    target_apk = os.path.join(base_dir, "EcoPulse_Pollution_Monitor.apk")
    target_apk_short = os.path.join(base_dir, "EcoPulse.apk")
    phone_download_dir = r"C:\Users\girish naik b\CrossDevice\POCO X7 Pro\storage\Download"
    
    if os.path.exists(compiled_apk):
        shutil.copy2(compiled_apk, target_apk)
        shutil.copy2(compiled_apk, target_apk_short)
        print(f"[+] Saved {target_apk}")
        print(f"[+] Saved {target_apk_short}")
        
        # Copy to Laptop Desktop & Downloads
        desktop_dir = r"C:\Users\girish naik b\OneDrive\Attachments\Desktop"
        downloads_dir = r"C:\Users\girish naik b\Downloads"
        for folder in [desktop_dir, downloads_dir]:
            if os.path.exists(folder):
                for fname in ["EcoPulse.apk", "EcoPulse_Latest.apk", "EcoPulse_v5_Updated.apk"]:
                    try:
                        dest = os.path.join(folder, fname)
                        shutil.copy2(compiled_apk, dest)
                        print(f"[+] Saved to: {dest}")
                    except Exception as e:
                        print(f"[!] Note for {folder}: {e}")

        if os.path.exists(phone_download_dir):
            phone_apk_names = [
                "EcoPulse.apk",
                "EcoPulse_Latest.apk",
                "EcoPulse_v5_Updated.apk",
                "EcoPulse_Pollution_Monitor.apk",
                "AQI_Monitor.apk"
            ]
            for dest_name in phone_apk_names:
                p_apk = os.path.join(phone_download_dir, dest_name)
                try:
                    subprocess.run(
                        ["powershell", "-Command", f"Set-ItemProperty -Path '{p_apk}' -Name IsReadOnly -Value $false -ErrorAction SilentlyContinue; Copy-Item -Path '{compiled_apk}' -Destination '{p_apk}' -Force"],
                        capture_output=True,
                        text=True
                    )
                    print(f"[+] Copied directly to POCO X7 Pro Download folder: {dest_name}")
                except Exception as e:
                    print(f"[!] Phone copy note for {dest_name}: {e}")
        print("=" * 70)
        print("                   BUILD SUCCESSFUL!")
        print("=" * 70)
        print(f"[+] Final Android App Installer (APK) created at:")
        print(f"    {target_apk_short}")
        print(f"[+] Size: {os.path.getsize(target_apk_short) // (1024*1024)} MB")
        print("\nNext Steps:")
        print("1. Install 'EcoPulse.apk' directly on your phone from Downloads.")
        print("2. The app will launch directly into the Pollution Monitor Dashboard.")
        print("=" * 70)
        
        # Cleanup zip files to save workspace disk space
        try:
            if os.path.exists(jdk_zip): os.remove(jdk_zip)
            if os.path.exists(sdk_zip): os.remove(sdk_zip)
            if os.path.exists(gradle_zip): os.remove(gradle_zip)
        except Exception:
            pass
    else:
        print("[!] Error: Compilation completed but build output APK was not found.")
        sys.exit(1)

import re
if __name__ == "__main__":
    main()
