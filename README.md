# Eureka Quiz 🧮

Platform kuis Kalkulus berbasis web yang dilengkapi dengan Machine Learning untuk mengelompokkan kemampuan mahasiswa dan memberikan rekomendasi belajar yang personal. Project ini dibuat sebagai capstone project mata kuliah Machine Learning.

🔗 **Live Demo:** https://eurekaquiz.vercel.app/

---

## Tentang Project

Banyak mahasiswa kesulitan mengetahui materi Kalkulus mana yang paling lemah dan jarang mendapat rekomendasi belajar yang sesuai dengan kondisi masing-masing. Eureka Quiz mencoba menjawab masalah itu dengan menggabungkan kuis interaktif, analisis performa per materi, dan model K-Means Clustering untuk mengkategorikan mahasiswa ke dalam tiga level kemampuan: **Beginner**, **Intermediate**, dan **Advanced**.

Soal yang digunakan diambil dan diadaptasi dari buku **Kalkulus Purcell Edisi 9**, mencakup 60 soal yang terbagi dalam 3 level kesulitan (Mudah, Sedang, Sulit) dan 6 topik utama:

- Limit
- Turunan
- Aplikasi Turunan
- Integral Tentu
- Teknik Integrasi
- Integral Lipat

---

## Fitur Utama

- **Autentikasi mahasiswa** — daftar dan login menggunakan NIM
- **Kuis per level** — 20 soal acak setiap sesi, dengan navigasi antar soal dan timer
- **Konfirmasi submit** — peringatan jika ada soal yang belum terjawab sebelum submit
- **Hasil & analisis** — skor total, breakdown per materi, dan analisis tingkat kesulitan
- **Visualisasi kompetensi** — bar chart per level dan radar chart gabungan di dashboard
- **Kategori kemampuan (K-Means)** — mahasiswa dikelompokkan berdasarkan profil performa, bukan cuma nilai akhir
- **Rekomendasi belajar** — sumber belajar dipilih otomatis berdasarkan materi yang masih lemah
- **Riwayat kuis** — tersimpan secara lokal sehingga tetap ada meski logout

---

## Tech Stack

| Bagian | Teknologi |
|---|---|
| Frontend | React + Vite + Tailwind CSS |
| Backend | Flask (Python) REST API |
| Database | MySQL (Aiven) |
| Machine Learning | Scikit-learn (K-Means Clustering) |
| Deployment | Vercel (frontend), Railway (backend) |

---

## Machine Learning

### K-Means Clustering

Model K-Means dilatih menggunakan 600 data hasil pengerjaan kuis (sintetis, dibangkitkan dengan distribusi yang realistis) untuk mengelompokkan mahasiswa ke dalam 3 cluster berdasarkan 11 fitur sekaligus: skor total, jumlah benar, waktu pengerjaan, skor per materi (6 materi), dan skor per tingkat kesulitan.

Mengapa K=3 meskipun secara statistik K=2 lebih optimal (silhouette score lebih tinggi)? Karena pembagian 3 kelompok—Beginner, Intermediate, Advanced—lebih bermakna secara pedagogis dan sejalan dengan sistem penilaian PAP (Penilaian Acuan Patokan) yang umum dipakai di perguruan tinggi.

Hasil pengelompokan:
- **Beginner** — centroid skor total ±35.8
- **Intermediate** — centroid skor total ±59.3
- **Advanced** — centroid skor total ±80.0

Yang membedakan dari sistem rule-based biasa: dua mahasiswa dengan skor yang sama bisa masuk kategori berbeda kalau waktu pengerjaan atau penguasaan materinya berbeda. Kategori ditentukan dari jarak ke centroid terdekat, bukan dari satu angka threshold saja.

### Rekomendasi Berbasis Aturan

Setiap materi dengan skor di bawah 60% dianggap "lemah" dan dapat 2-3 sumber belajar; skor 60-79% dianggap "cukup" dan dapat 1 sumber tambahan; skor ≥80% dianggap sudah baik. Sumber belajar diambil dari referensi Indonesia (buku Purcell, video YouTube, OCW universitas) yang relevan dengan topik tersebut.

---

## Struktur Folder

```
CapstoneDC/
├── quizml-frontend/        # React + Vite + Tailwind
│   └── src/
│       ├── pages/           # Login, Register, Dashboard, Quiz, Result
│       └── components/      # RadarChart, dll
├── quizml-backend/
│   └── backend/
│       ├── app.py
│       ├── routes/          # auth, quiz, submit, student
│       ├── ml/              # clustering.py, recommendation.py, analyzer.py
│       └── utils/           # db.py
└── database/
    ├── schema.sql
    ├── schema_users.sql
    └── update_questions.sql
```

---

## Menjalankan Secara Lokal

### Backend

```bash
cd quizml-backend/backend
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Buat file `.env`:
```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=
MYSQL_DB=quiz
FLASK_DEBUG=True
SECRET_KEY=quizml-secret-key-2024
```

Jalankan:
```bash
python app.py
```

### Frontend

```bash
cd quizml-frontend
npm install
npm run dev
```

### Database

Jalankan ketiga file SQL secara berurutan di MySQL:
1. `database/schema.sql`
2. `database/schema_users.sql`
3. `database/update_questions.sql`

---

## Alur Penggunaan

1. Mahasiswa mendaftar dengan NIM, nama, dan password
2. Login → masuk ke dashboard
3. Pilih level (Mudah/Sedang/Sulit)
4. Mengerjakan 20 soal acak, dengan navigasi bebas antar soal
5. Submit → muncul konfirmasi jika ada soal kosong
6. Backend menghitung skor, menjalankan K-Means, dan menyusun rekomendasi
7. Halaman hasil menampilkan skor, analisis per materi, kategori kemampuan, dan rekomendasi belajar
8. Riwayat tersimpan dan bisa dilihat di dashboard, lengkap dengan radar chart gabungan dari semua percobaan
