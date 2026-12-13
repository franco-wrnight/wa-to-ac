# Fuerza bruta: prueba todo rectángulo (esquinas r1 <= r2, c1 <= c2) y revisa celda por celda
# que no tenga árboles. Solo para grillas chicas.
import sys

d = sys.stdin.read().split()
n, m = int(d[0]), int(d[1])
g = d[2:2 + n]
mejor = 0
for r1 in range(n):
    for r2 in range(r1, n):
        for c1 in range(m):
            for c2 in range(c1, m):
                if all(g[i][j] == "." for i in range(r1, r2 + 1) for j in range(c1, c2 + 1)):
                    mejor = max(mejor, (r2 - r1 + 1) * (c2 - c1 + 1))
print(mejor)
