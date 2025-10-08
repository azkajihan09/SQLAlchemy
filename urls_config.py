# urls_config.py
# File konfigurasi URL untuk Auto Reload Browser

# Daftar URL yang akan di-monitor
# Format: {'name': 'Nama Display', 'url': 'URL Lengkap', 'interval': waktu_dalam_detik}

urls_config = [
    {
        'name': 'PA Amuntai - Artikel Monitoring',
        'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=article&id=16301:pa-amuntai-hadiri-monev-triwulan-iii-proyeksi-triwulan-iv-pa-se-kalimantan-selatan-tahun-2025&catid=115&Itemid=539',
        'interval': 30  # Refresh setiap 30 detik
    },
    {
        'name': 'PA Amuntai - Beranda',
        'url': 'https://pa-amuntai.go.id/',
        'interval': 60  # Refresh setiap 60 detik
    },
    {
        'name': 'PA Amuntai - Berita Terbaru',
        'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=category&layout=blog&id=115&Itemid=539',
        'interval': 45  # Refresh setiap 45 detik
    },
    # Tambahkan URL lain di sini...
    # {
    #     'name': 'Website Lain',
    #     'url': 'https://example.com',
    #     'interval': 30
    # }
]

# URL Preset yang sering digunakan (untuk quick add)
preset_urls = [
    {
        'name': 'PA Amuntai - Agenda',
        'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=category&layout=blog&id=116&Itemid=540',
        'interval': 60
    },
    {
        'name': 'PA Amuntai - Pengumuman',
        'url': 'https://pa-amuntai.go.id/index.php?option=com_content&view=category&layout=blog&id=117&Itemid=541',
        'interval': 45
    },
    {
        'name': 'Google News - PA Amuntai',
        'url': 'https://news.google.com/search?q=PA%20Amuntai&hl=id&gl=ID&ceid=ID%3Aid',
        'interval': 120
    }
]