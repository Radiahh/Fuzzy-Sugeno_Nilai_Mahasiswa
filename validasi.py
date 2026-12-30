
from inference import inference

pelanggaran_uts = []
pelanggaran_uas = []

for uts in range(100):
    for uas in range(101):
        skor1 = inference(uts, uas)
        skor2 = inference(uts + 1, uas)

        if skor2 < skor1 - 0.000001:
            pelanggaran_uts.append(
                (uts, uas, round(skor1, 2), round(skor2, 2))
            )

for uts in range(101):
    for uas in range(100):
        skor1 = inference(uts, uas)
        skor2 = inference(uts, uas + 1)

        if skor2 < skor1 - 0.000001:
            pelanggaran_uas.append(
                (uts, uas, round(skor1, 2), round(skor2, 2))
            )

print("Pelanggaran UTS:", len(pelanggaran_uts))
print("Pelanggaran UAS:", len(pelanggaran_uas))
print("Contoh UTS:", pelanggaran_uts[:10])
print("Contoh UAS:", pelanggaran_uas[:10])
