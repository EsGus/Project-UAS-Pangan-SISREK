import streamlit as st
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# --- 1. SETUP DATA & MODEL ---
# Data Dummy (User_ID, Tempat, Rating)
data = {
    'User_ID': [1, 1, 1, 2, 2, 3, 3, 3, 4, 4],
    'Tempat': [
        'Pantai Kuta', 'Tanah Lot', 'Danau Toba',
        'Pantai Kuta', 'Tanah Lot',
        'Candi Borobudur', 'Prambanan', 'Malioboro',
        'Pantai Kuta', 'Candi Borobudur'
    ],
    'Rating': [5, 5, 4, 5, 4, 5, 5, 4, 3, 2]
}

# Fungsi cache agar tidak loading ulang terus menerus
@st.cache_data 
def load_model():
    df = pd.DataFrame(data)
    # Pivot Table
    pivot_table = df.pivot_table(index='Tempat', columns='User_ID', values='Rating').fillna(0)
    # Hitung Cosine Similarity
    similarity_matrix = cosine_similarity(pivot_table)
    # Jadikan DataFrame
    similarity_df = pd.DataFrame(similarity_matrix, index=pivot_table.index, columns=pivot_table.index)
    return df, similarity_df

# Load data
df, model_df = load_model()
list_wisata = sorted(df['Tempat'].unique().tolist())

# --- 2. TAMPILAN GUI (STREAMLIT) ---
st.set_page_config(page_title="Rekomendasi Wisata", page_icon="🌴")

st.title("🌴 Smart Travel Recommender")
st.write("Sistem rekomendasi tempat wisata menggunakan **Collaborative Filtering**.")

# Input Pilihan
st.subheader("Pilih Tempat Favorit Anda:")
selected_place = st.selectbox("Cari nama tempat...", list_wisata)

# Tombol
if st.button("Cari Rekomendasi 🔍"):
    # Logika Rekomendasi
    try:
        # Ambil data similarity untuk tempat yang dipilih
        similar_places = model_df[selected_place]
        # Urutkan dari terbesar, dan buang tempat itu sendiri
        similar_places = similar_places.sort_values(ascending=False).drop(selected_place)
        
        st.success(f"Karena Anda menyukai **{selected_place}**, mungkin Anda juga suka:")
        
        col1, col2 = st.columns(2) # Bagi tampilan jadi 2 kolom
        
        count = 0
        for place, score in similar_places.head(3).items():
            if score > 0:
                percent = round(score * 100, 1)
                # Tampilkan hasil
                with st.container():
                    st.markdown(f"### 🌟 {place}")
                    st.progress(int(percent))
                    st.caption(f"Tingkat Kecocokan: {percent}%")
                    st.markdown("---")
                count += 1
        
        if count == 0:
            st.warning("Belum ada data yang cukup mirip.")
            
    except Exception as e:
        st.error(f"Terjadi kesalahan: {e}")

# Sidebar (Opsional - Info Tambahan)
with st.sidebar:
    st.info("Aplikasi ini dibuat dengan Python & Streamlit.")