# Fuerza bruta: dos usuarios son amigos si comparten algún grupo. Para cada usuario se hace
# un BFS desde él sobre esa relación (revisando todos los grupos) y se cuenta a quién llega.
import sys

tok = iter(map(int, sys.stdin.read().split()))
n, m = next(tok), next(tok)
grupos = []
for _ in range(m):
    k = next(tok)
    grupos.append([next(tok) for _ in range(k)])
de = [[] for _ in range(n + 1)]  # grupos de cada usuario
for g, miembros in enumerate(grupos):
    for x in miembros:
        de[x].append(g)
res = []
for s in range(1, n + 1):
    vis, cola = {s}, [s]
    for u in cola:
        for g in de[u]:
            for v in grupos[g]:
                if v not in vis:
                    vis.add(v)
                    cola.append(v)
    res.append(len(vis))
print(*res)
