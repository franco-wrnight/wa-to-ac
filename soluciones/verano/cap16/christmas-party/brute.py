# Fuerza bruta: probar todas las permutaciones y contar las que no dejan a nadie con su propio regalo.
import sys
from itertools import permutations

n = int(sys.stdin.read())
if n > 8:
    sys.exit("n demasiado grande para la fuerza bruta")
print(sum(all(p[i] != i for i in range(n)) for p in permutations(range(n))) % (10**9 + 7))
