import pandas as pd
import os
from sklearn.preprocessing import LabelEncoder

def preprocess_data(input_path, output_path):
    print("Memulai proses otomatisasi preprocessing...")
    
    # 1. Memuat dataset mentah
    df = pd.read_csv(input_path)
    
    # 2. Menangani Missing Values
    df['pendapatan_ortu'] = df['pendapatan_ortu'].fillna(df['pendapatan_ortu'].median())
    
    modus_jalur = df['jalur_masuk'].mode()[0]
    df['jalur_masuk'] = df['jalur_masuk'].fillna(modus_jalur)
    
    # 3. Encoding Data Kategorikal
    kolom_kategori = ['tingkat_kelas', 'jalur_masuk', 'status_pembayaran']
    for col in kolom_kategori:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        
    # 4. Menyimpan hasil preprocessing
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Preprocessing selesai! Data bersih disimpan di: {output_path}")

if __name__ == "__main__":
    input_file = '../dataset_epesantren_raw/data_tagihan_mentah.csv'
    output_file = './dataset_epesantren_preprocessing/data_tagihan_bersih.csv'
    preprocess_data(input_file, output_file)