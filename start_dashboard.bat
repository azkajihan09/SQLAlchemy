@echo off
:: start_dashboard.bat
:: Batch file untuk memulai Auto Reload Browser Dashboard dengan cepat

title Auto Reload Browser - Dashboard Mode
color 0A

echo.
echo ============================================
echo    AUTO RELOAD BROWSER - DASHBOARD MODE
echo ============================================
echo.
echo Memulai dashboard monitoring...
echo Browser akan terbuka otomatis dengan dashboard
echo.
echo Tekan Ctrl+C untuk menghentikan
echo.

:: Jalankan script dengan mode dashboard (pilihan 2)
echo 2| python reload_advanced.py

echo.
echo Dashboard telah ditutup.
pause
