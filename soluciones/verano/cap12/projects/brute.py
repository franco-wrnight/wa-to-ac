# Fuerza bruta: prueba los 2^n subconjuntos, se queda con los que no comparten ningún día
# (intervalos cerrados [a, b]) y maximiza la suma. Solo para n chico.
import sys

d = list(map(int, sys.stdin.read().split()))
n = d[0]
p = [tuple(d[1 + 3 * i: 4 + 3 * i]) for i in range(n)]
mejor = 0
for mask in range(1 << n):
    el = [p[i] for i in range(n) if mask >> i & 1]
    ok = all(x[1] < y[0] or y[1] < x[0] for i, x in enumerate(el) for y in el[i + 1:])
    if ok:
        mejor = max(mejor, sum(x[2] for x in el))
print(mejor)
