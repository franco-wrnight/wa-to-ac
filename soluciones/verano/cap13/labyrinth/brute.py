# Fuerza bruta: distancia desde A relajando la grilla entera una y otra vez (dist[v] = mín de
# los vecinos + 1) hasta que nada cambie; después camina hacia atrás desde B por vecinos con
# distancia uno menor. Solo para grillas chicas.
import sys

d = sys.stdin.read().split()
n, m = int(d[0]), int(d[1])
g = d[2:2 + n]
INF = float("inf")
dist = [[INF] * m for _ in range(n)]
for i in range(n):
    for j in range(m):
        if g[i][j] == "A":
            dist[i][j] = 0
            a = (i, j)
        if g[i][j] == "B":
            b = (i, j)
movs = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
cambio = True
while cambio:
    cambio = False
    for i in range(n):
        for j in range(m):
            if g[i][j] == "#":
                continue
            for di, dj in movs.values():
                x, y = i + di, j + dj
                if 0 <= x < n and 0 <= y < m and dist[x][y] + 1 < dist[i][j]:
                    dist[i][j] = dist[x][y] + 1
                    cambio = True
if dist[b[0]][b[1]] == INF:
    print("NO")
else:
    camino = []
    x, y = b
    while (x, y) != a:
        for c, (di, dj) in movs.items():
            px, py = x - di, y - dj
            if 0 <= px < n and 0 <= py < m and dist[px][py] == dist[x][y] - 1:
                camino.append(c)
                x, y = px, py
                break
    print("YES")
    print(len(camino))
    print("".join(reversed(camino)))
