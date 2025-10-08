@echo off
:: auto_monitor.bat
:: Batch file untuk monitoring otomatis tanpa user interaction

title Auto Monitor - Auto Reload Browser
color 0A

:: Parameter: durasi monitoring dalam menit (default 60)
set duration=%1
if "%duration%"=="" set duration=60

echo.
echo ============================================
echo      AUTO MONITOR - AUTO RELOAD BROWSER
echo ============================================
echo.
echo Monitoring otomatis akan berjalan selama %duration% menit
echo Mulai: %date% %time%
echo.

:: Hitung end time
set /a end_seconds=%duration% * 60
echo Durasi: %duration% menit (%end_seconds% detik)
echo.

:: Buat script Python untuk monitoring dengan timeout
echo import time > auto_monitor_temp.py
echo import threading >> auto_monitor_temp.py
echo import sys >> auto_monitor_temp.py
echo import os >> auto_monitor_temp.py
echo. >> auto_monitor_temp.py
echo # Auto monitoring dengan timeout >> auto_monitor_temp.py
echo duration = %end_seconds% >> auto_monitor_temp.py
echo. >> auto_monitor_temp.py
echo def monitor_with_timeout(): >> auto_monitor_temp.py
echo     import subprocess >> auto_monitor_temp.py
echo     # Start dashboard in background >> auto_monitor_temp.py
echo     process = subprocess.Popen(['python', 'reload_advanced.py'], stdin=subprocess.PIPE, text=True) >> auto_monitor_temp.py
echo     process.stdin.write('2\n') >> auto_monitor_temp.py
echo     process.stdin.flush() >> auto_monitor_temp.py
echo     return process >> auto_monitor_temp.py
echo. >> auto_monitor_temp.py
echo print(f'Starting auto monitor for {duration} seconds...') >> auto_monitor_temp.py
echo process = monitor_with_timeout() >> auto_monitor_temp.py
echo. >> auto_monitor_temp.py
echo # Wait for specified duration >> auto_monitor_temp.py
echo time.sleep(duration) >> auto_monitor_temp.py
echo. >> auto_monitor_temp.py
echo print('Stopping auto monitor...') >> auto_monitor_temp.py
echo process.terminate() >> auto_monitor_temp.py
echo print('Auto monitor completed.') >> auto_monitor_temp.py

:: Jalankan monitoring
python auto_monitor_temp.py

:: Cleanup
del auto_monitor_temp.py

echo.
echo Selesai: %date% %time%
echo Auto monitoring telah berhenti.
echo.

:: Log completion
echo [%date% %time%] Auto monitor completed (%duration% minutes) >> auto_monitor_log.txt

pause