# Fuerza bruta: BFS sobre los números (botón rojo ×2, botón azul -1). Nunca conviene pasar
# de 2·máx(n, m), y el número debe seguir siendo positivo.
from collections import deque

n, m = map(int, input().split())
tope = 2 * max(n, m) + 2
dist = {n: 0}
q = deque([n])
while q:
    u = q.popleft()
    for v in (2 * u, u - 1):
        if 1 <= v <= tope and v not in dist:
            dist[v] = dist[u] + 1
            q.append(v)
print(dist[m])
