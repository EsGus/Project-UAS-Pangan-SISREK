import streamlit as st
import pandas as pd
import os
from Model.prediction import load_cf_model, predict_cf_rating

# --- Setup ---
if 'logged_in' not in st.session_state: st.session_state.logged_in = False
if 'role' not in st.session_state: st.session_state.role = None 
if 'cf_data' not in st.session_state: st.session_state.cf_data = None

# Load Model
model_data = load_cf_model()
if model_data:
    st.session_state.cf_data = model_data
    all_users = list(model_data['pivot_table'].index)
    
    # Ambil Data User (BARU)
    df_user = model_data.get('df_user', pd.DataFrame()) 
    
    # Mapping Nama Tempat
    df_places = model_data['df_places']
    place_map = dict(zip(df_places['Place_Name'], df_places['Place_Id']))
    place_names = list(df_places['Place_Name'].unique())

# --- Login ---
def login():
    st.set_page_config(layout="centered")
    st.title("Sistem Rekomendasi (CF)")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if username == "Admin" and password == "Admin123":
            st.session_state.logged_in = True
            st.session_state.role = "Admin"
            st.rerun()
        else:
            st.error("Username/Password Salah!")

# --- Dashboard ---
def dashboard():
    st.sidebar.title(f"Login sebagai: {st.session_state.role}")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()
    
    st.title("Sistem Rekomendasi Pariwisata Magelang 🏯")
    
    if st.session_state.cf_data is None:
        st.error("Model belum dimuat! Jalankan training.py dulu.")
        return

    # --- INPUT USER ---
    st.sidebar.header("Pilih User")
    selected_user_id = st.sidebar.selectbox("Pilih User ID", all_users)
    
    # --- FITUR BARU: Tampilkan Profil User ---
    if not df_user.empty:
        user_info = df_user[df_user['User_Id'] == selected_user_id]
        if not user_info.empty:
            st.sidebar.markdown("### 👤 Profil User")
            st.sidebar.info(
                f"**Usia:** {user_info.iloc[0]['Age']}\n\n"
                f"**Asal:** {user_info.iloc[0]['Regional']}\n\n"
                f"**Gender:** {user_info.iloc[0]['Gender']}"
            )
        else:
            st.sidebar.warning("Data profil user ini tidak ditemukan.")

    # --- INPUT TEMPAT ---
    st.sidebar.header("Pilih Tempat Wisata")
    selected_place_name = st.sidebar.selectbox("Cari Tempat:", place_names)
    selected_place_id = place_map[selected_place_name]
    
    # Tombol Prediksi
    if st.sidebar.button("Prediksi Rating 🔮"):
        rating, status = predict_cf_rating(selected_user_id, selected_place_id, st.session_state.cf_data)
        
        st.subheader(f"Hasil Prediksi")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Estimasi Rating", f"{rating} / 5.0")
        with col2:
            if rating >= 4.0:
                st.success(f"Rekomendasi: {status} (Sangat Direkomendasikan)")
            elif rating > 0:
                st.warning(f"Rekomendasi: {status} (Biasa Saja)")
            else:
                st.info("Data tidak cukup untuk prediksi.")
        
        # Tampilkan Detail Tempat
        place_detail = df_places[df_places['Place_Id'] == selected_place_id].iloc[0]
        with st.expander("Lihat Detail Tempat Wisata"):
            st.write(f"**Kategori:** {place_detail['Category']}")
            st.write(f"**Harga Tiket:** Rp {place_detail['Weekend_Holiday_Price']}")
            st.write(f"**Deskripsi:** {place_detail['Description']}")

# --- Main App ---
if st.session_state.logged_in:
    dashboard()
else:
    login()