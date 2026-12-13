# Fuerza bruta: prueba todas las secuencias de nodos distintos (todos los ciclos simples, también
# lazos de un nodo) y busca una de suma negativa. Si hay un ciclo negativo, hay uno simple.
# Solo para n chico.
import sys
from itertools import permutations

d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
w = {}
for i in range(m):
    a, b, c = d[2 + 3 * i: 5 + 3 * i]
    w[(a, b)] = min(w.get((a, b), c), c)
for k in range(1, n + 1):
    for p in permutations(range(1, n + 1), k):
        ar = [(p[i], p[(i + 1) % k]) for i in range(k)]
        if all(e in w for e in ar) and sum(w[e] for e in ar) < 0:
            print("YES")
            print(*p, p[0])
            sys.exit()
print("NO")
