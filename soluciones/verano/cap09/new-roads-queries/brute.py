# Fuerza bruta: para cada consulta, prueba los días 1, 2, ..., m; en cada uno hace un DFS
# con los caminos construidos hasta ese día y se detiene en el primero en que a llega a b.
import sys

tok = list(map(int, sys.stdin.read().split()))
n, m, q = tok[:3]
caminos = list(zip(tok[3:3 + 2 * m:2], tok[4:3 + 2 * m:2]))
cons = list(zip(tok[3 + 2 * m::2], tok[4 + 2 * m::2]))


def llega(a, b, d):
    ady = [[] for _ in range(n + 1)]
    for x, y in caminos[:d]:
        ady[x].append(y)
        ady[y].append(x)
    vis, pila = {a}, [a]
    while pila:
        u = pila.pop()
        for v in ady[u]:
            if v not in vis:
                vis.add(v)
                pila.append(v)
    return b in vis


for a, b in cons:
    print(next((d for d in range(1, m + 1) if llega(a, b, d)), -1))
