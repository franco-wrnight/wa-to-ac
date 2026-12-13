# Fuerza bruta: después de cada semáforo, ordena todas las posiciones y mide todos los tramos.
import sys

x, n, *p = map(int, sys.stdin.read().split())
out = []
for i in range(1, n + 1):
    pts = sorted([0, x] + p[:i])
    out.append(max(b - a for a, b in zip(pts, pts[1:])))
print(*out)
