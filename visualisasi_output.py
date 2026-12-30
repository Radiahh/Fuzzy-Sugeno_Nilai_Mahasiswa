import matplotlib.pyplot as plt
from fuzzy import trapezoid

def segitiga(x, a, b, c):
    if x <= a or x >= c:
        return 0
    elif x == b:
        return 1
    elif x < b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)

nilai = range(101)

output = {
    "E": lambda x: trapezoid(x, 0, 0, 25, 40),
    "D": lambda x: segitiga(x, 30, 45, 55),
    "C": lambda x: segitiga(x, 45, 57.5, 70),
    "B": lambda x: segitiga(x, 60, 75, 90),
    "A": lambda x: trapezoid(x, 80, 90, 100, 100)
}

for kategori, fungsi in output.items():
    derajat = [fungsi(x) for x in nilai]
    plt.plot(nilai, derajat, label=kategori)

plt.title("Membership Function Output Nilai")
plt.xlabel("Skor")
plt.ylabel("Derajat Keanggotaan")
plt.xlim(0, 100)
plt.ylim(0, 1.05)
plt.grid()
plt.legend()
plt.savefig("grafik_output.png")
plt.show()