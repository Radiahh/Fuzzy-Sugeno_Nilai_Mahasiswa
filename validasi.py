
from inference import inference

pelanggaran_uts = []
pelanggaran_uas = []
pelanggaran_kuis1 = []
pelanggaran_kuis2 = []

# Validasi kenaikan nilai UTS
for uts in range(100):
    for uas in range(0, 101, 10):
        for kuis1 in range(0, 101, 10):
            for kuis2 in range(0, 101, 10):
                skor1 = inference(uts, uas, kuis1, kuis2)
                skor2 = inference(uts + 1, uas, kuis1, kuis2)

                if skor2 < skor1 - 0.000001:
                    pelanggaran_uts.append(
                        (uts, uas, kuis1, kuis2,
                         round(skor1, 2), round(skor2, 2))
                    )

# Validasi kenaikan nilai UAS
for uts in range(0, 101, 10):
    for uas in range(100):
        for kuis1 in range(0, 101, 10):
            for kuis2 in range(0, 101, 10):
                skor1 = inference(uts, uas, kuis1, kuis2)
                skor2 = inference(uts, uas + 1, kuis1, kuis2)

                if skor2 < skor1 - 0.000001:
                    pelanggaran_uas.append(
                        (uts, uas, kuis1, kuis2,
                         round(skor1, 2), round(skor2, 2))
                    )

# Validasi kenaikan nilai Kuis 1
for uts in range(0, 101, 10):
    for uas in range(0, 101, 10):
        for kuis1 in range(100):
            for kuis2 in range(0, 101, 10):
                skor1 = inference(uts, uas, kuis1, kuis2)
                skor2 = inference(uts, uas, kuis1 + 1, kuis2)

                if skor2 < skor1 - 0.000001:
                    pelanggaran_kuis1.append(
                        (uts, uas, kuis1, kuis2,
                         round(skor1, 2), round(skor2, 2))
                    )

# Validasi kenaikan nilai Kuis 2
for uts in range(0, 101, 10):
    for uas in range(0, 101, 10):
        for kuis1 in range(0, 101, 10):
            for kuis2 in range(100):
                skor1 = inference(uts, uas, kuis1, kuis2)
                skor2 = inference(uts, uas, kuis1, kuis2 + 1)

                if skor2 < skor1 - 0.000001:
                    pelanggaran_kuis2.append(
                        (uts, uas, kuis1, kuis2,
                         round(skor1, 2), round(skor2, 2))
                    )

print("=== HASIL VALIDASI MONOTONISITAS SUGENO ===")
print("Pelanggaran UTS  :", len(pelanggaran_uts))
print("Pelanggaran UAS  :", len(pelanggaran_uas))
print("Pelanggaran Kuis1:", len(pelanggaran_kuis1))
print("Pelanggaran Kuis2:", len(pelanggaran_kuis2))

print("\nContoh pelanggaran UTS  :", pelanggaran_uts[:5])
print("Contoh pelanggaran UAS  :", pelanggaran_uas[:5])
print("Contoh pelanggaran Kuis1:", pelanggaran_kuis1[:5])
print("Contoh pelanggaran Kuis2:", pelanggaran_kuis2[:5])
