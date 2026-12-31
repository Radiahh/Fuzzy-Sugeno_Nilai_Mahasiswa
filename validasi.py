
from inference import inference

print("=== VALIDASI MONOTONISITAS SUGENO ===")

data_uji = [
    (20, 30, 40, 50),
    (40, 50, 60, 70),
    (60, 70, 80, 90),
    (80, 90, 50, 60),
    (90, 40, 70, 30)
]

nama_input = ["UTS", "UAS", "Kuis1", "Kuis2"]

for indeks, nama in enumerate(nama_input):
    pelanggaran = 0

    for data in data_uji:
        nilai = list(data)

        skor_awal = inference(*nilai)

        nilai[indeks] += 1
        skor_berikutnya = inference(*nilai)

        if skor_berikutnya < skor_awal - 0.000001:
            pelanggaran += 1

    print(f"Pelanggaran {nama}: {pelanggaran}")

print("Validasi selesai.")
