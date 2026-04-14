import pandas as pd
import os
from src.utils import load_config

def transform_data(df) :

    config = load_config()
    staging_path = config['etl_settings']['path']['staging']
    final_path = config['etl_settings']['path']['final']

    print("--- Transformasi: Membersihkan Data ---")

    df.columns = df.columns.str.strip().str.lower()
    print(f"Kolom yang terdeteksi: {df.columns.tolist()}")

    kelas_unique = df['kelas'].unique()
    df_dim_kelas = pd.DataFrame({
        'kelas_id': range(1, len(kelas_unique) + 1),
        'nama_kelas': kelas_unique
    })
    
    tutor_jam_unique = df[['tutor', 'jam']].drop_duplicates().reset_index(drop=True)
    df_dim_tutor = pd.DataFrame({
        'tutor_id': range(1, len(tutor_jam_unique) + 1),
        'nama_tutor': tutor_jam_unique['tutor'],
        'jam': tutor_jam_unique['jam']
    })

    materi_unique = df['materi'].unique()
    df_dim_materi = pd.DataFrame({
        'materi_id': range(1, len(materi_unique) + 1),
        'nama_materi': materi_unique
    })

    df_fact = df.merge(df_dim_kelas, left_on='kelas', right_on='nama_kelas') \
                .merge(df_dim_tutor, left_on='tutor', right_on='nama_tutor') \
                .merge(df_dim_materi, left_on='materi', right_on='nama_materi')
    
    df_fact_final = df_fact[['tutor_id', 'kelas_id', 'materi_id', 'pertemuan', 'status']]
    df_fact_final.insert(0, 'fact_id', range(1, len(df_fact_final) + 1))

    df_dim_tutor.to_csv(os.path.join(staging_path, "dim_tutor.csv"), index=False)
    df_dim_kelas.to_csv(os.path.join(staging_path, "dim_kelas.csv"), index=False)
    df_dim_materi.to_csv(os.path.join(staging_path, "dim_materi.csv"), index=False)    
    df_fact_final.to_csv(os.path.join(final_path, "fact_pembelajaran.csv"), index=False)

    print('Berhasil memisahkan 3 Tabel Dimensi (Staging) dan 1 Tabel Fakta (Final).')
    return df_dim_tutor, df_dim_kelas, df_dim_materi, df_fact_final