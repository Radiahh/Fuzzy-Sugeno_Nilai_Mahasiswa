# Fungsi keanggotaan trapesium
def trapezoid(x, a, b, c, d):
    if x < a or x > d:
        return 0.0

    if a == b and x == a:
        return 1.0

    if c == d and x == d:
        return 1.0

    if b <= x <= c:
        return 1.0

    if a < x < b:
        return (x - a) / (b - a)

    if c < x < d:
        return (d - x) / (d - c)

    return 0.0


# Himpunan fuzzy untuk nilai
def membership_nilai(x):
    return {
        "SR": trapezoid(x, 0, 0, 20, 35),
        "R": trapezoid(x, 20, 35, 45, 50),
        "S": trapezoid(x, 40, 50, 60, 75),
        "T": trapezoid(x, 60, 70, 80, 90),
        "ST": trapezoid(x, 75, 90, 100, 100)
    }