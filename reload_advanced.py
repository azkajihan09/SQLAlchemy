# reload_advanced.py
import time
import webbrowser
import threading
import os
import json
from datetime import datetime
try:
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from webdriver_manager.chrome import ChromeDriverManager
    SELENIUM_AVAILABLE = True
except ImportError:
    SELENIUM_AVAILABLE = False
    print("Selenium tidak terinstall. Menggunakan mode sederhana.")

class AdvancedBrowserReloader:
    def __init__(self):
        self.drivers = []
        self.running = False
        self.log_file = "reload_log.txt"
        
    def log_activity(self, message):
        """Log aktivitas ke file dan console"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] {message}"
        print(log_message)
        
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(log_message + "\n")
        except Exception as e:
            print(f"Error writing to log: {e}")
    
    def setup_chrome_driver(self, headless=False):
        """Setup Chrome driver dengan opsi lengkap"""
        if not SELENIUM_AVAILABLE:
            return None
            
        chrome_options = Options()
        
        # Opsi untuk performa dan keamanan
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--allow-running-insecure-content")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-background-timer-throttling")
        chrome_options.add_argument("--disable-renderer-backgrounding")
        chrome_options.add_argument("--disable-features=TranslateUI")
        
        # User agent untuk menghindari deteksi bot
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
        
        if headless:
            chrome_options.add_argument("--headless")
        
        try:
            self.log_activity("Menginstall/mencari ChromeDriver...")
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            self.log_activity("ChromeDriver berhasil disetup")
            return driver
        except Exception as e:
            self.log_activity(f"Error setup ChromeDriver: {e}")
            return None
    
    def reload_with_selenium(self, url, interval=30, tab_name="", max_retries=3):
        """Reload menggunakan Selenium dengan error handling"""
        retry_count = 0
        
        while retry_count < max_retries and self.running:
            driver = self.setup_chrome_driver()
            if not driver:
                self.log_activity(f"Gagal setup driver untuk {tab_name}")
                return
                
            self.drivers.append(driver)
            
            try:
                self.log_activity(f"Membuka {tab_name}: {url}")
                driver.get(url)
                driver.maximize_window()
                
                # Inject JavaScript untuk monitoring
                monitoring_script = """
                var reloadCount = 0;
                var startTime = new Date();
                
                function updateTitle() {
                    document.title = 'Auto Reload #' + reloadCount + ' - ' + document.title.replace(/Auto Reload #\d+ - /, '');
                }
                
                function showNotification() {
                    if (reloadCount > 0) {
                        console.log('Page reloaded #' + reloadCount + ' at ' + new Date().toLocaleTimeString());
                    }
                    reloadCount++;
                    updateTitle();
                }
                
                showNotification();
                """
                
                driver.execute_script(monitoring_script)
                
                while self.running:
                    time.sleep(interval)
                    if self.running:
                        try:
                            self.log_activity(f"Reloading {tab_name}")
                            driver.refresh()
                            
                            # Update counter setelah reload
                            driver.execute_script("showNotification();")
                            
                            # Cek apakah halaman masih responsif
                            driver.find_element("tag name", "body")
                            
                        except Exception as e:
                            self.log_activity(f"Error saat reload {tab_name}: {e}")
                            break
                
                break  # Keluar dari retry loop jika sukses
                        
            except Exception as e:
                self.log_activity(f"Error pada {tab_name}: {e}")
                retry_count += 1
                
                if retry_count < max_retries:
                    self.log_activity(f"Retry {retry_count}/{max_retries} untuk {tab_name}")
                    time.sleep(5)  # Wait before retry
                else:
                    self.log_activity(f"Gagal setelah {max_retries} percobaan untuk {tab_name}")
                    
            finally:
                if driver in self.drivers:
                    self.drivers.remove(driver)
                try:
                    driver.quit()
                except:
                    pass
    
    def create_monitoring_html(self, urls_config):
        """Buat HTML dashboard untuk monitoring semua URL"""
        html_content = '''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Browser Auto Reload Dashboard</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        .header {
            text-align: center;
            margin-bottom: 30px;
        }
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .stat-card {
            background: rgba(255,255,255,0.1);
            padding: 20px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
        }
        .url-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 20px;
        }
        .url-card {
            background: rgba(255,255,255,0.1);
            padding: 15px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
        }
        .url-frame {
            width: 100%;
            height: 300px;
            border: none;
            border-radius: 5px;
            background: white;
        }
        .controls {
            margin: 10px 0;
        }
        button {
            background: #4CAF50;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 5px;
            cursor: pointer;
            margin-right: 10px;
        }
        button:hover {
            background: #45a049;
        }
        .status {
            font-size: 12px;
            opacity: 0.8;
        }
        .url-input-section {
            background: rgba(255,255,255,0.1);
            padding: 10px;
            border-radius: 5px;
            display: none;
        }
        .url-input-section.active {
            display: block;
        }
        input[type="url"] {
            background: rgba(255,255,255,0.9);
            color: #333;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔄 Browser Auto Reload Dashboard</h1>
            <p>Monitoring multiple websites dengan auto refresh</p>
        </div>
        
        <div class="stats">
            <div class="stat-card">
                <h3>📊 Total URLs</h3>
                <div id="totalUrls">''' + str(len(urls_config)) + '''</div>
            </div>
            <div class="stat-card">
                <h3>⏰ Waktu Mulai</h3>
                <div id="startTime">-</div>
            </div>
            <div class="stat-card">
                <h3>🔄 Total Refresh</h3>
                <div id="totalRefresh">0</div>
            </div>
            <div class="stat-card">
                <h3>➕ Tambah URL</h3>
                <button onclick="showAddUrlForm()" style="width: 100%;">Add New URL</button>
            </div>
        </div>
        
        <!-- Add URL Form -->
        <div id="addUrlForm" style="display: none; background: rgba(255,255,255,0.1); padding: 20px; border-radius: 10px; margin-bottom: 20px;">
            <h3>➕ Tambah URL Baru</h3>
            <div style="margin-bottom: 10px;">
                <label style="display: block; margin-bottom: 5px;">Nama:</label>
                <input type="text" id="newUrlName" placeholder="Contoh: PA Amuntai - Beranda" 
                       style="width: 100%; padding: 8px; border: none; border-radius: 3px; color: #333;">
            </div>
            <div style="margin-bottom: 10px;">
                <label style="display: block; margin-bottom: 5px;">URL:</label>
                <input type="url" id="newUrlAddress" placeholder="https://example.com" 
                       style="width: 100%; padding: 8px; border: none; border-radius: 3px; color: #333;">
            </div>
            <div style="margin-bottom: 10px;">
                <label style="display: block; margin-bottom: 5px;">Interval (detik):</label>
                <input type="number" id="newUrlInterval" value="30" min="5" max="300"
                       style="width: 100px; padding: 8px; border: none; border-radius: 3px; color: #333;">
            </div>
            <button onclick="addNewUrl()" style="background: #4CAF50; margin-right: 10px;">Tambah</button>
            <button onclick="hideAddUrlForm()" style="background: #f44336;">Batal</button>
        </div>
        
        <div class="url-grid">'''
        
        for i, config in enumerate(urls_config):
            url = config.get('url')
            name = config.get('name', f'Website {i+1}')
            interval = config.get('interval', 30)
            
            html_content += f'''
            <div class="url-card">
                <h3>📱 {name}</h3>
                <div class="url-input-section" style="margin-bottom: 10px;">
                    <label style="display: block; font-size: 12px; margin-bottom: 5px;">URL:</label>
                    <input type="url" id="urlInput{i}" value="{url}" 
                           style="width: 70%; padding: 5px; border: none; border-radius: 3px; margin-right: 5px;">
                    <button onclick="changeUrl({i})" style="background: #2196F3;">Update</button>
                </div>
                <div class="controls">
                    <button onclick="refreshFrame({i})">Refresh Now</button>
                    <button onclick="toggleAutoRefresh({i})">Toggle Auto</button>
                    <button onclick="toggleEditMode({i})" style="background: #FF9800;">Edit URL</button>
                    <span class="status" id="status{i}">Auto: ON (Setiap {interval}s)</span>
                </div>
                <iframe src="{url}" class="url-frame" id="frame{i}"></iframe>
                <div class="status">
                    Last refresh: <span id="lastRefresh{i}">-</span> | 
                    Count: <span id="count{i}">0</span> |
                    Current URL: <span id="currentUrl{i}" style="font-size: 10px; word-break: break-all;">{url}</span>
                </div>
            </div>'''
        
        html_content += '''
        </div>
    </div>
    
    <script>
        let startTime = new Date();
        let refreshCounts = {};
        let autoRefreshEnabled = {};
        let refreshIntervals = {};
        
        // Initialize
        document.getElementById('startTime').textContent = startTime.toLocaleTimeString();
        
        const configs = ''' + json.dumps(urls_config) + ''';
        
        // Setup auto refresh untuk setiap frame
        configs.forEach((config, i) => {
            refreshCounts[i] = 0;
            autoRefreshEnabled[i] = true;
            
            refreshIntervals[i] = setInterval(() => {
                if (autoRefreshEnabled[i]) {
                    refreshFrame(i);
                }
            }, config.interval * 1000);
        });
        
        function refreshFrame(index) {
            const frame = document.getElementById('frame' + index);
            const countSpan = document.getElementById('count' + index);
            const lastRefreshSpan = document.getElementById('lastRefresh' + index);
            
            // Reload iframe
            frame.src = frame.src;
            
            // Update statistics
            refreshCounts[index]++;
            countSpan.textContent = refreshCounts[index];
            lastRefreshSpan.textContent = new Date().toLocaleTimeString();
            
            // Update total refresh count
            const total = Object.values(refreshCounts).reduce((a, b) => a + b, 0);
            document.getElementById('totalRefresh').textContent = total;
            
            console.log(`Refreshed frame ${index} at ${new Date().toLocaleTimeString()}`);
        }
        
        function toggleAutoRefresh(index) {
            autoRefreshEnabled[index] = !autoRefreshEnabled[index];
            const statusSpan = document.getElementById('status' + index);
            const config = configs[index];
            
            if (autoRefreshEnabled[index]) {
                statusSpan.textContent = `Auto: ON (Setiap ${config.interval}s)`;
                statusSpan.style.color = '#4CAF50';
            } else {
                statusSpan.textContent = 'Auto: OFF (Manual only)';
                statusSpan.style.color = '#f44336';
            }
        }
        
        function toggleEditMode(index) {
            const editSection = document.querySelector(`#frame${index}`).parentNode.querySelector('.url-input-section');
            editSection.classList.toggle('active');
        }
        
        function changeUrl(index) {
            const urlInput = document.getElementById('urlInput' + index);
            const newUrl = urlInput.value.trim();
            
            if (newUrl && newUrl.startsWith('http')) {
                const frame = document.getElementById('frame' + index);
                const currentUrlSpan = document.getElementById('currentUrl' + index);
                
                // Update iframe source
                frame.src = newUrl;
                
                // Update config
                configs[index].url = newUrl;
                
                // Update display
                currentUrlSpan.textContent = newUrl;
                
                // Reset counter
                refreshCounts[index] = 0;
                document.getElementById('count' + index).textContent = '0';
                
                // Hide edit section
                const editSection = document.querySelector(`#frame${index}`).parentNode.querySelector('.url-input-section');
                editSection.classList.remove('active');
                
                console.log(`URL changed for frame ${index}: ${newUrl}`);
                alert(`URL berhasil diubah ke: ${newUrl.substring(0, 50)}...`);
            } else {
                alert('Masukkan URL yang valid (harus dimulai dengan http:// atau https://)');
            }
        }
        
        // Update waktu setiap detik
        setInterval(() => {
            const now = new Date();
            const elapsed = Math.floor((now - startTime) / 1000);
            const hours = Math.floor(elapsed / 3600);
            const minutes = Math.floor((elapsed % 3600) / 60);
            const seconds = elapsed % 60;
            
            document.title = `Dashboard - Running ${hours}h ${minutes}m ${seconds}s`;
        }, 1000);
        
        function showAddUrlForm() {
            document.getElementById('addUrlForm').style.display = 'block';
        }
        
        function hideAddUrlForm() {
            document.getElementById('addUrlForm').style.display = 'none';
            // Clear form
            document.getElementById('newUrlName').value = '';
            document.getElementById('newUrlAddress').value = '';
            document.getElementById('newUrlInterval').value = '30';
        }
        
        function addNewUrl() {
            const name = document.getElementById('newUrlName').value.trim();
            const url = document.getElementById('newUrlAddress').value.trim();
            const interval = parseInt(document.getElementById('newUrlInterval').value) || 30;
            
            if (!name || !url) {
                alert('Nama dan URL harus diisi!');
                return;
            }
            
            if (!url.startsWith('http')) {
                alert('URL harus dimulai dengan http:// atau https://');
                return;
            }
            
            // Add to configs
            const newIndex = configs.length;
            const newConfig = { name: name, url: url, interval: interval };
            configs.push(newConfig);
            
            // Initialize tracking
            refreshCounts[newIndex] = 0;
            autoRefreshEnabled[newIndex] = true;
            
            // Create new card HTML
            const urlGrid = document.querySelector('.url-grid');
            const newCard = document.createElement('div');
            newCard.className = 'url-card';
            newCard.innerHTML = `
                <h3>📱 ${name}</h3>
                <div class="url-input-section">
                    <label style="display: block; font-size: 12px; margin-bottom: 5px;">URL:</label>
                    <input type="url" id="urlInput${newIndex}" value="${url}" 
                           style="width: 70%; padding: 5px; border: none; border-radius: 3px; margin-right: 5px;">
                    <button onclick="changeUrl(${newIndex})" style="background: #2196F3;">Update</button>
                </div>
                <div class="controls">
                    <button onclick="refreshFrame(${newIndex})">Refresh Now</button>
                    <button onclick="toggleAutoRefresh(${newIndex})">Toggle Auto</button>
                    <button onclick="toggleEditMode(${newIndex})" style="background: #FF9800;">Edit URL</button>
                    <button onclick="removeUrl(${newIndex})" style="background: #f44336;">Remove</button>
                    <span class="status" id="status${newIndex}">Auto: ON (Setiap ${interval}s)</span>
                </div>
                <iframe src="${url}" class="url-frame" id="frame${newIndex}"></iframe>
                <div class="status">
                    Last refresh: <span id="lastRefresh${newIndex}">-</span> | 
                    Count: <span id="count${newIndex}">0</span> |
                    Current URL: <span id="currentUrl${newIndex}" style="font-size: 10px; word-break: break-all;">${url}</span>
                </div>
            `;
            
            urlGrid.appendChild(newCard);
            
            // Setup auto refresh for new URL
            refreshIntervals[newIndex] = setInterval(() => {
                if (autoRefreshEnabled[newIndex]) {
                    refreshFrame(newIndex);
                }
            }, interval * 1000);
            
            // Update total count
            document.getElementById('totalUrls').textContent = configs.length;
            
            // Hide form
            hideAddUrlForm();
            
            console.log(`Added new URL: ${name} - ${url}`);
            alert(`URL berhasil ditambahkan: ${name}`);
        }
        
        function removeUrl(index) {
            if (confirm(`Hapus URL: ${configs[index].name}?`)) {
                // Clear interval
                if (refreshIntervals[index]) {
                    clearInterval(refreshIntervals[index]);
                    delete refreshIntervals[index];
                }
                
                // Remove from DOM
                const frame = document.getElementById('frame' + index);
                if (frame) {
                    frame.parentNode.remove();
                }
                
                // Remove from configs (mark as removed)
                configs[index] = null;
                
                // Clean up tracking
                delete refreshCounts[index];
                delete autoRefreshEnabled[index];
                
                // Update total count
                const activeCount = configs.filter(c => c !== null).length;
                document.getElementById('totalUrls').textContent = activeCount;
                
                console.log(`Removed URL at index ${index}`);
                alert('URL berhasil dihapus!');
            }
        }
    </script>
</body>
</html>'''
        
        dashboard_file = os.path.join(os.getcwd(), 'monitoring_dashboard.html')
        with open(dashboard_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return dashboard_file
    
    def start_monitoring(self, urls_config, mode="selenium"):
        """Start monitoring dengan berbagai mode"""
        self.running = True
        self.log_activity("=== MEMULAI AUTO RELOAD BROWSER ===")
        self.log_activity(f"Mode: {mode}")
        self.log_activity(f"Monitoring {len(urls_config)} URL")
        
        if mode == "selenium" and SELENIUM_AVAILABLE:
            threads = []
            
            for i, config in enumerate(urls_config):
                url = config.get('url')
                interval = config.get('interval', 30)
                name = config.get('name', f"Tab-{i+1}")
                
                thread = threading.Thread(
                    target=self.reload_with_selenium,
                    args=(url, interval, name)
                )
                thread.daemon = True
                thread.start()
                threads.append(thread)
                
                time.sleep(3)  # Delay antar tab
            
            try:
                for thread in threads:
                    thread.join()
            except KeyboardInterrupt:
                self.log_activity("Monitoring dihentikan oleh user")
                self.stop_monitoring()
                
        elif mode == "dashboard":
            dashboard_file = self.create_monitoring_html(urls_config)
            file_url = f'file:///{dashboard_file.replace(os.sep, "/")}'
            
            self.log_activity(f"Membuka dashboard: {dashboard_file}")
            webbrowser.open_new_tab(file_url)
            
            self.log_activity("Dashboard telah dibuka di browser")
            self.log_activity("Tekan Ctrl+C untuk keluar")
            
            try:
                while self.running:
                    time.sleep(1)
            except KeyboardInterrupt:
                self.log_activity("Dashboard monitoring dihentikan")
        else:
            self.log_activity("Mode tidak didukung atau Selenium tidak tersedia")
    
    def stop_monitoring(self):
        """Hentikan semua monitoring"""
        self.running = False
        self.log_activity("Menghentikan monitoring...")
        
        for driver in self.drivers[:]:
            try:
                driver.quit()
            except:
                pass
        
        self.drivers.clear()
        self.log_activity("Monitoring dihentikan")

def main():
    # Load konfigurasi URL dari file terpisah
    try:
        from urls_config import urls_config, preset_urls
        print(f"✅ Loaded {len(urls_config)} URLs dari urls_config.py")
    except ImportError:
        # Fallback ke konfigurasi default jika file tidak ada
        urls_config = [
            {
                'name': 'PA Amuntai - Artikel Utama',
                'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=article&id=16301:pa-amuntai-hadiri-monev-triwulan-iii-proyeksi-triwulan-iv-pa-se-kalimantan-selatan-tahun-2025&catid=115&Itemid=539',
                'interval': 30
            }
        ]
        preset_urls = []
        print("⚠️ File urls_config.py tidak ditemukan, menggunakan konfigurasi default")
    
    reloader = AdvancedBrowserReloader()
    
    print("=== ADVANCED BROWSER AUTO RELOAD ===")
    print("Pilih mode monitoring:")
    print("1. Selenium Mode (Multiple Chrome Windows)")
    if SELENIUM_AVAILABLE:
        print("   ✅ Selenium tersedia - Full control")
    else:
        print("   ❌ Selenium tidak tersedia")
    print("2. Dashboard Mode (Single Page Dashboard)")
    print("   ✅ Always available - HTML Dashboard")
    print("3. Simple Mode (Multiple Tabs)")
    print("   ✅ Basic browser tabs")
    
    try:
        choice = input("\nPilih mode (1/2/3): ").strip()
        
        if choice == "1":
            if SELENIUM_AVAILABLE:
                reloader.start_monitoring(urls_config, "selenium")
            else:
                print("Selenium tidak tersedia. Install dengan: pip install selenium webdriver-manager")
                
        elif choice == "2":
            reloader.start_monitoring(urls_config, "dashboard")
            
        elif choice == "3":
            print("Membuka tabs di browser...")
            for config in urls_config:
                print(f"Membuka: {config['name']}")
                webbrowser.open_new_tab(config['url'])
                time.sleep(1)
            print("Semua tabs telah dibuka!")
            
        else:
            print("Pilihan tidak valid!")
            
    except KeyboardInterrupt:
        print("\nProgram dibatalkan oleh user")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        reloader.stop_monitoring()

if __name__ == "__main__":
    main()