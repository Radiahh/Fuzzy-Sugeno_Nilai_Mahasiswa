from fuzzy import membership_nilai
from rules import rules

# Output Sugeno orde nol
output = {
    "A": 92.5,
    "B": 75,
    "C": 57.5,
    "D": 45,
    "E": 20
}


def inference(uts, uas, kuis1, kuis2):

    mu_uts = membership_nilai(uts)
    mu_uas = membership_nilai(uas)
    mu_kuis1 = membership_nilai(kuis1)
    mu_kuis2 = membership_nilai(kuis2)

    numerator = 0
    denominator = 0

    for h1 in mu_uts:
        for h2 in mu_uas:
            for h3 in mu_kuis1:
                for h4 in mu_kuis2:

                    alpha = (
                        mu_uts[h1] *
                        mu_uas[h2] *
                        mu_kuis1[h3] *
                        mu_kuis2[h4]
                    )

                    if alpha == 0:
                        continue

                    kategori = rules[(h1, h2, h3, h4)]

                    z = output[kategori]

                    numerator += alpha * z
                    denominator += alpha

    if denominator == 0:
        return 0

    return numerator / denominator