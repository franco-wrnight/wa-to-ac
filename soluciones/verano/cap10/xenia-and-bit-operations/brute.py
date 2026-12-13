# Fuerza bruta: después de cada cambio recalcula todo como dice el enunciado: OR de pares
# vecinos, luego XOR, luego OR, ... hasta que queda un solo número.
import sys

tok = list(map(int, sys.stdin.read().split()))
n, m = tok[0], tok[1]
a = tok[2:2 + (1 << n)]
qs = tok[2 + (1 << n):]
out = []
for i in range(m):
    p, b = qs[2 * i], qs[2 * i + 1]
    a[p - 1] = b
    v, usar_or = a, True
    while len(v) > 1:
        v = [(v[j] | v[j + 1]) if usar_or else (v[j] ^ v[j + 1]) for j in range(0, len(v), 2)]
        usar_or = not usar_or
    out.append(v[0])
print("\n".join(map(str, out)))
