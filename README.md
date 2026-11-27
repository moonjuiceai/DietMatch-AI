# DietMatch AI
### Sistem Rekomendasi Makanan Berdasarkan Kebutuhan Kalori dan Tujuan Diet

# Identitas 
Nama  : Metha Ayu Kirani <br>
NIM   : 253307068<br>
Kelas : 3C
 
## 1. Masalah yang Diselesaikan

DietMatch AI merupakan aplikasi berbasis web yang membantu pengguna menemukan rekomendasi makanan sesuai kebutuhan kalori harian dan tujuan diet.

Masalah yang ingin diselesaikan adalah kesulitan menentukan pilihan makanan berdasarkan kebutuhan nutrisi setiap individu. Setiap orang memiliki kebutuhan kalori dan tujuan diet yang berbeda, sehingga diperlukan sistem yang dapat memberikan rekomendasi makanan secara lebih personal.

Aplikasi ini menghitung kebutuhan kalori harian pengguna, kemudian menggunakan algoritma K-Nearest Neighbors (KNN) untuk memberikan lima rekomendasi makanan berdasarkan karakteristik nutrisinya.

## 2. Dataset

- **Nama dataset:** Nutrition Dataset (`nutrition.csv`)
- **Sumber:** Kaggle – [https://www.kaggle.com/datasets/anasfikrihanif/indonesian-food-and-drink-nutrition-dataset?utm_source=chatgpt.com]
- **Format:** CSV
- **Lisensi:** CC0: Public Domain
- **Jumlah data:** Mengikuti jumlah baris data valid pada dataset setelah proses preprocessing.

**Fitur dataset yang digunakan:**

| Kolom | Keterangan |
|---|---|
| id | Identitas makanan |
| name | Nama makanan |
| image | Gambar makanan |
| calories | Kandungan kalori |
| proteins | Kandungan protein |
| fat | Kandungan lemak |
| carbohydrate | Kandungan karbohidrat |

Dataset digunakan sebagai sumber data utama dalam proses pengolahan dan rekomendasi makanan.

## 3. Metode

Metode yang digunakan adalah **Machine Learning dengan algoritma K-Nearest Neighbors (KNN)**.

KNN digunakan untuk mencari lima makanan yang memiliki karakteristik nutrisi paling dekat dengan profil target pengguna.

Tahapan metode:

1. **Input Data:** Pengguna memasukkan jenis kelamin, usia, berat badan, tinggi badan, dan tingkat aktivitas fisik.
2. **Perhitungan Kalori:** Sistem menghitung kebutuhan kalori harian menggunakan rumus Mifflin-St Jeor.
3. **Pemilihan Tujuan Diet:** Pengguna memilih salah satu dari empat tujuan diet:
   - Low Calorie
   - High Protein
   - Balanced Diet
   - Low Fat
4. **Preprocessing:** Sistem membersihkan data kosong dan data nutrisi yang tidak valid.
5. **Feature Selection:** Menggunakan empat fitur, yaitu calories, proteins, fat, dan carbohydrate.
6. **Normalization:** Menggunakan StandardScaler untuk menyamakan skala fitur.
7. **KNN:** Menggunakan NearestNeighbors dengan Euclidean Distance untuk mencari lima makanan terdekat dari profil target.
8. **Output:** Sistem menampilkan lima rekomendasi makanan beserta informasi nutrisinya.

**Teknologi yang digunakan:**
- Python
- Django
- Pandas
- Scikit-learn
- HTML dan CSS
- Dataset CSV dari Kaggle

## 4. Hasil & Evaluasi

DietMatch AI menghasilkan lima rekomendasi makanan berdasarkan kebutuhan kalori dan tujuan diet pengguna.

Fitur yang berhasil dikembangkan:
- Kalkulator kebutuhan kalori harian.
- Pemilihan empat tujuan diet.
- Rekomendasi lima makanan menggunakan KNN.
- Informasi kandungan kalori, protein, lemak, dan karbohidrat.
- Halaman detail informasi makanan.

**Pengujian sistem:**

| No. | Skenario Pengujian | Hasil yang Diharapkan |
|---|---|---|
| 1 | Memasukkan data tubuh yang valid | Hasil kebutuhan kalori ditampilkan |
| 2 | Memasukkan data yang tidak valid | Sistem menampilkan pesan kesalahan |
| 3 | Memilih Low Calorie | Sistem memberikan rekomendasi berdasarkan profil Low Calorie |
| 4 | Memilih High Protein | Sistem memberikan rekomendasi berdasarkan profil High Protein |
| 5 | Memilih Balanced Diet | Sistem memberikan rekomendasi berdasarkan profil Balanced Diet |
| 6 | Memilih Low Fat | Sistem memberikan rekomendasi berdasarkan profil Low Fat |
| 7 | Mengklik kartu makanan | Sistem menampilkan halaman detail makanan |

Evaluasi dilakukan melalui pengujian fungsional dan pemeriksaan hasil rekomendasi. Sistem belum menggunakan pengukuran akurasi klasifikasi karena KNN pada proyek ini digunakan untuk pencarian kemiripan (nearest neighbors), bukan klasifikasi label.

## 5. Cara Menjalankan

**Persyaratan:**
- Python
- Visual Studio Code
- Django
- Pandas
- Scikit-learn

**Langkah menjalankan aplikasi:**

1. Buka folder proyek DietMatch-AI di Visual Studio Code.
2. Aktifkan virtual environment:

```bash
venv\Scripts\activate
```

3. Instal library yang dibutuhkan:

```bash
pip install django pandas scikit-learn
```

4. Pastikan dataset `nutrition.csv` berada di folder `dataset/`.
5. Jalankan server Django:

```bash
python manage.py runserver
```

6. Buka browser dan akses:

```text
http://127.0.0.1:8000/
```

## 6. Refleksi Singkat

**Hal yang berhasil:**

Proyek DietMatch AI berhasil dikembangkan menjadi aplikasi web menggunakan Django. Aplikasi dapat menghitung kebutuhan kalori harian, menyediakan pilihan tujuan diet, dan memberikan rekomendasi makanan menggunakan algoritma KNN berdasarkan karakteristik nutrisi dari dataset.

**Keterbatasan:**

Rekomendasi masih bergantung pada kelengkapan dataset dan empat fitur nutrisi yang digunakan. Hasil rekomendasi merupakan pencarian kemiripan data, sehingga belum dapat dianggap sebagai saran medis atau jaminan bahwa makanan tersebut paling sesuai untuk kondisi kesehatan setiap individu.

**Rencana perbaikan:**

Pengembangan selanjutnya dapat dilakukan dengan menambahkan dataset yang lebih lengkap, memperluas fitur nutrisi, dan melakukan evaluasi kualitas rekomendasi menggunakan pengujian yang lebih mendalam.

---

**DietMatch AI – Eat Healthy, Live Better.**

Modul Sistem Cerdas — Pertemuan 15 (UAS)
