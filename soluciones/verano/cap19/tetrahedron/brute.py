# Fuerza bruta: enumera todas las secuencias de n pasos (3 opciones cada vez) desde D y cuenta
# las que terminan en D. Solo para n chico (3^n).
import sys
from itertools import product

n = int(sys.stdin.read())
total = 0
for pasos in product(range(3), repeat=n):
    v = 3  # D
    for p in pasos:
        otros = [w for w in range(4) if w != v]
        v = otros[p]
    total += v == 3
print(total % (10**9 + 7))
