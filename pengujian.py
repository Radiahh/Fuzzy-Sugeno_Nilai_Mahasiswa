from inference import inference


def konversi_nilai(skor):
    if skor > 85:
        return "A"
    elif skor > 65:
        return "B"
    elif skor > 50:
        return "C"
    elif skor > 40:
        return "D"
    else:
        return "E"


data_uji = [
    (90, 90),
    (80, 70),
    (50, 50),
    (30, 40),
    (10, 20)
]

print("HASIL PENGUJIAN SISTEM FUZZY SUGENO")
print("-----------------------------------")

for uts, uas in data_uji:
    skor = inference(uts, uas)
    kategori = konversi_nilai(skor)

    print(f"UTS: {uts}, UAS: {uas}, Skor: {skor:.2f}, Kategori: {kategori}")