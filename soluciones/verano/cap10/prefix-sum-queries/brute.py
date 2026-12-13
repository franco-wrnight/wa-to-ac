# Fuerza bruta: para cada consulta recorre el subarreglo acumulando la suma y se queda con
# la mayor suma de prefijo (el prefijo vacío vale 0).
import sys

tok = iter(sys.stdin.read().split())
n, q = int(next(tok)), int(next(tok))
x = [0] + [int(next(tok)) for _ in range(n)]
out = []
for _ in range(q):
    t, a, b = next(tok), int(next(tok)), int(next(tok))
    if t == "1":
        x[a] = b
    else:
        s = mejor = 0
        for i in range(a, b + 1):
            s += x[i]
            mejor = max(mejor, s)
        out.append(mejor)
print("\n".join(map(str, out)))
