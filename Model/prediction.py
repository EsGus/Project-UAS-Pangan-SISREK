import pickle
import os
import numpy as np
import streamlit as st

@st.cache_resource
def load_cf_model():
    """Load model Collaborative Filtering."""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(current_dir, 'cf_model.pkl')
    
    try:
        with open(model_path, 'rb') as f:
            data = pickle.load(f)
        return data
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

def predict_cf_rating(user_id, place_id, data_model):
    """
    Memprediksi rating User ID tertentu terhadap Place ID tertentu
    berdasarkan kemiripan dengan user lain (Collaborative Filtering).
    """
    model = data_model['model']
    pivot_table = data_model['pivot_table']
    
    # Cek apakah User ID dan Place ID ada di database training
    if user_id not in pivot_table.index:
        return 0, "User Baru (Cold Start)"
    if place_id not in pivot_table.columns:
        return 0, "Tempat Baru"

    # 1. Ambil data rating si User ini
    user_idx = pivot_table.index.get_loc(user_id)
    user_vector = pivot_table.iloc[user_idx, :].values.reshape(1, -1)

    # 2. Cari 5 User paling mirip (Neighbors)
    distances, indices = model.kneighbors(user_vector, n_neighbors=6)
    # Note: Neighbor pertama adalah dirinya sendiri, jadi kita ambil index 1-5

    similar_users_indices = indices.flatten()[1:]
    similar_users_distances = distances.flatten()[1:]

    # 3. Hitung Prediksi Rating
    # Rumus: Weighted Average berdasarkan rating user mirip tsb terhadap Place_Id ini
    
    numerator = 0
    denominator = 0
    
    found_ratings = False
    
    for i, idx in enumerate(similar_users_indices):
        sim_score = 1 - similar_users_distances[i] # Cosine distance ke similarity
        
        # Ambil User_Id asli dari index matrix
        neighbor_user_id = pivot_table.index[idx]
        
        # Cek rating user tetangga ini terhadap place_id
        rating_neighbor = pivot_table.loc[neighbor_user_id, place_id]
        
        # Hanya hitung jika tetangga pernah memberi rating (> 0)
        if rating_neighbor > 0:
            numerator += sim_score * rating_neighbor
            denominator += sim_score
            found_ratings = True

    if not found_ratings or denominator == 0:
        # Jika tidak ada user mirip yang pernah ke sana, kembalikan rata-rata tempat tsb
        # Atau return 0
        return 0, "Belum ada data dari user serupa"

    predicted_rating = numerator / denominator
    
    # Labeling
    status = "Sangat Merekomendasikan" if predicted_rating >= 4.0 else "Mungkin Kurang Suka"
    
    return round(predicted_rating, 2), status