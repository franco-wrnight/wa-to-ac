# Fuerza bruta: Bellman–Ford (n rondas relajando todas las aristas en ambos sentidos) y después
# reconstruye desde n buscando un vecino u con dist[u] + w = dist[v]. Solo para grafos chicos.
import sys

d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
E = [tuple(d[2 + 3 * i: 5 + 3 * i]) for i in range(m)]
E += [(b, a, w) for a, b, w in E]
INF = float("inf")
dist = [INF] * (n + 1)
dist[1] = 0
for _ in range(n):
    for a, b, w in E:
        if dist[a] + w < dist[b]:
            dist[b] = dist[a] + w
if dist[n] == INF:
    print(-1)
else:
    camino = [n]
    while camino[-1] != 1:
        v = camino[-1]
        camino.append(next(a for a, b, w in E if b == v and a != v and dist[a] + w == dist[v]))
    print(*reversed(camino))
