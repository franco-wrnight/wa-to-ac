# Fuerza bruta: prueba todos los órdenes de las tareas, simula el reloj y suma d - f. Solo n chico.
import sys
from itertools import permutations

n, *v = map(int, sys.stdin.read().split())
tareas = [(v[2 * i], v[2 * i + 1]) for i in range(n)]
mejor = None
for orden in permutations(tareas):
    t = tot = 0
    for a, d in orden:
        t += a
        tot += d - t
    mejor = tot if mejor is None else max(mejor, tot)
print(mejor)
