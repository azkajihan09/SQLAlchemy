# 🔄 Auto Reload Browser Chrome - Dokumentasi Lengkap

## 📝 Deskripsi
Script Python untuk melakukan auto reload otomatis pada banyak tab browser Chrome secara bersamaan. Cocok untuk monitoring website, testing, atau surveillance halaman web.

## 🚀 Fitur Utama

### 1. **Multi-Mode Operation**
- **Selenium Mode**: Full control dengan Chrome automation
- **Dashboard Mode**: HTML dashboard interaktif dengan iframe
- **Simple Mode**: Buka multiple tabs browser biasa

### 2. **Fitur Lanjutan**
- ✅ Auto reload dengan interval yang bisa diatur
- ✅ Logging aktivitas dengan timestamp
- ✅ Error handling dan retry mechanism
- ✅ Multiple URL monitoring bersamaan
- ✅ Dashboard monitoring real-time
- ✅ Manual refresh controls
- ✅ Statistics dan counters

## 📦 Instalasi

### Dependencies Utama
```bash
pip install selenium webdriver-manager
```

### Dependencies Opsional (untuk mode sederhana)
Tidak perlu instalasi tambahan, cukup Python standard library.

## 🎯 Target URL
Script ini dibuat khusus untuk monitoring:
```
https://pa-amuntai.go.id/index.php?option=com_content&view=article&id=16301:pa-amuntai-hadiri-monev-triwulan-iii-proyeksi-triwulan-iv-pa-se-kalimantan-selatan-tahun-2025&catid=115&Itemid=539
```

## 💻 Cara Penggunaan

### Method 1: Script Sederhana (`reload_simple.py`)
```bash
python reload_simple.py
```

**Pilihan Mode:**
1. **Buka multiple tabs biasa** - Membuka URL di tab browser berbeda
2. **Auto refresh dengan HTML wrapper** - ⭐ **RECOMMENDED** - Buat wrapper HTML dengan auto-refresh
3. **Manual** - Hanya tampilkan URL untuk copy-paste

### Method 2: Script Advanced (`reload_advanced.py`)
```bash
python reload_advanced.py
```

**Pilihan Mode:**
1. **Selenium Mode** - Chrome automation penuh dengan logging
2. **Dashboard Mode** - ⭐ **RECOMMENDED** - Dashboard interaktif
3. **Simple Mode** - Multiple tabs biasa

### Method 3: Script Selenium Penuh (`reload.py`)
```bash
python reload.py
```
- Full Selenium automation
- Multiple Chrome windows
- Advanced error handling

## ⚙️ Konfigurasi

### Menambah URL Baru
Edit bagian `urls_config` dalam script:

```python
urls_config = [
    {
        'name': 'PA Amuntai - Artikel Utama',
        'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=article&id=16301...',
        'interval': 30  # detik
    },
    {
        'name': 'Website Lain',
        'url': 'https://example.com',
        'interval': 60  # detik
    }
]
```

### Parameter yang Bisa Diatur:
- **name**: Nama identifikasi untuk URL
- **url**: URL lengkap website
- **interval**: Waktu delay reload dalam detik

## 🔧 Troubleshooting

### Error: "ChromeDriver tidak ditemukan"
```bash
# Install webdriver-manager
pip install webdriver-manager

# Atau download manual ChromeDriver dan taruh di PATH
```

### Error: "Selenium tidak terinstall"
```bash
pip install selenium webdriver-manager
```

### Browser tidak membuka
1. Pastikan Chrome browser terinstall
2. Cek koneksi internet
3. Coba mode "Dashboard" sebagai alternatif

## 📊 File Output

### 1. Log File (`reload_log.txt`)
Berisi record semua aktivitas:
```
[2025-10-08 08:52:24] === MEMULAI AUTO RELOAD BROWSER ===
[2025-10-08 08:52:24] Mode: dashboard
[2025-10-08 08:52:24] Monitoring 1 URL
[2025-10-08 08:52:25] Dashboard telah dibuka di browser
```

### 2. HTML Dashboard (`monitoring_dashboard.html`)
Dashboard interaktif dengan fitur:
- Real-time iframe reload
- Manual refresh buttons
- Statistics counter
- Auto/manual toggle

### 3. HTML Auto-Refresh (`auto_refresh_pa_amuntai.html`)
Wrapper HTML dengan meta refresh otomatis.

## 🎯 Use Cases

### 1. **Website Monitoring**
```bash
python reload_advanced.py
# Pilih: 2 (Dashboard Mode)
```
- Monitor perubahan konten website
- Tracking update artikel/berita
- Surveillance halaman penting

### 2. **Development Testing**
```bash
python reload_simple.py
# Pilih: 2 (HTML Wrapper)
```
- Test responsive design
- Monitor perubahan development
- Auto refresh saat coding

### 3. **Multiple Site Surveillance**
```bash
python reload.py
```
- Monitor banyak website bersamaan
- Full logging dan statistics
- Professional monitoring setup

## ⚡ Performance Tips

1. **Interval Optimal**: 30-60 detik untuk menghindari beban server
2. **Maximum URLs**: Maksimal 5-10 URL bersamaan
3. **Resource Usage**: Dashboard mode lebih ringan daripada Selenium
4. **Browser Memory**: Tutup tab yang tidak diperlukan

## 🔐 Security Notes

1. Script menggunakan User-Agent normal browser
2. Tidak melakukan scraping atau download konten
3. Hanya melakukan refresh halaman seperti user biasa
4. Menghormati robots.txt dan rate limiting

## 📝 Contoh Penggunaan Praktis

### Monitoring Artikel PA Amuntai:
```bash
# Quick start - Dashboard mode
python reload_advanced.py
# Input: 2

# Hasilnya: Browser terbuka dengan dashboard yang auto-refresh
# setiap 30 detik untuk monitoring artikel PA Amuntai
```

### Multiple Website Monitoring:
```python
# Edit reload_advanced.py, tambah di urls_config:
{
    'name': 'PA Amuntai - Beranda',
    'url': 'https://pa-amuntai.go.id/',
    'interval': 60
},
{
    'name': 'PA Amuntai - Berita',
    'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=category&layout=blog&id=115&Itemid=539',
    'interval': 45
}
```

## 🆘 Support

Jika mengalami masalah:

1. **Check log file** `reload_log.txt` untuk error details
2. **Coba mode sederhana** jika Selenium bermasalah
3. **Update Chrome browser** ke versi terbaru
4. **Restart script** jika hang atau freeze

## 📋 Checklist Installation

- [ ] Python 3.7+ terinstall
- [ ] Chrome browser terinstall
- [ ] pip install selenium webdriver-manager
- [ ] Test dengan: `python reload_simple.py`
- [ ] Jika OK, lanjut ke: `python reload_advanced.py`

## 🎉 Ready to Use!

Script siap digunakan untuk monitoring otomatis website PA Amuntai dan website lainnya!

**Recommended**: Gunakan `python reload_advanced.py` → pilih mode 2 (Dashboard) untuk pengalaman terbaik.