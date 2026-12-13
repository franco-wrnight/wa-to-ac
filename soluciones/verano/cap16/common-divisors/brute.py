# Fuerza bruta: el gcd de cada par. O(n^2).
import sys
from math import gcd

n, *x = map(int, sys.stdin.read().split())
print(max(gcd(x[i], x[j]) for i in range(n) for j in range(i + 1, n)))
