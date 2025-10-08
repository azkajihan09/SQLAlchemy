@echo off
:: create_shortcuts.bat
:: Membuat shortcut desktop untuk akses cepat

title Create Shortcuts - Auto Reload Browser
color 0E

echo.
echo ============================================
echo    CREATE SHORTCUTS - AUTO RELOAD BROWSER
echo ============================================
echo.
echo Membuat shortcut di desktop untuk akses cepat...
echo.

:: Get desktop path
for /f "tokens=3*" %%i in ('reg query "HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders" /v Desktop') do set desktop=%%i %%j

set current_dir=%cd%

:: Buat VBS script untuk membuat shortcut
echo Set WshShell = WScript.CreateObject("WScript.Shell") > create_shortcut.vbs
echo Set Shortcut = WshShell.CreateShortcut("%desktop%\Auto Reload Browser.lnk") >> create_shortcut.vbs
echo Shortcut.TargetPath = "%current_dir%\START.bat" >> create_shortcut.vbs
echo Shortcut.WorkingDirectory = "%current_dir%" >> create_shortcut.vbs
echo Shortcut.Description = "Auto Reload Browser - Quick Start" >> create_shortcut.vbs
echo Shortcut.IconLocation = "shell32.dll,14" >> create_shortcut.vbs
echo Shortcut.Save >> create_shortcut.vbs

:: Shortcut untuk Dashboard
echo Set Shortcut2 = WshShell.CreateShortcut("%desktop%\Dashboard Monitor.lnk") >> create_shortcut.vbs
echo Shortcut2.TargetPath = "%current_dir%\start_dashboard.bat" >> create_shortcut.vbs
echo Shortcut2.WorkingDirectory = "%current_dir%" >> create_shortcut.vbs
echo Shortcut2.Description = "Dashboard Mode - Auto Reload Browser" >> create_shortcut.vbs
echo Shortcut2.IconLocation = "shell32.dll,13" >> create_shortcut.vbs
echo Shortcut2.Save >> create_shortcut.vbs

:: Shortcut untuk PA Amuntai Monitor
echo Set Shortcut3 = WshShell.CreateShortcut("%desktop%\PA Amuntai Monitor.lnk") >> create_shortcut.vbs
echo Shortcut3.TargetPath = "%current_dir%\monitor_pa_amuntai.bat" >> create_shortcut.vbs
echo Shortcut3.WorkingDirectory = "%current_dir%" >> create_shortcut.vbs
echo Shortcut3.Description = "PA Amuntai Monitoring" >> create_shortcut.vbs
echo Shortcut3.IconLocation = "shell32.dll,15" >> create_shortcut.vbs
echo Shortcut3.Save >> create_shortcut.vbs

:: Jalankan VBS script
cscript //nologo create_shortcut.vbs

:: Hapus temporary file
del create_shortcut.vbs

echo ✅ Shortcut berhasil dibuat di desktop:
echo    - Auto Reload Browser (Main Menu)
echo    - Dashboard Monitor (Quick Dashboard)
echo    - PA Amuntai Monitor (Preset PA Amuntai)
echo.
echo 🎯 Sekarang Anda bisa akses dari desktop dengan double-click!
echo.
pause