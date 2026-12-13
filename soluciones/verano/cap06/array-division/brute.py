# Fuerza bruta: prueba todas las formas de elegir k-1 cortes entre los n-1 huecos.
import sys
from itertools import combinations

n, k, *x = map(int, sys.stdin.read().split())
mejor = None
for cortes in combinations(range(1, n), k - 1):
    bordes = [0, *cortes, n]
    peor = max(sum(x[bordes[i]:bordes[i + 1]]) for i in range(k))
    if mejor is None or peor < mejor:
        mejor = peor
print(mejor)
