# Fuerza bruta: para cada grupo recorre los hoteles desde el primero hasta encontrar uno con
# suficientes piezas libres, y le descuenta las piezas.
import sys

tok = list(map(int, sys.stdin.read().split()))
n, m = tok[0], tok[1]
h = tok[2:2 + n]
res = []
for r in tok[2 + n:2 + n + m]:
    i = next((i for i in range(n) if h[i] >= r), None)
    if i is None:
        res.append(0)
    else:
        h[i] -= r
        res.append(i + 1)
print(*res)
