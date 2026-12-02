# Android APK Compilation Guide

To package the **EcoPulse mobile dashboard** into an Android installation package (`.apk`), follow the helper preparation instructions first, then choose one of the three compilation methods below.

---

## 🛠️ Step 0: Run the Mobile Preparer Script

First, execute the Python prep script. This packages the static assets and **injects your PC's active Wi-Fi IP address** into the mobile code. This ensures the app on your physical phone can communicate with the Python backend server running on your computer.

Run this command in your terminal:
```bash
python build_apk_helper.py
```
This cleans the compilation folder and populates `cordova_app/www` with index.html, CSS styles, and patched JS files.

---

## 📦 Option 1: Local Packaging (Apache Cordova CLI)
*Best for: Users with Node.js and Android SDK tools installed locally.*

Apache Cordova wraps our HTML5/CSS/JS frontend code into a native Android WebView app container.

### Prerequisites:
1. **Node.js** installed on your PC ([Download Node.js](https://nodejs.org/)).
2. **Java Development Kit (JDK 11 or 17)** installed.
3. **Android SDK & Build Tools** installed (via Android Studio).

### Execution Commands:
1. Open PowerShell / Command Prompt as Administrator and install Cordova globally:
   ```bash
   npm install -g cordova
   ```
2. Navigate to the generated Cordova directory:
   ```bash
   cd cordova_app
   ```
3. Add the Android platform structure:
   ```bash
   cordova platform add android
   ```
4. Compile the APK package:
   ```bash
   cordova build android
   ```
5. **Success!** Your compiled Android installer will be generated at:
   `cordova_app/platforms/android/app/build/outputs/apk/debug/app-debug.apk`

---

## ☁️ Option 2: Cloud Packaging (Google Colab + Buildozer) - *Recommended*
*Best for: Users who want an APK but want to avoid installing massive Android SDKs, JDKs, and Gradle compilers locally.*

Buildozer runs inside a free cloud-based Google Colab notebook (Linux system) and downloads the Android NDK/SDK packages in the background to build the APK.

### Steps:
1. Go to [Google Colab](https://colab.research.google.com/) and create a **New Notebook**.
2. Run these commands in a cell to install Buildozer dependencies (press shift+enter):
   ```python
   !pip install buildozer cython openjdk-8-jdk-headless
   ```
3. Initialize buildozer in the notebook:
   ```python
   !buildozer init
   ```
4. Zip and upload your `frontend/` folder assets or the Kivy code, adjust `buildozer.spec` (change app name to `EcoPulse` and package to `com.ecopulse.app`).
5. Run the build in debug mode:
   ```python
   !buildozer -v android debug
   ```
6. Download the compiled `.apk` directly from the Colab file tree panel!

---

## ⚡ Option 3: Instant Browser-based Webview Wrappers (No Tools Setup)
*Best for: Compiling a test APK in less than 60 seconds with zero terminal usage.*

Since the mobile dashboard is fully responsive, you can wrap your live PC server IP address into an APK using free online services.

### Steps:
1. Ensure your PC is running the system:
   ```bash
   python run.py
   ```
2. Look at the output of the command and copy your **Mobile Web App URL** (e.g., `http://192.168.1.5:8000`).
3. Connect your Android phone and PC to the **same Wi-Fi network**.
4. Open one of these free online APK generator services in your web browser:
   *   [AppsGeyser Website-to-App Converter](https://appsgeyser.com/create-website-app/)
   *   [Median.co WebView Generator](https://median.co/)
5. Paste your URL (e.g. `http://192.168.1.5:8000`) into the builder input field.
6. Click **Generate/Build**.
7. Download the `.apk` file, transfer it to your phone, allow "Unknown Sources" installation in settings, and run it! The app will stream real-time data from the Python simulator running on your computer.
