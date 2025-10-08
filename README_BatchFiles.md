# 📁 Batch Files - Auto Reload Browser

## 🚀 File Batch (.bat) untuk Command Prompt (CMD)

File batch ini dibuat untuk memudahkan penggunaan Auto Reload Browser melalui Command Prompt Windows tanpa perlu mengetik command Python yang panjang.

## 📋 Daftar File Batch

### 1. **`quick_start.bat`** ⭐ **MAIN MENU**
**Menu utama dengan semua pilihan**
```cmd
quick_start.bat
```
**Fitur:**
- Menu interaktif lengkap
- Akses ke semua mode (Dashboard, Selenium, URL Manager)
- Install dependencies otomatis
- Tampilan konfigurasi URL

---

### 2. **`start_dashboard.bat`** 🎯 **RECOMMENDED**
**Langsung mulai Dashboard Mode (paling mudah)**
```cmd
start_dashboard.bat
```
**Fitur:**
- Otomatis buka dashboard di browser
- Auto-refresh monitoring real-time
- Interface paling user-friendly
- Tidak perlu setup Selenium

---

### 3. **`start_selenium.bat`** 💻 **ADVANCED**
**Mulai Selenium Mode (multiple Chrome windows)**
```cmd
start_selenium.bat
```
**Fitur:**
- Multiple Chrome windows automation
- Full browser control
- Advanced logging
- Perlu Selenium terinstall

---

### 4. **`url_manager.bat`** 🔧 **MANAGE URLs**
**Tool untuk mengelola URL monitoring**
```cmd
url_manager.bat
```
**Fitur:**
- Tambah/edit/hapus URL
- Lihat semua konfigurasi
- Backup otomatis
- Menu interaktif

---

### 5. **`monitor_pa_amuntai.bat`** 🏛️ **PA AMUNTAI PRESET**
**Monitoring khusus PA Amuntai dengan konfigurasi siap pakai**
```cmd
monitor_pa_amuntai.bat
```
**Fitur:**
- Preset URL PA Amuntai
- Konfigurasi optimal
- Auto-setup dan langsung jalan

---

### 6. **`install_dependencies.bat`** 📦 **SETUP**
**Install semua dependencies otomatis**
```cmd
install_dependencies.bat
```
**Fitur:**
- Auto-install Selenium dan webdriver-manager
- Check Python installation
- Verifikasi dependencies

---

### 7. **`add_url_quick.bat`** ➕ **QUICK ADD**
**Tambah URL baru dengan cepat**
```cmd
add_url_quick.bat "Nama Website" "https://example.com" 30
```
**Fitur:**
- Command line interface
- Interactive mode jika tanpa parameter
- Auto-update konfigurasi

---

## 🎯 Quick Start Guide

### **Pertama Kali Setup:**
```cmd
1. install_dependencies.bat     # Install semua yang diperlukan
2. quick_start.bat             # Buka menu utama
```

### **Penggunaan Sehari-hari:**
```cmd
start_dashboard.bat            # Langsung monitoring (RECOMMENDED)
```

### **Monitoring PA Amuntai:**
```cmd
monitor_pa_amuntai.bat         # Preset khusus PA Amuntai
```

### **Kelola URL:**
```cmd
url_manager.bat                # Tambah/edit URL
```

---

## 🛠️ Customization

### **Mengedit File Batch:**
Anda bisa edit file `.bat` dengan text editor untuk:
- Mengubah warna console (`color` command)
- Menambah URL preset
- Mengubah interval default
- Menambah fitur custom

### **Parameter Command Line:**
```cmd
# Contoh penggunaan dengan parameter
add_url_quick.bat "Website Baru" "https://example.com" 45
```

---

## 🎨 Tampilan Console

Setiap batch file menggunakan warna console berbeda:
- **Dashboard**: Hijau (`0A`)
- **Selenium**: Biru (`0B`) 
- **URL Manager**: Kuning (`0E`)
- **Quick Start**: Merah (`0C`)
- **Install**: Ungu (`0D`)

---

## 🔧 Troubleshooting

### **Error: Python tidak ditemukan**
```cmd
# Solusi: Install Python atau tambahkan ke PATH
install_dependencies.bat       # Script akan memberitahu jika Python missing
```

### **Error: File tidak ditemukan**
```cmd
# Pastikan semua file .bat ada di folder yang sama dengan script Python
dir *.bat                     # Check file batch yang tersedia
```

### **Error: URLs tidak load**
```cmd
# Jalankan URL Manager untuk setup konfigurasi
url_manager.bat
```

---

## 📊 File yang Dibuat

Setelah menjalankan batch files, akan terbuat file-file:
- `urls_config.py` - Konfigurasi URL
- `monitoring_dashboard.html` - Dashboard HTML
- `reload_log.txt` - Log aktivitas
- `url_backups/` - Folder backup konfigurasi

---

## 🚀 Pro Tips

### **1. Shortcut Desktop:**
Buat shortcut ke `quick_start.bat` di desktop untuk akses cepat

### **2. Task Scheduler:**
Gunakan Windows Task Scheduler untuk auto-start monitoring

### **3. Multiple Configs:**
Copy dan rename file batch untuk konfigurasi berbeda

### **4. Batch Chaining:**
Kombinasikan beberapa batch file dalam satu script

---

## 📝 Contoh Penggunaan Praktis

### **Scenario 1: First Time User**
```cmd
1. install_dependencies.bat    # Setup awal
2. monitor_pa_amuntai.bat     # Langsung monitoring PA Amuntai
```

### **Scenario 2: Daily Monitoring**
```cmd
start_dashboard.bat           # Buka dashboard, siap monitoring
```

### **Scenario 3: Add New Website**
```cmd
add_url_quick.bat "Website Baru" "https://newsite.com" 60
start_dashboard.bat           # Monitoring dengan URL baru
```

### **Scenario 4: Advanced User**
```cmd
url_manager.bat               # Setup multiple URLs
start_selenium.bat            # Full automation mode
```

---

## ✅ Keunggulan Batch Files

1. **👆 One-Click**: Tidak perlu ketik command panjang
2. **🎯 Focused**: Setiap file punya fungsi spesifik
3. **🔄 Reusable**: Bisa dijalankan berulang kali
4. **📋 Menu-Driven**: Interface yang user-friendly
5. **⚡ Fast**: Langsung eksekusi tanpa setup
6. **🛡️ Safe**: Built-in error handling dan validasi

---

**🎉 Sekarang monitoring website jadi semudah double-click file .bat!**
