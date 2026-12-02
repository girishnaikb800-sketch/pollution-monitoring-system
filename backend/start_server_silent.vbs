Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "c:\Users\girish naik b\OneDrive\Attachments\Desktop\projects\environmental_pollution_system\backend"
WshShell.Run "python main.py", 0, False
