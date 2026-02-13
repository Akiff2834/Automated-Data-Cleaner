import sys
sys.stdout.reconfigure(encoding='utf-8')

import pandas as pd

def clean_drug_data(input_file, output_file):
    print(f"⏳ Loading data from {input_file}...")
    
    # 1. Excel dosyasını oku
    try:
        df = pd.read_excel(input_file)
    except FileNotFoundError:
        print("❌ Error: File not found!")
        return

    # Orijinal satır sayısını kaydet
    original_rows = len(df)

    # 2. TEMİZLİK İŞLEMLERİ (Automation Part)
    
    # Adım A: Boş (NaN) olan satırları temizle (Özellikle ID'si olmayanları)
    df.dropna(subset=['Drug_ID', 'Drug_Name'], inplace=True)

    # Adım B: Tekrar eden kayıtları (Duplicate) sil
    df.drop_duplicates(inplace=True)

    # Adım C: Eksik Stok sayılarını '0' ile doldur
    df['Stock_Quantity'] = df['Stock_Quantity'].fillna(0)

    # Adım D: Hatalı Fiyatları Temizle (Sadece sayı olanları al)
    df['Price'] = pd.to_numeric(df['Price'], errors='coerce') # Sayı olmayanı NaN yapar
    df.dropna(subset=['Price'], inplace=True) # NaN olan fiyatı siler

    # 3. Temiz dosyayı kaydet
    df.to_excel(output_file, index=False)
    
    # Rapor ver
    removed_rows = original_rows - len(df)
    print(f"✅ Success! Cleaned data saved to {output_file}")
    print(f"📊 Removed {removed_rows} bad rows. Automation complete.")

# Kodu Çalıştır
if __name__ == "__main__":
    clean_drug_data("raw_drug_data.xlsx", "clean_bayer_report.xlsx")
