# Fuerza bruta: BFS sobre todos los estados (en qué torre está cada disco) desde "todo en 1" hasta
# "todo en 3", y reconstruye el camino. La solución óptima de Hanoi es única, así que el BFS la
# encuentra tal cual. 3^n estados: solo n chico.
import sys
from collections import deque

n = int(sys.stdin.read())
ini, fin = (1,) * n, (3,) * n  # estado[i] = torre del disco i (0 = el más chico)
padre = {ini: None}
cola = deque([ini])
while cola:
    e = cola.popleft()
    if e == fin:
        break
    for a in (1, 2, 3):
        discos_a = [i for i in range(n) if e[i] == a]
        if not discos_a:
            continue
        d = discos_a[0]  # el de más arriba es el más chico
        for b in (1, 2, 3):
            if b != a and all(e[i] != b for i in range(d)):  # en b no hay uno más chico
                f = e[:d] + (b,) + e[d + 1:]
                if f not in padre:
                    padre[f] = (e, a, b)
                    cola.append(f)
movs = []
e = fin
while padre[e] is not None:
    e, a, b = padre[e]
    movs.append(f"{a} {b}")
movs.reverse()
print(len(movs))
print("\n".join(movs))
