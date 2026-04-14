import pandas as pd
import os
from src.utils import load_config

def extract_data() :
    print("--- Transform: Memulai Pemrosesan Data ---")

    config = load_config()
    file_name = config['etl_settings']['input_file']
    raw_path = config['etl_settings']['path']['raw']

    file_path = os.path.join(raw_path, file_name)
    print(f"---Mengambil file dari {file_name} ---")
    if not os.path.exists(file_path) :
        print(f"Error: File {file_name} tidak ditemukan di folder raw!")
        return None
    
    df = pd.read_excel(file_path)
    df = df.dropna(how='all', axis=0).dropna(how='all', axis=1)
    df.columns = df.iloc[0]
    df = df[1:].reset_index(drop=True)
    print(f'Berhasil membaca data. total data {len(df)}')

    return df