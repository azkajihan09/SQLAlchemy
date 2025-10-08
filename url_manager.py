# url_manager.py
# Tool untuk mengelola URL monitoring dengan mudah

import json
import os
from datetime import datetime

class URLManager:
    def __init__(self):
        self.config_file = "urls_config.py"
        self.backup_dir = "url_backups"
        
    def load_config(self):
        """Load konfigurasi URL dari file"""
        try:
            from urls_config import urls_config, preset_urls
            return urls_config, preset_urls
        except ImportError:
            print("❌ File urls_config.py tidak ditemukan!")
            return [], []
    
    def save_config(self, urls_config, preset_urls):
        """Simpan konfigurasi URL ke file"""
        # Backup file lama
        self.backup_config()
        
        config_content = f'''# urls_config.py
# File konfigurasi URL untuk Auto Reload Browser

# Daftar URL yang akan di-monitor
# Format: {{'name': 'Nama Display', 'url': 'URL Lengkap', 'interval': waktu_dalam_detik}}

urls_config = {json.dumps(urls_config, indent=4, ensure_ascii=False)}

# URL Preset yang sering digunakan (untuk quick add)
preset_urls = {json.dumps(preset_urls, indent=4, ensure_ascii=False)}'''
        
        with open(self.config_file, 'w', encoding='utf-8') as f:
            f.write(config_content)
        
        print(f"✅ Konfigurasi berhasil disimpan ke {self.config_file}")
    
    def backup_config(self):
        """Backup file konfigurasi"""
        if not os.path.exists(self.config_file):
            return
            
        if not os.path.exists(self.backup_dir):
            os.makedirs(self.backup_dir)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_file = os.path.join(self.backup_dir, f"urls_config_backup_{timestamp}.py")
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as src:
                with open(backup_file, 'w', encoding='utf-8') as dst:
                    dst.write(src.read())
            print(f"📦 Backup dibuat: {backup_file}")
        except Exception as e:
            print(f"⚠️ Gagal membuat backup: {e}")
    
    def add_url(self, name, url, interval=30):
        """Tambah URL baru"""
        urls_config, preset_urls = self.load_config()
        
        new_url = {
            'name': name,
            'url': url,
            'interval': interval
        }
        
        urls_config.append(new_url)
        self.save_config(urls_config, preset_urls)
        print(f"✅ URL '{name}' berhasil ditambahkan!")
    
    def remove_url(self, name_or_index):
        """Hapus URL berdasarkan nama atau index"""
        urls_config, preset_urls = self.load_config()
        
        if isinstance(name_or_index, int):
            # Hapus berdasarkan index
            if 0 <= name_or_index < len(urls_config):
                removed = urls_config.pop(name_or_index)
                self.save_config(urls_config, preset_urls)
                print(f"✅ URL '{removed['name']}' berhasil dihapus!")
            else:
                print("❌ Index tidak valid!")
        else:
            # Hapus berdasarkan nama
            for i, config in enumerate(urls_config):
                if config['name'].lower() == name_or_index.lower():
                    removed = urls_config.pop(i)
                    self.save_config(urls_config, preset_urls)
                    print(f"✅ URL '{removed['name']}' berhasil dihapus!")
                    return
            print("❌ URL dengan nama tersebut tidak ditemukan!")
    
    def edit_url(self, name_or_index, new_name=None, new_url=None, new_interval=None):
        """Edit URL yang sudah ada"""
        urls_config, preset_urls = self.load_config()
        
        target_index = None
        if isinstance(name_or_index, int):
            if 0 <= name_or_index < len(urls_config):
                target_index = name_or_index
        else:
            for i, config in enumerate(urls_config):
                if config['name'].lower() == name_or_index.lower():
                    target_index = i
                    break
        
        if target_index is not None:
            if new_name:
                urls_config[target_index]['name'] = new_name
            if new_url:
                urls_config[target_index]['url'] = new_url
            if new_interval:
                urls_config[target_index]['interval'] = new_interval
            
            self.save_config(urls_config, preset_urls)
            print(f"✅ URL berhasil diupdate!")
        else:
            print("❌ URL tidak ditemukan!")
    
    def list_urls(self):
        """Tampilkan semua URL"""
        urls_config, preset_urls = self.load_config()
        
        if not urls_config:
            print("📋 Tidak ada URL yang dikonfigurasi")
            return
            
        print("\n📋 DAFTAR URL MONITORING:")
        print("=" * 80)
        for i, config in enumerate(urls_config):
            print(f"{i+1:2d}. 📱 {config['name']}")
            print(f"    🔗 URL: {config['url']}")
            print(f"    ⏰ Interval: {config['interval']} detik")
            print()
    
    def quick_add_preset(self):
        """Tambah URL dari preset"""
        urls_config, preset_urls = self.load_config()
        
        if not preset_urls:
            print("📋 Tidak ada preset URL tersedia")
            return
            
        print("\n📋 PRESET URL TERSEDIA:")
        for i, preset in enumerate(preset_urls):
            print(f"{i+1}. {preset['name']} - Interval: {preset['interval']}s")
        
        try:
            choice = int(input("\nPilih preset (nomor): ")) - 1
            if 0 <= choice < len(preset_urls):
                preset = preset_urls[choice]
                urls_config.append(preset.copy())
                self.save_config(urls_config, preset_urls)
                print(f"✅ Preset '{preset['name']}' berhasil ditambahkan!")
            else:
                print("❌ Pilihan tidak valid!")
        except ValueError:
            print("❌ Masukkan nomor yang valid!")

def main():
    manager = URLManager()
    
    while True:
        print("\n" + "="*60)
        print("🔧 URL MANAGER - Auto Reload Browser")
        print("="*60)
        print("1. 📋 Lihat semua URL")
        print("2. ➕ Tambah URL baru")
        print("3. ❌ Hapus URL")
        print("4. ✏️  Edit URL")
        print("5. 🚀 Tambah dari Preset")
        print("6. 💾 Backup konfigurasi")
        print("7. 🏃 Jalankan Auto Reload")
        print("0. 🚪 Keluar")
        print("="*60)
        
        try:
            choice = input("Pilih menu (0-7): ").strip()
            
            if choice == "1":
                manager.list_urls()
                
            elif choice == "2":
                print("\n➕ TAMBAH URL BARU")
                name = input("Nama display: ").strip()
                url = input("URL lengkap: ").strip()
                
                if name and url:
                    try:
                        interval = int(input("Interval refresh (detik, default 30): ") or "30")
                        manager.add_url(name, url, interval)
                    except ValueError:
                        manager.add_url(name, url, 30)
                else:
                    print("❌ Nama dan URL harus diisi!")
                    
            elif choice == "3":
                print("\n❌ HAPUS URL")
                manager.list_urls()
                target = input("Masukkan nomor atau nama URL yang akan dihapus: ").strip()
                
                try:
                    target = int(target) - 1  # Convert to 0-based index
                except ValueError:
                    pass  # Use as name
                
                manager.remove_url(target)
                
            elif choice == "4":
                print("\n✏️ EDIT URL")
                manager.list_urls()
                target = input("Masukkan nomor atau nama URL yang akan diedit: ").strip()
                
                try:
                    target = int(target) - 1  # Convert to 0-based index
                except ValueError:
                    pass  # Use as name
                
                print("Kosongkan jika tidak ingin mengubah:")
                new_name = input("Nama baru: ").strip() or None
                new_url = input("URL baru: ").strip() or None
                
                try:
                    new_interval = input("Interval baru (detik): ").strip()
                    new_interval = int(new_interval) if new_interval else None
                except ValueError:
                    new_interval = None
                
                manager.edit_url(target, new_name, new_url, new_interval)
                
            elif choice == "5":
                manager.quick_add_preset()
                
            elif choice == "6":
                manager.backup_config()
                print("✅ Backup konfigurasi selesai!")
                
            elif choice == "7":
                print("\n🚀 Menjalankan Auto Reload Browser...")
                os.system("python reload_advanced.py")
                
            elif choice == "0":
                print("👋 Terima kasih!")
                break
                
            else:
                print("❌ Pilihan tidak valid!")
                
        except KeyboardInterrupt:
            print("\n\n👋 Program dihentikan oleh user")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()