# reload_simple.py
import webbrowser
import time
import threading
import os
import subprocess
import sys

class SimpleBrowserReloader:
    def __init__(self):
        self.running = False
        self.processes = []
    
    def open_multiple_tabs(self, urls):
        """Buka multiple tabs di browser default"""
        print("=== SIMPLE BROWSER AUTO RELOAD ===")
        print(f"Membuka {len(urls)} tab...")
        
        for i, url_config in enumerate(urls):
            url = url_config.get('url') if isinstance(url_config, dict) else url_config
            name = url_config.get('name', f'Tab-{i+1}') if isinstance(url_config, dict) else f'Tab-{i+1}'
            
            print(f"Membuka {name}: {url}")
            webbrowser.open_new_tab(url)
            time.sleep(1)  # Delay antar tab
        
        print("\nSemua tab telah dibuka di browser!")
        print("Untuk reload otomatis, gunakan extension browser atau script advanced.")
    
    def create_auto_refresh_html(self, url, interval=30):
        """Buat file HTML dengan auto refresh"""
        html_content = f'''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta http-equiv="refresh" content="{interval}">
    <title>Auto Refresh - PA Amuntai</title>
    <style>
        body {{
            margin: 0;
            padding: 0;
            font-family: Arial, sans-serif;
        }}
        .header {{
            background-color: #2c3e50;
            color: white;
            padding: 10px;
            text-align: center;
            position: fixed;
            top: 0;
            width: 100%;
            z-index: 1000;
        }}
        .content {{
            margin-top: 60px;
            height: calc(100vh - 60px);
        }}
        iframe {{
            width: 100%;
            height: 100%;
            border: none;
        }}
        .info {{
            font-size: 12px;
            opacity: 0.8;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h3>Auto Refresh Browser - PA Amuntai</h3>
        <div class="info">Refresh setiap {interval} detik | Last refresh: <span id="time"></span></div>
    </div>
    <div class="content">
        <iframe src="{url}" onload="updateTime()"></iframe>
    </div>
    
    <script>
        function updateTime() {{
            document.getElementById('time').textContent = new Date().toLocaleTimeString();
        }}
        
        // Update time immediately
        updateTime();
        
        // Show notification on refresh
        let refreshCount = localStorage.getItem('refreshCount') || 0;
        refreshCount++;
        localStorage.setItem('refreshCount', refreshCount);
        
        if (refreshCount > 1) {{
            console.log('Page refreshed #' + refreshCount + ' at ' + new Date().toLocaleTimeString());
        }}
    </script>
</body>
</html>
'''
        
        html_file = os.path.join(os.getcwd(), 'auto_refresh_pa_amuntai.html')
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return html_file
    
    def start_auto_refresh_browser(self, urls_config):
        """Buka browser dengan auto refresh HTML"""
        print("=== AUTO REFRESH BROWSER ===")
        
        for i, config in enumerate(urls_config):
            url = config.get('url')
            interval = config.get('interval', 30)
            name = config.get('name', f'Auto Refresh {i+1}')
            
            print(f"Membuat halaman auto-refresh untuk: {name}")
            html_file = self.create_auto_refresh_html(url, interval)
            
            # Buka file HTML di browser
            file_url = f'file:///{html_file.replace(os.sep, "/")}'
            webbrowser.open_new_tab(file_url)
            
            time.sleep(2)
        
        print(f"\nAuto-refresh browser telah dibuka!")
        print("File HTML telah dibuat di folder yang sama.")
        print("Browser akan refresh otomatis sesuai interval yang ditentukan.")
        
        return True

def main():
    # Konfigurasi URL
    urls_config = [
        {
            'name': 'PA Amuntai - Monitoring Artikel',
            'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=article&id=16301:pa-amuntai-hadiri-monev-triwulan-iii-proyeksi-triwulan-iv-pa-se-kalimantan-selatan-tahun-2025&catid=115&Itemid=539',
            'interval': 30  # refresh setiap 30 detik
        },
        # Tambahkan URL lain jika diperlukan
        # {
        #     'name': 'Website Lain',
        #     'url': 'https://example.com',
        #     'interval': 60
        # }
    ]
    
    reloader = SimpleBrowserReloader()
    
    print("=== AUTO RELOAD BROWSER CHROME ===")
    print("Pilih mode:")
    print("1. Buka multiple tabs biasa")
    print("2. Auto refresh dengan HTML wrapper (RECOMMENDED)")
    print("3. Manual - hanya tampilkan URL")
    
    try:
        choice = input("\nPilih mode (1/2/3): ").strip()
        
        if choice == "1":
            reloader.open_multiple_tabs(urls_config)
            
        elif choice == "2":
            reloader.start_auto_refresh_browser(urls_config)
            
        elif choice == "3":
            print("\n=== URL UNTUK MONITORING ===")
            for i, config in enumerate(urls_config):
                print(f"{i+1}. {config['name']}")
                print(f"   URL: {config['url']}")
                print(f"   Interval: {config['interval']} detik")
                print()
                
        else:
            print("Pilihan tidak valid!")
            
    except KeyboardInterrupt:
        print("\nProgram dibatalkan")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()