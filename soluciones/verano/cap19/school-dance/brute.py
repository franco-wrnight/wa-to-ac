# Fuerza bruta: prueba subconjuntos de parejas de mayor a menor tamaño y devuelve el primero en
# que ningún niño ni niña se repite. Solo para k chico.
import sys
from itertools import combinations

d = list(map(int, sys.stdin.read().split()))
n, m, k = d[0], d[1], d[2]
P = [(d[3 + 2 * i], d[4 + 2 * i]) for i in range(k)]
for t in range(min(n, m, k), -1, -1):
    sol = next((c for c in combinations(P, t)
                if len({a for a, _ in c}) == t and len({b for _, b in c}) == t), None)
    if sol is not None:
        print(t)
        for a, b in sol:
            print(a, b)
        break
