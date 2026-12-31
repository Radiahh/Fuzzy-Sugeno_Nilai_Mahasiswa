"""Grafik output singleton Sugeno orde nol (Gambar 3). Konstanta diambil dari inference.py."""
import matplotlib.pyplot as plt
from inference import output

plt.figure(figsize=(9, 5))
for i, k in enumerate("EDCBA"):
    plt.vlines(output[k], 0, 1, colors=f"C{i}", lw=3, label=f"{k} (z={output[k]})")
plt.xlim(0, 100)
plt.ylim(0, 1.15)
plt.grid()
plt.legend(loc="upper left")
plt.title("Output Singleton Sugeno Orde Nol")
plt.xlabel("Skor")
plt.ylabel("Derajat")
plt.tight_layout()
plt.savefig("grafik_singleton.png", dpi=200)
plt.show()
