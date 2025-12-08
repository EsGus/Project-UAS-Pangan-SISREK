Kelompok : Penerapan Tempat Wisata dalam Sistem Rekomendasi Menggunakan model Rekomendasi : Collaborative Filltering

Untuk jalankan program pastikan sudah menginstall streamlit

Lalu, untuk menjalankan program, jalankan perintah berikut:
streamlit run Main.py 

Login dengan username: Admin dan password: Admin123

Terdapat beberapa fitur di dashboard, yaitu;
1. pilih User ID
2. Pilih Tempat Wisata
3. Klik dropdown "Cari Tempat"
4. Klik Tombol "Prediksi Rating 🔮"
5. Logout

Panduan Penggunaan Sistem Rekomendasi

Berikut adalah alur penggunaan aplikasi setelah Login:

1. Pilih Target User Pada Sidebar sebelah kiri, pilih nomor ID User. Sistem akan menampilkan profil user tersebut (misal: "Laki-laki, Asal Jawa Barat").

2. Pilih Destinasi Pada kolom "Cari Tempat", pilih tempat wisata yang ingin dicek (misal: Candi Borobudur).

3. Lakukan Prediksi Klik tombol "Prediksi Rating 🔮".

4. Hasil Analisa Sistem akan menghitung kemiripan user tersebut dengan user lain, lalu memunculkan hasil:
    - Angka Rating: Estimasi nilai (Skala 1.0 - 5.0) yang mungkin diberikan user.
    - Status Rekomendasi:
        - Jika Rating ≥ 4.0 : Sangat Direkomendasikan (User kemungkinan besar suka).
        - Jika Rating < 4.0 : Biasa Saja (Kurang prioritas).
        -Jika 0 : Data Kurang (Belum ada user serupa yang pernah ke sana).

5. Detail Tempat Di bawah hasil prediksi, Anda bisa melihat detail informasi tempat wisata tersebut (Harga Tiket, Kategori, dan Deskripsi).