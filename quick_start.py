# quick_start.py
# Script untuk memulai Auto Reload Browser dengan cepat

import os
import sys

def main():
    print("🔄 AUTO RELOAD BROWSER - QUICK START")
    print("="*50)
    print()
    print("Pilih aksi:")
    print("1. 🚀 Jalankan Dashboard (Recommended)")
    print("2. 🔧 Kelola URL (Tambah/Edit/Hapus)")
    print("3. 📋 Lihat URL yang dikonfigurasi")
    print("4. 💻 Mode Advanced (Selenium)")
    print("5. 📖 Buka dokumentasi")
    print("0. 🚪 Keluar")
    print()
    
    try:
        choice = input("Pilih (0-5): ").strip()
        
        if choice == "1":
            print("\n🚀 Memulai Dashboard Mode...")
            os.system("echo 2 | python reload_advanced.py")
            
        elif choice == "2":
            print("\n🔧 Membuka URL Manager...")
            os.system("python url_manager.py")
            
        elif choice == "3":
            print("\n📋 Menampilkan konfigurasi URL...")
            try:
                from urls_config import urls_config
                print(f"\n📊 Total URL dikonfigurasi: {len(urls_config)}")
                print("-" * 60)
                for i, config in enumerate(urls_config, 1):
                    print(f"{i:2d}. {config['name']}")
                    print(f"    🔗 {config['url'][:80]}{'...' if len(config['url']) > 80 else ''}")
                    print(f"    ⏰ {config['interval']} detik")
                    print()
            except ImportError:
                print("❌ File urls_config.py tidak ditemukan!")
                print("   Jalankan URL Manager untuk membuat konfigurasi.")
                
        elif choice == "4":
            print("\n💻 Mode Advanced - Pilih submenu...")
            os.system("python reload_advanced.py")
            
        elif choice == "5":
            readme_file = "README_AutoReload.md"
            if os.path.exists(readme_file):
                print(f"\n📖 Membuka dokumentasi: {readme_file}")
                if sys.platform.startswith('win'):
                    os.system(f"start {readme_file}")
                else:
                    os.system(f"open {readme_file}")
            else:
                print("❌ File dokumentasi tidak ditemukan!")
                
        elif choice == "0":
            print("👋 Sampai jumpa!")
            
        else:
            print("❌ Pilihan tidak valid!")
            
    except KeyboardInterrupt:
        print("\n\n👋 Program dihentikan")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()