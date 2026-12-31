# Klasifikasi Nilai Mahasiswa - Fuzzy Sugeno Orde Nol

Tugas Besar Kecerdasan Buatan. Input: UTS, UAS, Kuis 1, Kuis 2 (0-100). Output: skor dan kategori A-E.

## Kebutuhan
Python 3 dan Matplotlib: `pip install matplotlib`

## Menjalankan
| Perintah | Fungsi |
|---|---|
| `python buat_dataset.py` | Membuat `dataset_nilai.csv` (101 data sintetis) |
| `python main.py` | Menu 1: klasifikasi dataset; menu 2: cek satu nilai |
| `python evaluasi.py` | Distribusi kategori dan grafiknya (jalankan `main.py` menu 1 lebih dulu) |
| `python visualisasi.py` | Grafik keanggotaan input |
| `python grafik_singleton.py` | Grafik output singleton |

Akurasi, confusion matrix, dan alpha-predikat: lihat `uji_akurasi.py` dan `tampil_alpha.py` di https://github.com/Radiahh/Fuzzy-Mamdani_Nilai_Mahasiswa

## Struktur
- `fuzzy.py`: fungsi keanggotaan
- `rules.py`: 625 rule
- `inference.py`: inferensi (PRODUCT) dan rata-rata terbobot
- `Perhitungan_Manual_Fuzzy.pdf`: perhitungan manual

## Catatan
`pengujian.py` dan `validasi.py` masih memakai versi 2 input sehingga belum dapat dijalankan.
