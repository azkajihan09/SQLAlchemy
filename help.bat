@echo off
:: help.bat
:: Menampilkan bantuan dan daftar semua batch files

title Help - Auto Reload Browser
color 0F

:MENU
cls
echo.
echo ============================================
echo          HELP - AUTO RELOAD BROWSER
echo ============================================
echo.
echo 📋 DAFTAR FILE BATCH TERSEDIA:
echo.
echo 🚀 MAIN FILES:
echo 1. START.bat              - Main entry point
echo 2. quick_start.bat        - Menu utama dengan semua pilihan
echo 3. setup.bat             - Setup lengkap untuk pertama kali
echo.
echo 🎯 MONITORING:
echo 4. start_dashboard.bat    - Dashboard mode (RECOMMENDED)
echo 5. start_selenium.bat     - Selenium mode (Advanced)
echo 6. monitor_pa_amuntai.bat - Preset PA Amuntai monitoring
echo 7. auto_monitor.bat       - Auto monitoring dengan timer
echo.
echo 🔧 MANAGEMENT:
echo 8. url_manager.bat        - Kelola URL (tambah/edit/hapus)
echo 9. manage_urls.bat        - Alias untuk url_manager.bat
echo 10. add_url_quick.bat     - Tambah URL via command line
echo.
echo 📦 SETUP ^& MAINTENANCE:
echo 11. install_dependencies.bat - Install semua dependencies
echo 12. create_shortcuts.bat     - Buat shortcut desktop
echo 13. cleanup.bat             - Bersihkan file temporary
echo 14. show_config.bat         - Tampilkan konfigurasi URL
echo.
echo ============================================
echo.
echo Pilih untuk melihat detail:
echo A. 📖 Cara penggunaan umum
echo B. 🚀 Quick start guide
echo C. 🔧 Advanced usage
echo D. 🆘 Troubleshooting
echo 0. 🚪 Keluar
echo.
set /p choice="Pilih (A/B/C/D/0): "

if /i "%choice%"=="A" goto USAGE
if /i "%choice%"=="B" goto QUICKSTART  
if /i "%choice%"=="C" goto ADVANCED
if /i "%choice%"=="D" goto TROUBLE
if "%choice%"=="0" exit /b
goto MENU

:USAGE
cls
echo.
echo 📖 CARA PENGGUNAAN UMUM
echo ========================
echo.
echo 1. PERTAMA KALI:
echo    setup.bat                  # Setup lengkap
echo.
echo 2. PENGGUNAAN HARIAN:
echo    START.bat                  # Menu utama
echo    start_dashboard.bat        # Langsung dashboard
echo.
echo 3. MONITORING PA AMUNTAI:
echo    monitor_pa_amuntai.bat     # Preset PA Amuntai
echo.
echo 4. KELOLA URL:
echo    url_manager.bat            # Tambah/edit URL
echo.
pause
goto MENU

:QUICKSTART
cls
echo.
echo 🚀 QUICK START GUIDE
echo ====================
echo.
echo STEP 1: Double-click setup.bat
echo         (Install dependencies dan setup awal)
echo.
echo STEP 2: Double-click START.bat
echo         (Menu utama)
echo.
echo STEP 3: Pilih mode monitoring:
echo         - Dashboard (Recommended)
echo         - Selenium (Advanced)
echo.
echo SHORTCUT: Double-click start_dashboard.bat
echo          untuk langsung mulai monitoring
echo.
pause
goto MENU

:ADVANCED
cls
echo.
echo 🔧 ADVANCED USAGE
echo =================
echo.
echo COMMAND LINE:
echo add_url_quick.bat "Nama" "URL" 30
echo auto_monitor.bat 120          # Monitor 120 menit
echo.
echo AUTOMATION:
echo - Gunakan Windows Task Scheduler
echo - Jadwalkan auto_monitor.bat
echo - Setup startup shortcut
echo.
echo CUSTOMIZATION:
echo - Edit urls_config.py
echo - Modify batch files
echo - Create custom presets
echo.
pause
goto MENU

:TROUBLE
cls
echo.
echo 🆘 TROUBLESHOOTING
echo ==================
echo.
echo MASALAH UMUM:
echo.
echo 1. Python tidak ditemukan:
echo    - Install Python dari python.org
echo    - Jalankan install_dependencies.bat
echo.
echo 2. Browser tidak buka:
echo    - Pastikan Chrome terinstall
echo    - Coba mode dashboard dulu
echo.
echo 3. URL tidak load:
echo    - Cek koneksi internet
echo    - Jalankan show_config.bat
echo    - Edit dengan url_manager.bat
echo.
echo 4. File error:
echo    - Jalankan cleanup.bat
echo    - Restart command prompt
echo.
pause
goto MENU