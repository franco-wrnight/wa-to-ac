# Fuerza bruta: para cada vuelo (y para "no usar el cupón"), arma el grafo con ese vuelo a mitad
# de precio y calcula el camino mínimo de 1 a n con Floyd–Warshall; se queda con el mínimo.
# Con precios >= 0, usar el vuelo rebajado más de una vez nunca abarata nada. Solo para n chico.
import sys

d = list(map(int, sys.stdin.read().split()))
n, m = d[0], d[1]
E = [tuple(d[2 + 3 * i: 5 + 3 * i]) for i in range(m)]
INF = float("inf")
mejor = INF
for rebajado in range(-1, m):
    D = [[0 if i == j else INF for j in range(n + 1)] for i in range(n + 1)]
    for i, (a, b, c) in enumerate(E):
        D[a][b] = min(D[a][b], c // 2 if i == rebajado else c)
    for k in range(1, n + 1):
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
    mejor = min(mejor, D[1][n])
print(mejor)
