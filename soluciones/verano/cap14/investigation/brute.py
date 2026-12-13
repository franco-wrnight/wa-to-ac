# Fuerza bruta: DFS por todas las rutas de 1 a n que no repiten ciudad (con precios >= 1, una
# ruta de precio mínimo nunca repite ciudad), eligiendo vuelo por vuelo (los vuelos repetidos
# cuentan como rutas distintas). De las de precio mínimo saca cantidad, mín y máx de vuelos.
# Solo para grafos chicos.
import sys

d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
adj = [[] for _ in range(n + 1)]
for i in range(m):
    a, b, c = d[2 + 3 * i: 5 + 3 * i]
    adj[a].append((b, c))
rutas = []  # (precio, vuelos)


def dfs(u, vis, precio, vuelos):
    if u == n:
        rutas.append((precio, vuelos))
        return
    for v, c in adj[u]:
        if v not in vis:
            vis.add(v)
            dfs(v, vis, precio + c, vuelos + 1)
            vis.remove(v)


dfs(1, {1}, 0, 0)
p = min(r[0] for r in rutas)
mejores = [r[1] for r in rutas if r[0] == p]
print(p, len(mejores) % (10**9 + 7), min(mejores), max(mejores))
