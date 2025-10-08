@echo off
:: cleanup.bat
:: Membersihkan file temporary dan backup lama

title Cleanup - Auto Reload Browser
color 0D

echo.
echo ============================================
echo         CLEANUP - AUTO RELOAD BROWSER
echo ============================================
echo.
echo Membersihkan file temporary...
echo.

:: Hapus file temporary
if exist temp_*.py del temp_*.py
if exist *.tmp del *.tmp

:: Hapus backup lama (lebih dari 30 file)
if exist url_backups\ (
    echo Membersihkan backup lama...
    forfiles /p url_backups /m *.py /c "cmd /c del @path" /d -30 2>nul
)

:: Hapus log lama (lebih dari 7 hari)
if exist reload_log.txt (
    forfiles /m reload_log.txt /c "cmd /c del @path" /d -7 2>nul
)

echo.
echo ✅ Cleanup selesai!
echo.
pause