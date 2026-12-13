# Fuerza bruta: DFS que recorre todos los caminos que salen de 1 (no hay ciclos, así que
# termina) y se queda con el más largo que llega a n. Solo para grafos chicos.
import sys

d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
adj = [[] for _ in range(n + 1)]
for i in range(m):
    adj[d[2 + 2 * i]].append(d[3 + 2 * i])
mejor = None


def dfs(camino):
    global mejor
    u = camino[-1]
    if u == n and (mejor is None or len(camino) > len(mejor)):
        mejor = list(camino)
    for v in adj[u]:
        camino.append(v)
        dfs(camino)
        camino.pop()


dfs([1])
if mejor is None:
    print("IMPOSSIBLE")
else:
    print(len(mejor))
    print(*mejor)
