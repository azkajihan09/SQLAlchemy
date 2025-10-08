# reload.py
import time
import webbrowser
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import threading
import os

class AutoReloader:
    def __init__(self):
        self.drivers = []
        self.running = False
        
    def setup_chrome_driver(self):
        """Setup Chrome driver dengan opsi yang diperlukan"""
        chrome_options = Options()
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--allow-running-insecure-content")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        # Hapus headless jika ingin melihat browser
        # chrome_options.add_argument("--headless")
        
        try:
            # Menggunakan webdriver-manager untuk otomatis download ChromeDriver
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
            return driver
        except Exception as e:
            print(f"Error setting up Chrome driver: {e}")
            print("Mencoba menggunakan ChromeDriver dari PATH...")
            try:
                driver = webdriver.Chrome(options=chrome_options)
                return driver
            except Exception as e2:
                print(f"Error kedua: {e2}")
                print("Pastikan Chrome browser sudah terinstall")
                return None
    
    def reload_single_tab(self, url, interval=30, tab_name=""):
        """Reload satu tab dengan interval tertentu"""
        driver = self.setup_chrome_driver()
        if not driver:
            return
            
        self.drivers.append(driver)
        
        try:
            print(f"Membuka {tab_name}: {url}")
            driver.get(url)
            driver.maximize_window()
            
            while self.running:
                time.sleep(interval)
                if self.running:
                    print(f"Reloading {tab_name} - {time.strftime('%H:%M:%S')}")
                    driver.refresh()
                    
        except Exception as e:
            print(f"Error pada {tab_name}: {e}")
        finally:
            if driver in self.drivers:
                self.drivers.remove(driver)
            driver.quit()
    
    def start_monitoring(self, urls_config):
        """Mulai monitoring multiple URLs"""
        self.running = True
        threads = []
        
        print("=== AUTO RELOAD BROWSER CHROME ===")
        print(f"Monitoring {len(urls_config)} halaman web...")
        print("Tekan Ctrl+C untuk berhenti\n")
        
        for i, config in enumerate(urls_config):
            url = config.get('url')
            interval = config.get('interval', 30)
            name = config.get('name', f"Tab-{i+1}")
            
            # Buat thread untuk setiap URL
            thread = threading.Thread(
                target=self.reload_single_tab,
                args=(url, interval, name)
            )
            thread.daemon = True
            thread.start()
            threads.append(thread)
            
            # Delay antar pembukaan tab
            time.sleep(2)
        
        try:
            # Tunggu semua thread
            for thread in threads:
                thread.join()
        except KeyboardInterrupt:
            print("\n\nMenghentikan auto reload...")
            self.stop_monitoring()
    
    def stop_monitoring(self):
        """Hentikan monitoring dan tutup semua browser"""
        self.running = False
        print("Menutup semua browser...")
        
        for driver in self.drivers[:]:  # Copy list to avoid modification during iteration
            try:
                driver.quit()
            except:
                pass
        
        self.drivers.clear()
        print("Selesai!")

def main():
    # Konfigurasi URL yang akan di-monitor
    urls_to_monitor = [
        {
            'name': 'PA Amuntai - Artikel',
            'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=article&id=16301:pa-amuntai-hadiri-monev-triwulan-iii-proyeksi-triwulan-iv-pa-se-kalimantan-selatan-tahun-2025&catid=115&Itemid=539',
            'interval': 30  # reload setiap 30 detik
        },
        # Tambahkan URL lain jika diperlukan
        # {
        #     'name': 'Website Lain',
        #     'url': 'https://example.com',
        #     'interval': 60
        # }
    ]
    
    reloader = AutoReloader()
    
    try:
        reloader.start_monitoring(urls_to_monitor)
    except KeyboardInterrupt:
        print("\nProgram dihentikan oleh user")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        reloader.stop_monitoring()

def simple_reload_multiple_windows():
    """Alternatif sederhana: buka multiple windows dan reload manual"""
    urls = [
        'https://pa-amuntai.go.id/index.php?option=com_content&view=article&id=16301:pa-amuntai-hadiri-monev-triwulan-iii-proyeksi-triwulan-iv-pa-se-kalimantan-selatan-tahun-2025&catid=115&Itemid=539',
        # Tambahkan URL lain di sini
    ]
    
    print("Membuka multiple tabs di browser default...")
    for i, url in enumerate(urls):
        print(f"Membuka tab {i+1}: {url}")
        webbrowser.open_new_tab(url)
        time.sleep(2)  # Delay antar tab
    
    print("Semua tab telah dibuka!")
    print("Untuk auto-reload otomatis, jalankan fungsi main()")

if __name__ == "__main__":
    print("=== AUTO RELOAD BROWSER CHROME ===")
    print("Pilih mode:")
    print("1. Auto reload dengan Selenium (Otomatis)")
    print("2. Buka multiple tabs (Manual)")
    
    try:
        choice = input("\nPilih (1/2): ").strip()
        
        if choice == "1":
            main()
        elif choice == "2":
            simple_reload_multiple_windows()
        else:
            print("Pilihan tidak valid!")
            
    except KeyboardInterrupt:
        print("\nProgram dibatalkan")
    except Exception as e:
        print(f"Error: {e}")
