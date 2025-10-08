@echo off
:: quick_start.bat
:: Batch file untuk quick start semua fitur Auto Reload Browser

title Auto Reload Browser - Quick Start
color 0C

:MENU
cls
echo.
echo ============================================
echo     AUTO RELOAD BROWSER - QUICK START
echo ============================================
echo.
echo Pilih aksi yang ingin dilakukan:
echo.
echo 1. 🚀 Start Dashboard (RECOMMENDED)
echo 2. 💻 Start Selenium Mode  
echo 3. 🔧 Kelola URL (Tambah/Edit/Hapus)
echo 4. 📋 Lihat URL yang dikonfigurasi
echo 5. 📖 Install Dependencies
echo 6. 🧪 Test Mode (Simple Tabs)
echo 7. 🖥️  Create Desktop Shortcuts
echo 8. 🧹 Cleanup Temp Files
echo 9. ❓ Help ^& Documentation
echo 0. 🚪 Keluar
echo.
echo ============================================
set /p choice="Pilih menu (0-9): "

if "%choice%"=="1" (
    echo.
    echo Memulai Dashboard Mode...
    call start_dashboard.bat
    goto MENU
)

if "%choice%"=="2" (
    echo.
    echo Memulai Selenium Mode...
    call start_selenium.bat
    goto MENU
)

if "%choice%"=="3" (
    echo.
    echo Membuka URL Manager...
    call url_manager.bat
    goto MENU
)

if "%choice%"=="4" (
    echo.
    echo Menampilkan konfigurasi URL...
    python -c "try: from urls_config import urls_config; [print(f'{i+1}. {cfg[\"name\"]} - {cfg[\"interval\"]}s') for i, cfg in enumerate(urls_config)]; print(f'\nTotal: {len(urls_config)} URL') except: print('File urls_config.py tidak ditemukan!')"
    echo.
    pause
    goto MENU
)

if "%choice%"=="5" (
    echo.
    echo Installing dependencies...
    pip install selenium webdriver-manager
    echo.
    echo Dependencies installation completed!
    pause
    goto MENU
)

if "%choice%"=="6" (
    echo.
    echo Memulai Test Mode (Simple Tabs)...
    echo 3| python reload_advanced.py
    goto MENU
)

if "%choice%"=="7" (
    echo.
    echo Membuat desktop shortcuts...
    call create_shortcuts.bat
    goto MENU
)

if "%choice%"=="8" (
    echo.
    echo Cleanup temp files...
    call cleanup.bat
    goto MENU
)

if "%choice%"=="9" (
    echo.
    echo Opening help documentation...
    call help.bat
    goto MENU
)

if "%choice%"=="0" (
    echo.
    echo Terima kasih telah menggunakan Auto Reload Browser!
    exit /b
)

echo.
echo Pilihan tidak valid! Silakan coba lagi.
pause
goto MENU
