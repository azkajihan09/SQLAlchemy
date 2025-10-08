@echo off
:: add_url_quick.bat
:: Batch file untuk menambah URL dengan cepat via command line

title Quick Add URL - Auto Reload Browser
color 0F

echo.
echo ============================================
echo       QUICK ADD URL - AUTO RELOAD BROWSER
echo ============================================
echo.

if "%~1"=="" (
    echo Usage: add_url_quick.bat "Nama URL" "URL lengkap" [interval]
    echo.
    echo Contoh:
    echo add_url_quick.bat "PA Amuntai News" "https://pa-amuntai.go.id" 60
    echo.
    echo Atau jalankan tanpa parameter untuk input interaktif:
    echo.
    
    set /p name="Masukkan nama display: "
    set /p url="Masukkan URL lengkap: "
    set /p interval="Masukkan interval refresh (detik, default 30): "
    
    if "%interval%"=="" set interval=30
) else (
    set name=%~1
    set url=%~2
    set interval=%~3
    if "%interval%"=="" set interval=30
)

echo.
echo Menambahkan URL:
echo Nama: %name%
echo URL: %url%
echo Interval: %interval% detik
echo.

:: Buat temporary Python script untuk menambah URL
echo import sys > temp_add_url.py
echo sys.path.append('.') >> temp_add_url.py
echo try: >> temp_add_url.py
echo     from urls_config import urls_config, preset_urls >> temp_add_url.py
echo except ImportError: >> temp_add_url.py
echo     urls_config = [] >> temp_add_url.py
echo     preset_urls = [] >> temp_add_url.py
echo. >> temp_add_url.py
echo new_url = {'name': '%name%', 'url': '%url%', 'interval': int('%interval%')} >> temp_add_url.py
echo urls_config.append(new_url) >> temp_add_url.py
echo. >> temp_add_url.py
echo # Write back to config file >> temp_add_url.py
echo import json >> temp_add_url.py
echo config_content = f'''# urls_config.py\n# File konfigurasi URL untuk Auto Reload Browser\n\n# Daftar URL yang akan di-monitor\n# Format: {{'name': 'Nama Display', 'url': 'URL Lengkap', 'interval': waktu_dalam_detik}}\n\nurls_config = {json.dumps(urls_config, indent=4, ensure_ascii=False)}\n\n# URL Preset yang sering digunakan (untuk quick add)\npreset_urls = {json.dumps(preset_urls, indent=4, ensure_ascii=False)}''' >> temp_add_url.py
echo. >> temp_add_url.py
echo with open('urls_config.py', 'w', encoding='utf-8') as f: >> temp_add_url.py
echo     f.write(config_content) >> temp_add_url.py
echo. >> temp_add_url.py
echo print('✅ URL berhasil ditambahkan!') >> temp_add_url.py

:: Jalankan script
python temp_add_url.py

:: Hapus temporary script
del temp_add_url.py

echo.
pause