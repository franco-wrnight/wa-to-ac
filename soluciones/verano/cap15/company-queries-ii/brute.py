# Fuerza bruta: junta todos los jefes de a (incluido a) y sube desde b hasta encontrar uno de ellos.
import sys

datos = list(map(int, sys.stdin.read().split()))
n, q = datos[0], datos[1]
jefe = [0, 0] + datos[2:n + 1]
pos = n + 1
out = []
for _ in range(q):
    a, b = datos[pos], datos[pos + 1]
    pos += 2
    arriba = set()
    while a:
        arriba.add(a)
        a = jefe[a]
    while b not in arriba:
        b = jefe[b]
    out.append(b)
print("\n".join(map(str, out)))
