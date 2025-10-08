# main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import crud, models, schemas
from database import SessionLocal, engine

# Membuat tabel di database (jika belum ada)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API dengan SQLAlchemy ORM")

# Dependency untuk mendapatkan sesi database
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/mahasiswa/", response_model=schemas.Mahasiswa, tags=["Mahasiswa"])
def create_mahasiswa_endpoint(mahasiswa: schemas.MahasiswaCreate, db: Session = Depends(get_db)):
    # Cek apakah NIM sudah ada
    db_mahasiswa = crud.get_mahasiswa_by_nim(db, nim=mahasiswa.nim)
    if db_mahasiswa:
        raise HTTPException(status_code=409, detail="NIM sudah terdaftar")
    
    # Cek apakah jurusan_id valid
    db_jurusan = crud.get_jurusan_by_id(db, jurusan_id=mahasiswa.jurusan_id)
    if not db_jurusan:
        raise HTTPException(status_code=404, detail="Jurusan tidak ditemukan")
    
    # Panggil fungsi CRUD untuk membuat data
    return crud.create_mahasiswa(db=db, mahasiswa=mahasiswa)

@app.get("/mahasiswa/", response_model=list[schemas.Mahasiswa], tags=["Mahasiswa"])
def read_all_mahasiswa_endpoint(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    mahasiswa_list = crud.get_all_mahasiswa(db, skip=skip, limit=limit)
    return mahasiswa_list

@app.get("/mahasiswa/{nim}", response_model=schemas.Mahasiswa, tags=["Mahasiswa"])
def read_mahasiswa_by_nim_endpoint(nim: str, db: Session = Depends(get_db)):
    db_mahasiswa = crud.get_mahasiswa_by_nim(db, nim=nim)
    if db_mahasiswa is None:
        raise HTTPException(status_code=404, detail="Mahasiswa tidak ditemukan")
    return db_mahasiswa

# Endpoints for Jurusan (NEW)
@app.post("/jurusan/", response_model=schemas.Jurusan, tags=["Jurusan"])
def create_jurusan_endpoint(jurusan: schemas.JurusanCreate, db: Session = Depends(get_db)):
    return crud.create_jurusan(db=db, jurusan=jurusan)

@app.get("/jurusan/", response_model=list[schemas.Jurusan], tags=["Jurusan"])
def read_all_jurusan_endpoint(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    jurusan_list = crud.get_all_jurusan(db, skip=skip, limit=limit)
    return jurusan_list

@app.get("/jurusan/{jurusan_id}", response_model=schemas.Jurusan, tags=["Jurusan"])
def read_jurusan_by_id_endpoint(jurusan_id: int, db: Session = Depends(get_db)):
    db_jurusan = crud.get_jurusan_by_id(db, jurusan_id=jurusan_id)
    if db_jurusan is None:
        raise HTTPException(status_code=404, detail="Jurusan tidak ditemukan")
    return db_jurusan