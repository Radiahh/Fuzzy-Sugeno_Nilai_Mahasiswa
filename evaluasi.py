import csv
from collections import Counter
import matplotlib.pyplot as plt

jumlah = Counter()

with open("hasil_klasifikasi.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        jumlah[row["Kategori"]] += 1

kategori = ["A", "B", "C", "D", "E"]
data = [jumlah[k] for k in kategori]

print("Distribusi Hasil Klasifikasi:")
for k in kategori:
    print(k, ":", jumlah[k])

print("Total data:", sum(data))

plt.bar(kategori, data)
plt.title("Distribusi Hasil Klasifikasi Sugeno")
plt.xlabel("Kategori Nilai")
plt.ylabel("Jumlah Data")
plt.savefig("grafik_distribusi.png")
plt.show()