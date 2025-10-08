# schemas.py
from pydantic import BaseModel
from typing import List # Impor List untuk relasi

# Skema untuk Jurusan (BARU)
class JurusanBase(BaseModel):
    nama_jurusan: str

class JurusanCreate(JurusanBase):
    pass

# Skema ini akan digunakan saat menampilkan data Mahasiswa,
# tapi kita butuh skema Mahasiswa dulu agar tidak error.
# Jadi kita definisikan nanti.

# Skema untuk Mahasiswa (MODIFIKASI)
class MahasiswaBase(BaseModel):
    nim: str
    nama: str

class MahasiswaCreate(MahasiswaBase):
    # Sekarang kita menerima ID jurusan, bukan string nama jurusan
    jurusan_id: int

# Skema dasar Mahasiswa (untuk ditampilkan)
class Mahasiswa(MahasiswaBase):
    id: int
    
    # Kita akan menyertakan data jurusan lengkap saat menampilkan mahasiswa
    # Perhatikan: nama 'jurusan' harus sama dengan nama atribut 'relationship' di models.py
    jurusan: JurusanBase 

    class Config:
        from_attributes = True

# Skema Jurusan lengkap (sekarang bisa kita definisikan)
# Ini digunakan untuk menampilkan detail jurusan beserta daftar mahasiswanya
class Jurusan(JurusanBase):
    id: int
    mahasiswa_list: List[Mahasiswa] = [] # Daftar mahasiswa akan kosong by default

    class Config:
        from_attributes = True