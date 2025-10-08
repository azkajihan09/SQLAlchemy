@echo off
:: setup.bat
:: Setup lengkap Auto Reload Browser untuk pertama kali

title Setup - Auto Reload Browser
color 0D

echo.
echo ============================================
echo         SETUP - AUTO RELOAD BROWSER
echo ============================================
echo.
echo Setup lengkap untuk pertama kali menggunakan
echo Auto Reload Browser
echo.

echo 📦 Step 1: Install Dependencies...
call install_dependencies.bat

echo.
echo 🔗 Step 2: Setup URL Configuration...
echo Membuat konfigurasi default untuk PA Amuntai...

call monitor_pa_amuntai.bat

echo.
echo 🖥️ Step 3: Create Desktop Shortcuts...
call create_shortcuts.bat

echo.
echo ============================================
echo              SETUP COMPLETED!
echo ============================================
echo.
echo ✅ Dependencies terinstall
echo ✅ Konfigurasi URL sudah disetup
echo ✅ Desktop shortcuts sudah dibuat
echo.
echo 🎉 Auto Reload Browser siap digunakan!
echo.
echo Next steps:
echo - Double-click "Auto Reload Browser" di desktop
echo - Atau jalankan: START.bat
echo.
pause