# Fuerza bruta: para cada nodo, juntar todos los nodos de su subárbol y meter sus colores en un set.
import sys

datos = list(map(int, sys.stdin.read().split()))
n = datos[0]
col = [0] + datos[1:n + 1]
g = [[] for _ in range(n + 1)]
for i in range(n - 1):
    u, v = datos[n + 1 + 2 * i], datos[n + 2 + 2 * i]
    g[u].append(v)
    g[v].append(u)
par = [0] * (n + 1)
par[1] = -1
pila = [1]
while pila:
    v = pila.pop()
    for w in g[v]:
        if w != par[v]:
            par[w] = v
            pila.append(w)
res = []
for s in range(1, n + 1):
    colores, pila = set(), [s]
    while pila:
        v = pila.pop()
        colores.add(col[v])
        pila.extend(w for w in g[v] if w != par[v])
    res.append(len(colores))
print(*res)
