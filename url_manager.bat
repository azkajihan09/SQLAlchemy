@echo off
:: url_manager.bat
:: Batch file untuk mengelola URL monitoring

title URL Manager - Auto Reload Browser
color 0E

echo.
echo ============================================
echo      URL MANAGER - AUTO RELOAD BROWSER
echo ============================================
echo.
echo Tool untuk mengelola URL yang akan di-monitor:
echo - Tambah URL baru
echo - Edit URL yang sudah ada  
echo - Hapus URL
echo - Lihat semua URL
echo.
echo Memulai URL Manager...
echo.

:: Jalankan URL Manager
python url_manager.py

echo.
echo URL Manager telah ditutup.
pause