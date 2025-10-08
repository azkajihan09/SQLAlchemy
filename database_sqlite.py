# database_sqlite.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# URL untuk koneksi ke database SQLite (file lokal)
DATABASE_URL = "sqlite:///./test.db"

# 'Engine' adalah titik masuk utama SQLAlchemy ke database
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}  # Hanya untuk SQLite
)

# 'Session' adalah 'handle' untuk semua percakapan kita dengan database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 'Base' adalah kelas dasar yang akan diwarisi oleh semua model ORM kita
Base = declarative_base()