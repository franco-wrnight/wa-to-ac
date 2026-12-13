# Fuerza bruta: prueba conjuntos de calles de tamaño 0, 1, 2, ... y devuelve el primero que,
# al cerrarlo, deja a 1 sin camino a n (BFS). Solo para m chico.
import sys
from itertools import combinations

d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
E = [(d[2 + 2 * i], d[3 + 2 * i]) for i in range(m)]


def conectados(cerradas):
    adj = {v: [] for v in range(1, n + 1)}
    for i, (a, b) in enumerate(E):
        if i not in cerradas:
            adj[a].append(b)
            adj[b].append(a)
    vis = {1}
    pila = [1]
    while pila:
        u = pila.pop()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                pila.append(v)
    return n in vis


for k in range(m + 1):
    hecho = None
    for comb in combinations(range(m), k):
        if not conectados(set(comb)):
            hecho = comb
            break
    if hecho is not None:
        print(k)
        for i in hecho:
            print(*E[i])
        break
