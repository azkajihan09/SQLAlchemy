# models.py
# Impor ForeignKey dan relationship
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship 
from database import Base

# Model Jurusan (BARU)
class Jurusan(Base):
    __tablename__ = "jurusan"

    id = Column(Integer, primary_key=True, index=True)
    nama_jurusan = Column(String(100), unique=True, index=True, nullable=False)
    
    # Ini adalah sisi 'one' dari relasi one-to-many
    # 'mahasiswa_list' akan menjadi daftar objek Mahasiswa yang terkait dengan Jurusan ini
    mahasiswa_list = relationship("Mahasiswa", back_populates="jurusan")

# Model Mahasiswa (MODIFIKASI)
class Mahasiswa(Base):
    __tablename__ = "mahasiswa"

    id = Column(Integer, primary_key=True, index=True)
    nim = Column(String(10), unique=True, index=True, nullable=False)
    nama = Column(String(100), nullable=False)
    
    # HAPUS: Kolom jurusan yang lama
    # jurusan = Column(String(50))
    
    # TAMBAH: Foreign Key yang menunjuk ke tabel 'jurusan'
    jurusan_id = Column(Integer, ForeignKey("jurusan.id"))

    # Ini adalah sisi 'many' dari relasi.
    # 'jurusan' akan menjadi atribut yang berisi objek Jurusan yang terkait
    jurusan = relationship("Jurusan", back_populates="mahasiswa_list")