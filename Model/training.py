import pandas as pd
import os
import pickle
from scipy.sparse import csr_matrix
from sklearn.neighbors import NearestNeighbors

# ---------------------------------------------------------
# 1. SETUP PATH YANG BENAR (PENTING!)
# ---------------------------------------------------------
# Lokasi file ini (training.py) ada di dalam folder 'Model'
current_dir = os.path.dirname(os.path.abspath(__file__))

# Kita perlu mundur satu langkah ke folder utama (Project UAS Pangan)
project_root = os.path.dirname(current_dir)

# Baru kita arahkan ke folder 'Data' dan 'Model'
data_dir = os.path.join(project_root, 'Data')
model_dir = current_dir # Karena file ini sudah ada di dalam folder Model

# Cek apakah folder Data benar-benar ditemukan
if not os.path.exists(data_dir):
    print(f"ERROR: Folder Data tidak ditemukan di: {data_dir}")
    print("Pastikan struktur foldermu: Project -> Data -> File CSV")
    exit()

# ---------------------------------------------------------
# 2. LOAD DATASET
# ---------------------------------------------------------
print("Sedang membaca dataset...")
try:
    df_rating = pd.read_csv(os.path.join(data_dir, 'Dataset_Rating_Mgl.csv'))
    df_places = pd.read_csv(os.path.join(data_dir, 'Dataset_tourisMagelang.csv'))
    df_user = pd.read_csv(os.path.join(data_dir, 'Dataset_usermgl.csv'))
    print("Dataset berhasil dimuat!")
except FileNotFoundError as e:
    print(f"ERROR: Salah satu file CSV tidak ketemu! {e}")
    exit()

# ---------------------------------------------------------
# 3. PROSES TRAINING
# ---------------------------------------------------------
print("Membuat Matrix User-Item...")
pivot_table = df_rating.pivot_table(index='User_Id', columns='Place_Id', values='Place_Rating').fillna(0)
pivot_matrix = csr_matrix(pivot_table.values)

print("Melatih Model KNN...")
model_knn = NearestNeighbors(metric='cosine', algorithm='brute')
model_knn.fit(pivot_matrix)

# ---------------------------------------------------------
# 4. SIMPAN MODEL
# ---------------------------------------------------------
data_package = {
    'model': model_knn,
    'pivot_table': pivot_table,
    'df_places': df_places,
    'df_user': df_user
}

model_path = os.path.join(model_dir, 'cf_model.pkl')
with open(model_path, 'wb') as f:
    pickle.dump(data_package, f)

print(f"SUKSES! Model disimpan di: {model_path}")