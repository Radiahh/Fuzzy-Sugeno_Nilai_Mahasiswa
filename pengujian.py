
from inference import inference


def konversi_nilai(skor):
    if skor >= 85:
        return "A"
    elif skor >= 65:
        return "B"
    elif skor >= 50:
        return "C"
    elif skor >= 40:
        return "D"
    else:
        return "E"


# Data pengujian dengan 4 input
data_uji = [
    (90, 90, 90, 90),
    (80, 75, 70, 80),
    (60, 60, 55, 65),
    (45, 40, 45, 40),
    (10, 15, 20, 10),
    (90, 50, 80, 40)
]

print("HASIL PENGUJIAN SISTEM FUZZY SUGENO")
print("-----------------------------------")

for uts, uas, kuis1, kuis2 in data_uji:
    skor = inference(uts, uas, kuis1, kuis2)
    kategori = konversi_nilai(skor)

    nilai_akhir = (
        uts * 0.3 +
        uas * 0.3 +
        kuis1 * 0.2 +
        kuis2 * 0.2
    )

    print(f"UTS       : {uts}")
    print(f"UAS       : {uas}")
    print(f"Kuis 1    : {kuis1}")
    print(f"Kuis 2    : {kuis2}")
    print(f"Nilai Akhir: {nilai_akhir:.2f}")
    print(f"Skor Sugeno: {skor:.2f}")
    print(f"Kategori   : {kategori}")
    print("-----------------------------------")
