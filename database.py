# database.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# URL untuk koneksi ke database MySQL
# Format: "mysql+pymysql://<user>:<password>@<host>/<dbname>"
DATABASE_URL = "mysql+pymysql://root:@localhost/db_akademik"

# 'Engine' adalah titik masuk utama SQLAlchemy ke database
engine = create_engine(DATABASE_URL)

# 'Session' adalah 'handle' untuk semua percakapan kita dengan database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 'Base' adalah kelas dasar yang akan diwarisi oleh semua model ORM kita
Base = declarative_base()