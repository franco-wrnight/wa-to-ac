# Fuerza bruta: un BFS desde cada nodo y nos quedamos con la distancia más grande. O(n^2).
import sys
from collections import deque

datos = list(map(int, sys.stdin.read().split()))
n = datos[0]
g = [[] for _ in range(n + 1)]
for i in range(n - 1):
    a, b = datos[1 + 2 * i], datos[2 + 2 * i]
    g[a].append(b)
    g[b].append(a)
res = []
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
    res.append(max(d))
print(*res)
