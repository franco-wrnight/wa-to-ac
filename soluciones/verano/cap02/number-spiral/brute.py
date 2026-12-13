# Fuerza bruta: recorre la espiral casilla por casilla (como en el dibujo del enunciado) hasta
# cubrir el cuadrado más grande que se consulta y responde mirando la grilla. Solo y, x chicos.
import sys

t, *v = map(int, sys.stdin.read().split())
qs = [(v[2 * i], v[2 * i + 1]) for i in range(t)]
K = max(max(q) for q in qs)
g = {}
num = 1
g[(1, 1)] = num
for k in range(2, K + 1):
    if k % 2 == 0:  # entra por arriba a la columna k, baja y después va a la izquierda por la fila k
        camino = [(y, k) for y in range(1, k + 1)] + [(k, x) for x in range(k - 1, 0, -1)]
    else:           # entra por la izquierda a la fila k, avanza y después sube por la columna k
        camino = [(k, x) for x in range(1, k + 1)] + [(y, k) for y in range(k - 1, 0, -1)]
    for celda in camino:
        num += 1
        g[celda] = num
print("\n".join(str(g[q]) for q in qs))
