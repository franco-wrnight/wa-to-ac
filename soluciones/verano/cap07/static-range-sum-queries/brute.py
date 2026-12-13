# Fuerza bruta: para cada consulta suma el rango elemento por elemento.
import sys

d = list(map(int, sys.stdin.read().split()))
n, q = d[0], d[1]
x = d[2:2 + n]
qs = d[2 + n:]
out = []
for i in range(q):
    a, b = qs[2 * i], qs[2 * i + 1]
    s = 0
    for j in range(a - 1, b):
        s += x[j]
    out.append(s)
print("\n".join(map(str, out)))
