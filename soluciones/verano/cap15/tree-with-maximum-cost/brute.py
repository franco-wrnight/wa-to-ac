# Fuerza bruta: probar cada nodo como v, BFS para las distancias y sumar dist·a_i. O(n^2).
import sys
from collections import deque

datos = list(map(int, sys.stdin.read().split()))
n = datos[0]
a = [0] + datos[1:n + 1]
g = [[] for _ in range(n + 1)]
for i in range(n - 1):
    u, v = datos[n + 1 + 2 * i], datos[n + 2 + 2 * i]
    g[u].append(v)
    g[v].append(u)
mejor = 0
for s in range(1, n + 1):
    d = [-1] * (n + 1)
    d[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        for w in g[v]:
            if d[w] < 0:
                d[w] = d[v] + 1
                q.append(w)
    mejor = max(mejor, sum(d[i] * a[i] for i in range(1, n + 1)))
print(mejor)
