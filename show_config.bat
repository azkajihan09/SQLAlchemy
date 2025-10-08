@echo off
:: show_config.bat
:: Menampilkan konfigurasi URL yang terdaftar

title Show Config - Auto Reload Browser
color 0B

echo.
echo ============================================
echo       SHOW CONFIG - AUTO RELOAD BROWSER
echo ============================================
echo.

python -c "
try:
    from urls_config import urls_config, preset_urls
    print('📊 KONFIGURASI URL MONITORING:')
    print('=' * 50)
    if urls_config:
        for i, cfg in enumerate(urls_config, 1):
            print(f'{i:2d}. 📱 {cfg[\"name\"]}')
            print(f'    🔗 URL: {cfg[\"url\"][:60]}...' if len(cfg['url']) > 60 else f'    🔗 URL: {cfg[\"url\"]}')
            print(f'    ⏰ Interval: {cfg[\"interval\"]} detik')
            print()
        print(f'📈 Total URL: {len(urls_config)}')
    else:
        print('❌ Tidak ada URL yang dikonfigurasi')
        
    if preset_urls:
        print()
        print('🎯 PRESET URLs TERSEDIA:')
        print('-' * 30)
        for i, preset in enumerate(preset_urls, 1):
            print(f'{i}. {preset[\"name\"]} ({preset[\"interval\"]}s)')
except ImportError:
    print('❌ File urls_config.py tidak ditemukan!')
    print('   Jalankan url_manager.bat untuk setup konfigurasi.')
except Exception as e:
    print(f'❌ Error: {e}')
"

echo.
pause