# Fuerza bruta: simula el tiempo paso a paso con conjuntos.
#   M_t = celdas donde puede haber un monstruo en el tiempo t (crece desde las M; pueden esperar)
#   P_t = celdas donde puedo estar en el tiempo t sin haber coincidido nunca con un monstruo
# P_{t+1} = vecinos de P_t que no son pared ni están en M_{t+1}. Escapo si P_t toca el borde.
# Reconstruye el camino hacia atrás por las capas. Solo para grillas chicas.
import sys

d = sys.stdin.read().split()
n, m = int(d[0]), int(d[1])
g = d[2:2 + n]
libre = {(i, j) for i in range(n) for j in range(m) if g[i][j] != "#"}
movs = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def vecinos(c):
    return {(c[0] + a, c[1] + b) for a, b in movs.values()} & libre


M = {(i, j) for i in range(n) for j in range(m) if g[i][j] == "M"}
P = {(i, j) for i in range(n) for j in range(m) if g[i][j] == "A"}
capas = [P]
for t in range(n * m + 1):
    borde = [c for c in P if c[0] in (0, n - 1) or c[1] in (0, m - 1)]
    if borde:
        camino = []
        c = min(borde)
        for k in range(t, 0, -1):
            for ch, (a, b) in movs.items():
                prev = (c[0] - a, c[1] - b)
                if prev in capas[k - 1]:
                    camino.append(ch)
                    c = prev
                    break
        print("YES")
        print(t)
        print("".join(reversed(camino)))
        sys.exit()
    M = M | {v for c in M for v in vecinos(c)}
    P = {v for c in P for v in vecinos(c)} - M
    capas.append(P)
print("NO")
