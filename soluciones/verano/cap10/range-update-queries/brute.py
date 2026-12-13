# Fuerza bruta: simula el arreglo tal cual (cada actualización recorre el rango).
import sys

tok = iter(sys.stdin.read().split())
n, q = int(next(tok)), int(next(tok))
x = [0] + [int(next(tok)) for _ in range(n)]
out = []
for _ in range(q):
    if next(tok) == "1":
        a, b, u = int(next(tok)), int(next(tok)), int(next(tok))
        for i in range(a, b + 1):
            x[i] += u
    else:
        out.append(x[int(next(tok))])
print("\n".join(map(str, out)))
