@echo off
:: monitor_pa_amuntai.bat
:: Batch file khusus untuk monitoring PA Amuntai dengan konfigurasi preset

title Monitor PA Amuntai - Auto Reload Browser
color 0A

echo.
echo ============================================
echo      MONITOR PA AMUNTAI - AUTO RELOAD
echo ============================================
echo.
echo Monitoring khusus untuk website PA Amuntai:
echo - Artikel monitoring (setiap 30 detik)
echo - Beranda (setiap 60 detik) 
echo - Berita terbaru (setiap 45 detik)
echo.

:: Buat konfigurasi khusus PA Amuntai
echo # PA Amuntai Monitoring Configuration > pa_amuntai_config.py
echo urls_config = [ >> pa_amuntai_config.py
echo     { >> pa_amuntai_config.py
echo         'name': 'PA Amuntai - Artikel Monitoring', >> pa_amuntai_config.py
echo         'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=article&id=16301:pa-amuntai-hadiri-monev-triwulan-iii-proyeksi-triwulan-iv-pa-se-kalimantan-selatan-tahun-2025&catid=115&Itemid=539', >> pa_amuntai_config.py
echo         'interval': 30 >> pa_amuntai_config.py
echo     }, >> pa_amuntai_config.py
echo     { >> pa_amuntai_config.py
echo         'name': 'PA Amuntai - Beranda', >> pa_amuntai_config.py
echo         'url': 'https://pa-amuntai.go.id/', >> pa_amuntai_config.py
echo         'interval': 60 >> pa_amuntai_config.py
echo     }, >> pa_amuntai_config.py
echo     { >> pa_amuntai_config.py
echo         'name': 'PA Amuntai - Berita Terbaru', >> pa_amuntai_config.py
echo         'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=category&layout=blog&id=115&Itemid=539', >> pa_amuntai_config.py
echo         'interval': 45 >> pa_amuntai_config.py
echo     } >> pa_amuntai_config.py
echo ] >> pa_amuntai_config.py
echo preset_urls = [] >> pa_amuntai_config.py

:: Copy ke urls_config.py
copy pa_amuntai_config.py urls_config.py >nul

echo Konfigurasi PA Amuntai telah disetup!
echo Memulai dashboard monitoring...
echo.

:: Jalankan dashboard
echo 2| python reload_advanced.py

:: Cleanup
del pa_amuntai_config.py

echo.
echo Monitoring PA Amuntai selesai.
pause