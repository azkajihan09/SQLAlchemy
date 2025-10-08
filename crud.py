# crud.py
from sqlalchemy.orm import Session
import models, schemas

def get_mahasiswa_by_nim(db: Session, nim: str):
    # Query menggunakan objek, bukan SQL!
    return db.query(models.Mahasiswa).filter(models.Mahasiswa.nim == nim).first()

def get_all_mahasiswa(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Mahasiswa).offset(skip).limit(limit).all()

def create_mahasiswa(db: Session, mahasiswa: schemas.MahasiswaCreate):
    # Buat objek model ORM dari data Pydantic
    db_mahasiswa = models.Mahasiswa(**mahasiswa.model_dump())
    db.add(db_mahasiswa) # Tambahkan ke sesi
    db.commit()         # Simpan ke database
    db.refresh(db_mahasiswa) # Refresh objek untuk mendapatkan ID dari database
    return db_mahasiswa

# CRUD functions for Jurusan (NEW)
def get_jurusan_by_id(db: Session, jurusan_id: int):
    return db.query(models.Jurusan).filter(models.Jurusan.id == jurusan_id).first()

def get_all_jurusan(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Jurusan).offset(skip).limit(limit).all()

def create_jurusan(db: Session, jurusan: schemas.JurusanCreate):
    db_jurusan = models.Jurusan(**jurusan.model_dump())
    db.add(db_jurusan)
    db.commit()
    db.refresh(db_jurusan)
    return db_jurusan