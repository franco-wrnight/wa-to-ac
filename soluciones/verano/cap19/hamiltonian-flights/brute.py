# Fuerza bruta: prueba cada orden de las ciudades 2..n-1 y multiplica, por cada tramo, cuántos
# vuelos hay entre esas ciudades. Solo para n chico.
import sys
from itertools import permutations
from collections import Counter

d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
vuelos = Counter((d[2 + 2 * i], d[3 + 2 * i]) for i in range(m))
total = 0
for orden in permutations(range(2, n)):
    ruta = (1,) + orden + (n,)
    formas = 1
    for a, b in zip(ruta, ruta[1:]):
        formas *= vuelos[(a, b)]
    total += formas
print(total % (10**9 + 7))
