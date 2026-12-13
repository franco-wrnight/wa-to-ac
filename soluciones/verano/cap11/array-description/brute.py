# Fuerza bruta: enumera todos los arreglos de largo n con valores en [1, m] y cuenta los que
# respetan los valores conocidos y tienen vecinos que difieren en a lo más 1.
import sys
from itertools import product

n, m, *x = map(int, sys.stdin.read().split())
total = 0
for arr in product(range(1, m + 1), repeat=n):
    if all(x[i] in (0, arr[i]) for i in range(n)) and all(abs(arr[i] - arr[i - 1]) <= 1 for i in range(1, n)):
        total += 1
print(total % (10**9 + 7))
