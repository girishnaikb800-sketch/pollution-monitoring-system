@echo off
set "JAVA_HOME=C:\Users\girish naik b\EcoPulseTools\jdk17"
set "ANDROID_HOME=C:\Users\girish naik b\EcoPulseTools\android_sdk"
set "PATH=%JAVA_HOME%\bin;%PATH%"
cd /d "C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app"
call "C:\Users\girish naik b\EcoPulseTools\gradle-8.2\bin\gradle.bat" :app:assembleDebug --no-daemon
if %ERRORLEVEL% EQU 0 (
    set "BUILT_APK=C:\Users\girish naik b\.ecopulse_build\EcoPulse\app\outputs\apk\debug\app-debug.apk"
    copy /y "%BUILT_APK%" "C:\Users\girish naik b\OneDrive\Attachments\Desktop\EcoPulse_Pollution_Monitor.apk"
    copy /y "%BUILT_APK%" "C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\EcoPulse_Pollution_Monitor.apk"
    copy /y "%BUILT_APK%" "C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\EcoPulse_Pollution_Monitor.apk"
    copy /y "%BUILT_APK%" "C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\backend\EcoPulse_Pollution_Monitor.apk"
    copy /y "%BUILT_APK%" "C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\frontend\EcoPulse_Pollution_Monitor.apk"
    echo [OK] EcoPulse_Pollution_Monitor.apk updated everywhere!
)
