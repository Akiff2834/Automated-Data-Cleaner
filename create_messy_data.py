import pandas as pd
import numpy as np

# Senaryo: Bayer deposundaki karışık ilaç stok verisi
data = {
    'Drug_ID': ['D001', 'D002', np.nan, 'D004', 'D001', 'D005'],  # D001 tekrar ediyor, biri boş
    'Drug_Name': ['Aspirin', 'Bepanthen', 'Supradyn', 'Rennie', 'Aspirin', None], # Biri boş
    'Stock_Quantity': [100, 50, 200, None, 100, 150],  # Biri boş (None)
    'Price': [10.5, 25.0, 40.0, 15.0, 10.5, 'Error']  # Biri hatalı (String girilmiş)
}

# DataFrame oluştur
df = pd.DataFrame(data)

# Bozuk dosyayı kaydet
df.to_excel("raw_drug_data.xlsx", index=False)

print("[X] Bozuk veri dosyasi (raw_drug_data.xlsx) olusturuldu!")
