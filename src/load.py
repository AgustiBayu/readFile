from sqlalchemy import create_engine
from src.utils import get_db_config

def load_to_postgres(df_dim_tutor, df_dim_kelas, df_dim_materi, df_fact_final):
    print("--- Load: Memasukkan Data ke PostgreSQL ---")

    db = get_db_config()
    engine = create_engine(f"postgresql://{db['user']}:{db['pass']}@{db['host']}:{db['port']}/{db['name']}")

    try:
        df_dim_tutor.to_sql('dim_tutor', engine, if_exists='replace', index=False)
        df_dim_kelas.to_sql('dim_kelas', engine, if_exists='replace', index=False)
        df_dim_materi.to_sql('dim_materi', engine, if_exists='replace', index=False)
        df_fact_final.to_sql('fact_pembelajaran', engine, if_exists='replace', index=False)
        
        print("Semua data berhasil di-load ke PostgreSQL!")
    except Exception as e:
        print(f"Terjadi kesalahan saat load: {e}")