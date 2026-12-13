# Fuerza bruta: mientras exista un camino cuya eliminación no desconecte a sus dos ciudades
# (se prueba con un DFS sin ese camino), se cierra. Al final queda un bosque; se conecta la
# primera ciudad de la primera componente con la de cada una de las otras, un cierre por día.
import sys

n, *xs = map(int, sys.stdin.read().split())
aristas = list(zip(xs[0::2], xs[1::2]))


def alcanzables(desde, aristas):
    ady = {}
    for a, b in aristas:
        ady.setdefault(a, []).append(b)
        ady.setdefault(b, []).append(a)
    vis, pila = {desde}, [desde]
    while pila:
        u = pila.pop()
        for y in ady.get(u, []):
            if y not in vis:
                vis.add(y)
                pila.append(y)
    return vis


cerradas = []
i = 0
while i < len(aristas):
    a, b = aristas[i]
    resto = aristas[:i] + aristas[i + 1:]
    if b in alcanzables(a, resto):
        cerradas.append((a, b))
        aristas = resto
    else:
        i += 1
reps, vistos = [], set()
for v in range(1, n + 1):
    if v not in vistos:
        reps.append(v)
        vistos |= alcanzables(v, aristas)
assert len(reps) - 1 == len(cerradas)
print(len(cerradas))
for (a, b), v in zip(cerradas, reps[1:]):
    print(a, b, reps[0], v)
