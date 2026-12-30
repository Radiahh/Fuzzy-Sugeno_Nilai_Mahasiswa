import csv

with open("dataset_nilai.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["UTS", "UAS", "Kuis1", "Kuis2"])

    for nilai in range(101):
        writer.writerow([nilai, nilai, nilai, nilai])

print("Dataset berhasil dibuat: 101 data")