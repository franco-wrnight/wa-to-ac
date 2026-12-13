# Fuerza bruta: prueba todas las permutaciones de 1..n (solo n chico) y se queda con la primera
# que no tiene dos vecinos que difieren en 1.
import sys
from itertools import permutations

n = int(sys.stdin.read())
for p in permutations(range(1, n + 1)):
    if all(abs(p[i] - p[i + 1]) != 1 for i in range(n - 1)):
        print(*p)
        break
else:
    print("NO SOLUTION")
