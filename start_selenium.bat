@echo off
:: start_selenium.bat
:: Batch file untuk memulai Auto Reload Browser dengan Selenium Mode

title Auto Reload Browser - Selenium Mode
color 0B

echo.
echo ============================================
echo   AUTO RELOAD BROWSER - SELENIUM MODE
echo ============================================
echo.
echo Mode ini akan membuka multiple Chrome windows
echo dengan auto reload otomatis menggunakan Selenium
echo.
echo PERSYARATAN:
echo - Chrome browser harus terinstall
echo - Selenium dan webdriver-manager harus terinstall
echo.
echo Memulai Selenium mode...
echo.

:: Jalankan script dengan mode selenium (pilihan 1)
echo 1| python reload_advanced.py

echo.
echo Selenium mode telah ditutup.
pause
