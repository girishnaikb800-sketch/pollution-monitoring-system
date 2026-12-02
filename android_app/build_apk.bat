@echo off
set "JAVA_HOME=C:\Users\girish naik b\EcoPulseTools\jdk17"
set "PATH=C:\Users\girish naik b\EcoPulseTools\jdk17\bin;%PATH%"
cd /d "C:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\android_app"
call "C:\Users\girish naik b\EcoPulseTools\gradle-8.2\bin\gradle.bat" :app:packageDebug :app:assembleDebug --rerun-tasks
