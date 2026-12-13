# Fuerza bruta: prueba todas las secuencias de ciudades distintas (de largo >= 3, en todos los
# órdenes) y se queda con la primera donde cada par consecutivo y el último con el primero
# están unidos por un camino. Solo para n chico.
import sys
from itertools import permutations

d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
E = {(d[2 + 2 * i], d[3 + 2 * i]) for i in range(m)}
E |= {(b, a) for a, b in E}
for k in range(3, n + 1):
    for p in permutations(range(1, n + 1), k):
        if all((p[i], p[(i + 1) % k]) in E for i in range(k)):
            print(k + 1)
            print(*p, p[0])
            sys.exit()
print("IMPOSSIBLE")
