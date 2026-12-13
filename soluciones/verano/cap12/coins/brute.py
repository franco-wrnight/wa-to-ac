# Fuerza bruta: recorre los 2^N resultados posibles (cara/sello de cada moneda) y suma, con
# fracciones exactas, la probabilidad de los que tienen más caras que sellos. Solo para N chico.
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

d = sys.stdin.read().split()
n = int(d[0])
p = [Fraction(x) for x in d[1:]]
tot = Fraction(0)
for mask in range(1 << n):
    if 2 * bin(mask).count("1") > n:
        pr = Fraction(1)
        for i in range(n):
            pr *= p[i] if mask >> i & 1 else 1 - p[i]
        tot += pr
getcontext().prec = 40
print(f"{Decimal(tot.numerator) / Decimal(tot.denominator):.25f}")
