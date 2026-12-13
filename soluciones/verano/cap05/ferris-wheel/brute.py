# Fuerza bruta: DP sobre subconjuntos de niños que faltan subir. El primero que falta va solo o
# con cualquier otro que quepa con él; se toma el mínimo. Sin ordenar ni codicia. Solo n chico.
import sys
from functools import lru_cache

n, x, *p = map(int, sys.stdin.read().split())


@lru_cache(maxsize=None)
def f(mask):
    if mask == 0:
        return 0
    i = (mask & -mask).bit_length() - 1
    resto = mask ^ (1 << i)
    mejor = 1 + f(resto)
    for j in range(n):
        if resto >> j & 1 and p[i] + p[j] <= x:
            mejor = min(mejor, 1 + f(resto ^ (1 << j)))
    return mejor


print(f((1 << n) - 1))
