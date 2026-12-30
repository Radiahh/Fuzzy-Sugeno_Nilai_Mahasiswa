import csv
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


def klasifikasi_dataset():

    with open("dataset_nilai.csv", "r") as file_input, \
         open("hasil_klasifikasi.csv", "w", newline="") as file_output:

        reader = csv.DictReader(file_input)
        writer = csv.writer(file_output)

        writer.writerow([
            "UTS", "UAS", "Kuis1", "Kuis2",
            "Skor Sugeno", "Kategori"
        ])

        jumlah = 0

        for row in reader:

            uts = float(row["UTS"])
            uas = float(row["UAS"])
            kuis1 = float(row["Kuis1"])
            kuis2 = float(row["Kuis2"])

            skor = inference(uts, uas, kuis1, kuis2)
            kategori = konversi_nilai(skor)

            writer.writerow([
                uts, uas, kuis1, kuis2,
                round(skor, 2), kategori
            ])

            jumlah += 1

    print("\nKlasifikasi selesai!")
    print("Jumlah data:", jumlah)
    print("File hasil: hasil_klasifikasi.csv")


def cek_nilai_manual():

    print("\n=== CEK KLASIFIKASI NILAI MAHASISWA ===")

    try:
        uts = float(input("Masukkan nilai UTS (0-100): "))
        uas = float(input("Masukkan nilai UAS (0-100): "))
        kuis1 = float(input("Masukkan nilai Kuis 1 (0-100): "))
        kuis2 = float(input("Masukkan nilai Kuis 2 (0-100): "))

        if not all(0 <= nilai <= 100 for nilai in [uts, uas, kuis1, kuis2]):
            print("Nilai harus berada antara 0 sampai 100!")
            return

        nilai_akhir = (
            uts * 0.3 +
            uas * 0.3 +
            kuis1 * 0.2 +
            kuis2 * 0.2
        )

        skor_sugeno = inference(uts, uas, kuis1, kuis2)
        kategori = konversi_nilai(skor_sugeno)

        print("\n=== HASIL KLASIFIKASI ===")
        print(f"Nilai UTS        : {uts}")
        print(f"Nilai UAS        : {uas}")
        print(f"Nilai Kuis 1     : {kuis1}")
        print(f"Nilai Kuis 2     : {kuis2}")
        print(f"Nilai Akhir      : {nilai_akhir:.2f}")
        print(f"Skor Sugeno      : {skor_sugeno:.2f}")
        print(f"Kategori         : {kategori}")

    except ValueError:
        print("Input harus berupa angka!")


if __name__ == "__main__":

    print("\n=== SISTEM KLASIFIKASI FUZZY SUGENO ===")
    print("1. Klasifikasi seluruh dataset")
    print("2. Cek nilai mahasiswa manual")

    pilihan = input("Pilih menu (1/2): ")

    if pilihan == "1":
        klasifikasi_dataset()
    elif pilihan == "2":
        cek_nilai_manual()
    else:
        print("Pilihan tidak tersedia!")