# Fuerza bruta: después de agregar cada punto, revisa todas las parejas (|dx| + |dy|).
import sys

d = list(map(int, sys.stdin.read().split()))
n = d[0]
P = []
mejor = 0
res = []
for i in range(n):
    x, y = d[1 + 2 * i], d[2 + 2 * i]
    for a, b in P:  # solo cambian las parejas con el punto nuevo
        mejor = max(mejor, abs(a - x) + abs(b - y))
    P.append((x, y))
    res.append(mejor)
print("\n".join(map(str, res)))
