import pymysql
try:
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='db_akademik'
    )
    print('✅ Koneksi MySQL berhasil!')
    connection.close()
except Exception as e:
    print(f'❌ Error koneksi MySQL: {e}')
    print('💡 Saran: Gunakan SQLite untuk testing')