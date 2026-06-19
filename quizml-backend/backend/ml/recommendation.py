"""
Rule-Based Recommendation System — Kalkulus Purcell Edisi 9
Materi: Limit, Turunan, Aplikasi Turunan, Integral Tentu, Teknik Integrasi, Integral Lipat

Update: Link rekomendasi diganti dengan sumber Indonesia (Scribd, YouTube, UI OCW, ITB)
        + Analisis deskriptif untuk bab yang lemah
"""

THRESHOLD_LEMAH  = 60
THRESHOLD_SEDANG = 80

# ─────────────────────────────────────────────────────────────
# ANALISIS DESKRIPTIF PER MATERI
# Ditampilkan ketika skor mahasiswa di bawah threshold
# ─────────────────────────────────────────────────────────────
ANALISIS_DESKRIPTIF = {
    'Limit': {
        'lemah': (
            "Pemahaman konsep limit masih perlu diperkuat. "
            "Fokus pada definisi intuitif limit, sifat-sifat limit aljabar, "
            "limit trigonometri, dan limit tak hingga. "
            "Pastikan kamu bisa membedakan kapan limit ada dan kapan tidak ada."
        ),
        'sedang': (
            "Pemahaman limit sudah cukup baik. "
            "Tingkatkan kemampuan pada soal limit yang melibatkan bentuk tak tentu "
            "(0/0, ∞/∞) dan teknik manipulasi aljabar seperti faktorisasi dan konjugasi."
        ),
    },
    'Turunan': {
        'lemah': (
            "Penguasaan aturan turunan masih kurang. "
            "Pelajari kembali aturan dasar (pangkat, perkalian, pembagian), "
            "turunan fungsi trigonometri, dan aturan rantai untuk fungsi komposisi. "
            "Latih juga turunan implisit dan turunan tingkat tinggi."
        ),
        'sedang': (
            "Dasar turunan sudah dikuasai. "
            "Fokus pada soal yang menggabungkan beberapa aturan sekaligus "
            "dan penerapan turunan pada persamaan implisit yang kompleks."
        ),
    },
    'Aplikasi Turunan': {
        'lemah': (
            "Aplikasi turunan perlu lebih banyak latihan. "
            "Pelajari cara menemukan titik kritis, menentukan nilai maksimum/minimum lokal, "
            "kemonotonan fungsi, kecekungan grafik, dan titik belok. "
            "Latih juga soal optimasi dan Teorema Nilai Rata-rata (MVT)."
        ),
        'sedang': (
            "Konsep dasar aplikasi turunan sudah dipahami. "
            "Tingkatkan kemampuan pada soal optimasi yang lebih kompleks "
            "dan interpretasi grafik fungsi secara menyeluruh."
        ),
    },
    'Integral Tentu': {
        'lemah': (
            "Pemahaman integral tentu masih perlu diperkuat. "
            "Mulai dari definisi Jumlah Riemann, Teorema Dasar Kalkulus (TFK) I dan II, "
            "sifat-sifat integral tentu, dan teknik substitusi dasar. "
            "Latih cara menghitung luas daerah di bawah kurva."
        ),
        'sedang': (
            "Dasar integral tentu sudah baik. "
            "Fokus pada soal yang melibatkan sifat fungsi genap/ganjil, "
            "integral dengan batas variabel, dan penerapan TFK yang lebih kompleks."
        ),
    },
    'Teknik Integrasi': {
        'lemah': (
            "Teknik integrasi lanjut perlu dipelajari lebih mendalam. "
            "Kuasai integrasi parsial (∫u dv), substitusi trigonometri, "
            "dan dekomposisi pecahan parsial untuk fungsi rasional. "
            "Latih pengenalan pola — kapan menggunakan teknik yang mana."
        ),
        'sedang': (
            "Beberapa teknik integrasi sudah dikuasai. "
            "Tingkatkan kemampuan pada kombinasi teknik, "
            "integral trigonometri pangkat tinggi, dan integral fungsi rasional kompleks."
        ),
    },
    'Integral Lipat': {
        'lemah': (
            "Integral lipat merupakan materi paling menantang di kalkulus. "
            "Mulai dari integral lipat dua (urutan integrasi, pembalikan urutan), "
            "lalu lanjutkan ke koordinat polar dan integral lipat tiga. "
            "Fokus pada penentuan batas integrasi yang benar dari deskripsi daerah."
        ),
        'sedang': (
            "Konsep dasar integral lipat sudah dipahami. "
            "Tingkatkan kemampuan pada perubahan ke koordinat polar, "
            "integral lipat tiga, dan penerapan pada volume benda putar."
        ),
    },
}

# ─────────────────────────────────────────────────────────────
# REKOMENDASI SUMBER BELAJAR
# Link diperbarui dengan sumber Indonesia yang relevan
# ─────────────────────────────────────────────────────────────
RECOMMENDATIONS = {
    'Limit': {
        'lemah': [
            {
                'judul':    'Scribd - Bab 1: Limit Kalkulus Purcell',
                'url':      'https://id.scribd.com/document/323706086/Kalkulus-Purcell-Bab-1-Limit',
                'tipe':     'Buku',
                'deskripsi':'Modul pembahasan teks materi Bab 1 yang mengacu langsung pada struktur materi di buku Purcell.',
            },
            {
                'judul':    'YouTube - Konsep Dasar Limit Fungsi',
                'url':      'https://www.youtube.com/watch?v=PGgi482diXE',
                'tipe':     'Video',
                'deskripsi':'Video pengantar untuk memahami cara kerja dan definisi intuitif dari limit fungsi.',
            },
            {
                'judul':    'YouTube - Sifat-Sifat Limit Aljabar',
                'url':      'https://www.youtube.com/watch?v=yiE01eKHPhY',
                'tipe':     'Video',
                'deskripsi':'Penjelasan mendalam mengenai teorema limit utama dan contoh pengerjaan soal aljabar.',
            },
        ],
        'sedang': [
            {
                'judul':    'Scribd - Ringkasan Limit Purcell Edisi 9',
                'url':      'https://www.scribd.com/document/829886405/MATERI-LIMIT-Purcell-Buku-Kalkulus-Purcell-Edisi-9-Jilid-1-INDONESIA-73-110',
                'tipe':     'Buku',
                'deskripsi':'Terjemahan dan rangkuman sub-bab limit untuk halaman 73-110 Purcell Edisi 9.',
            },
        ],
    },

    'Turunan': {
        'lemah': [
            {
                'judul':    'Scribd - E-Book Kalkulus Purcell Edisi 9 Jilid 1',
                'url':      'https://id.scribd.com/document/534445050/Kalkulus-Purcell-Edisi-9-Jilid-1',
                'tipe':     'Buku',
                'deskripsi':'Salinan digital buku teks utama versi Indonesia yang mencakup aturan pencarian turunan dasar.',
            },
            {
                'judul':    'YouTube - Be Math 45z: Aturan Rantai (Purcell Sub-Bab 2.4)',
                'url':      'https://www.youtube.com/watch?v=f5ktbMwmOTM',
                'tipe':     'Video',
                'deskripsi':'Video tutorial yang membedah soal-soal turunan fungsi komposisi (aturan rantai) langsung dari sub-bab buku Purcell.',
            },
        ],
        'sedang': [
            {
                'judul':    'Scribd - E-Book Kalkulus Purcell Edisi 9 Jilid 1',
                'url':      'https://id.scribd.com/document/534445050/Kalkulus-Purcell-Edisi-9-Jilid-1',
                'tipe':     'Buku',
                'deskripsi':'Fokus pada bab 2.4-2.7 untuk aturan rantai, turunan implisit, dan turunan tingkat tinggi.',
            },
        ],
    },

    'Aplikasi Turunan': {
        'lemah': [
            {
                'judul':    'Universitas Indonesia - Slide OCW Bab 3 Aplikasi Turunan',
                'url':      'https://www.google.com/search?q=ocw.ui.ac.id+bab3+aplikasi+turunan',
                'tipe':     'Artikel',
                'deskripsi':'Catatan kuliah resmi dari UI mengenai nilai maksimum-minimum, kemonotonan, dan kecekungan kurva.',
            },
            {
                'judul':    'YouTube - Zero Tutorial: Titik Kritis & Maks-Min',
                'url':      'https://www.youtube.com/watch?v=O0WA5k126es',
                'tipe':     'Video',
                'deskripsi':'Penjelasan taktis cara menentukan titik stasioner, titik singular, dan ujung interval pada aplikasi turunan Bab 3.',
            },
        ],
        'sedang': [
            {
                'judul':    'YouTube - Zero Tutorial: Titik Kritis & Maks-Min',
                'url':      'https://www.youtube.com/watch?v=O0WA5k126es',
                'tipe':     'Video',
                'deskripsi':'Fokus pada soal optimasi dan penerapan Mean Value Theorem dari buku Purcell Bab 3.',
            },
        ],
    },

    'Integral Tentu': {
        'lemah': [
            {
                'judul':    'Google Books - Kalkulus Jilid 1 (Pendekatan Konseptual)',
                'url':      'https://books.google.com/books/about/Kalkulus.html?id=ccD8DwAAQBAJ',
                'tipe':     'Buku',
                'deskripsi':'Buku referensi lokal yang menjelaskan integral tentu melalui pendekatan Jumlah Riemann dan Teorema Fundamental Kalkulus.',
            },
            {
                'judul':    'YouTube - Pengenalan Visual Jumlah Riemann',
                'url':      'https://www.youtube.com/watch?v=PGgi482diXE',
                'tipe':     'Video',
                'deskripsi':'Sangat membantu untuk memvisualisasikan bagaimana persegi panjang di bawah kurva membentuk konsep integral tentu.',
            },
        ],
        'sedang': [
            {
                'judul':    'Google Books - Kalkulus Jilid 1',
                'url':      'https://books.google.com/books/about/Kalkulus.html?id=ccD8DwAAQBAJ',
                'tipe':     'Buku',
                'deskripsi':'Fokus pada Bab 4 sub-bab sifat integral tentu dan penerapan Teorema Dasar Kalkulus (TFK).',
            },
        ],
    },

    'Teknik Integrasi': {
        'lemah': [
            {
                'judul':    'Scribd - Catatan Kuliah Bab 7 Teknik Pengintegralan',
                'url':      'https://id.scribd.com/document/534197101/Kalkulus-Purcell',
                'tipe':     'Buku',
                'deskripsi':'Berisi rangkuman rumus integral parsial, substitusi trigonometri, dan dekomposisi pecahan parsial.',
            },
            {
                'judul':    'YouTube - Pembahasan Soal Purcell: 7.2 Integration by Parts',
                'url':      'https://www.youtube.com/watch?v=d_frTuI3ZzE',
                'tipe':     'Video',
                'deskripsi':'Pembahasan video spesifik untuk latihan soal integral parsial bersumber langsung dari buku Purcell.',
            },
            {
                'judul':    'YouTube - Tutorial Bab 7 Kalkulus ITB',
                'url':      'https://www.youtube.com/watch?v=R84hnemaL-s',
                'tipe':     'Video',
                'deskripsi':'Pembahasan teknik integrasi fungsi rasional (pecahan parsial) berdasarkan standardisasi kalkulus dasar ITB.',
            },
        ],
        'sedang': [
            {
                'judul':    'YouTube - Tutorial Bab 7 Kalkulus ITB',
                'url':      'https://www.youtube.com/watch?v=R84hnemaL-s',
                'tipe':     'Video',
                'deskripsi':'Fokus pada teknik pecahan parsial dan substitusi trigonometri dari materi kalkulus ITB.',
            },
        ],
    },

    'Integral Lipat': {
        'lemah': [
            {
                'judul':    'Semantic Scholar - Kalkulus dan Geometri Analitis Jilid 2 (Purcell)',
                'url':      'https://www.semanticscholar.org/paper/Kalkulus-dan-Geometri-Analitis-Jilid-2-(Edisi-Purcell/ea651e7a0976cc7b459c7a397773f1e8a2b1a62e',
                'tipe':     'Buku',
                'deskripsi':'Referensi akademik teks Purcell Jilid 2 untuk materi kalkulus peubah banyak (multivariabel).',
            },
            {
                'judul':    'YouTube - Kurniati Math: 13.4 Integral Lipat Dua Koordinat Polar',
                'url':      'https://www.youtube.com/watch?v=IWSAPA459Ik',
                'tipe':     'Video',
                'deskripsi':'Tutorial langkah demi langkah mengubah batas integral dari sistem Kartesius ke koordinat polar.',
            },
            {
                'judul':    'YouTube - Dwi Anggaini: Batas Integral Lipat Daerah Non-Persegi Panjang',
                'url':      'https://www.youtube.com/watch?v=zR2Pycs1ClY',
                'tipe':     'Video',
                'deskripsi':'Melatih logika dalam menentukan batas atas/bawah ketika daerah integrasinya dibatasi kurva tidak beraturan.',
            },
        ],
        'sedang': [
            {
                'judul':    'YouTube - Kurniati Math: 13.4 Integral Lipat Dua Koordinat Polar',
                'url':      'https://www.youtube.com/watch?v=IWSAPA459Ik',
                'tipe':     'Video',
                'deskripsi':'Tingkatkan kemampuan perubahan ke koordinat polar dan penentuan batas integral lipat yang kompleks.',
            },
        ],
    },
}


def get_recommendations(scores: dict) -> dict:
    """
    Hasilkan rekomendasi belajar + analisis deskriptif berdasarkan skor per materi.

    Args:
        scores: dict {materi: skor} — hanya materi yang dikerjakan

    Returns:
        dict berisi materi_terlemah, rekomendasi, ringkasan, analisis_deskriptif
    """
    rekomendasi        = {}
    analisis           = {}
    lemah_list         = []
    sedang_list        = []

    for materi, skor in scores.items():
        if materi not in RECOMMENDATIONS:
            continue

        if skor < THRESHOLD_LEMAH:
            lemah_list.append(materi)
            rekomendasi[materi] = {
                'level':  'lemah',
                'skor':   skor,
                'sumber': RECOMMENDATIONS[materi]['lemah'],
            }
            analisis[materi] = {
                'status':      'Perlu Perhatian',
                'deskripsi':   ANALISIS_DESKRIPTIF[materi]['lemah'],
                'skor':        skor,
            }

        elif skor < THRESHOLD_SEDANG:
            sedang_list.append(materi)
            rekomendasi[materi] = {
                'level':  'sedang',
                'skor':   skor,
                'sumber': RECOMMENDATIONS[materi]['sedang'],
            }
            analisis[materi] = {
                'status':      'Cukup Baik',
                'deskripsi':   ANALISIS_DESKRIPTIF[materi]['sedang'],
                'skor':        skor,
            }

        else:
            analisis[materi] = {
                'status':    'Baik',
                'deskripsi': f'Penguasaan {materi} sudah baik dengan skor {round(skor)}%. Pertahankan!',
                'skor':      skor,
            }

    materi_terlemah = min(scores, key=scores.get) if scores else '-'

    if lemah_list:
        ringkasan = f"Fokus perbaiki materi: {', '.join(lemah_list)}. Gunakan sumber belajar yang direkomendasikan."
    elif sedang_list:
        ringkasan = f"Tingkatkan pemahaman di: {', '.join(sedang_list)}. Kamu sudah di jalur yang benar!"
    else:
        ringkasan = "Performa sangat baik di semua materi! Terus latihan soal tingkat lanjut dari Purcell."

    return {
        'materi_terlemah':     materi_terlemah,
        'rekomendasi':         rekomendasi,
        'analisis_deskriptif': analisis,
        'ringkasan':           ringkasan,
        'lemah_count':         len(lemah_list),
        'sedang_count':        len(sedang_list),
    }
