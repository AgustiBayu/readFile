from src.extract import extract_data
from src.transform import transform_data
from src.load import load_to_postgres

def main():
    df = extract_data()
    if df is not None:
        df_dim_tutor, df_dim_kelas, df_dim_materi, df_fact_final = transform_data(df)
        print("Pipeline ETL lokal selesai! Cek folder staging dan final.")
    
    load_to_postgres(df_dim_tutor, df_dim_kelas, df_dim_materi, df_fact_final)

if __name__ == "__main__":
    main()  