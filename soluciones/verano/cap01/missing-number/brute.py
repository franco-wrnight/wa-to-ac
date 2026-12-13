# Fuerza bruta: marca los vistos y recorre 1..n (sin fórmulas, sin overflow).
import sys

n, *xs = map(int, sys.stdin.read().split())
vistos = set(xs)
print(*[v for v in range(1, n + 1) if v not in vistos])
