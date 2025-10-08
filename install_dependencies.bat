@echo off
:: install_dependencies.bat
:: Batch file untuk install semua dependencies yang diperlukan

title Install Dependencies - Auto Reload Browser
color 0D

echo.
echo ============================================
echo   INSTALL DEPENDENCIES - AUTO RELOAD BROWSER
echo ============================================
echo.
echo Script ini akan menginstall semua dependencies
echo yang diperlukan untuk menjalankan Auto Reload Browser
echo.

:: Cek apakah Python terinstall
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python tidak ditemukan!
    echo    Silakan install Python terlebih dahulu dari:
    echo    https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo ✅ Python ditemukan:
python --version
echo.

echo Installing dependencies...
echo.

echo 📦 Installing Selenium...
pip install selenium

echo.
echo 📦 Installing WebDriver Manager...
pip install webdriver-manager

echo.
echo 📦 Installing optional packages...
pip install requests beautifulsoup4

echo.
echo ============================================
echo           INSTALLATION COMPLETED!
echo ============================================
echo.
echo Dependencies yang terinstall:
pip list | findstr selenium
pip list | findstr webdriver-manager
echo.
echo Sekarang Anda dapat menjalankan:
echo - start_dashboard.bat (RECOMMENDED)
echo - start_selenium.bat
echo - quick_start.bat
echo.
pause