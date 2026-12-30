import matplotlib.pyplot as plt
from fuzzy import membership_nilai

nilai = list(range(101))

himpunan = {
    "SR": [],
    "R": [],
    "S": [],
    "T": [],
    "ST": []
}

for x in nilai:
    hasil = membership_nilai(x)

    for kategori in himpunan:
        himpunan[kategori].append(hasil[kategori])

for kategori, derajat in himpunan.items():
    plt.plot(nilai, derajat, label=kategori)

plt.title("Membership Function Nilai UTS dan UAS")
plt.xlabel("Nilai")
plt.ylabel("Derajat Keanggotaan")
plt.xlim(0, 100)
plt.ylim(0, 1.05)
plt.grid()
plt.legend()
plt.show()