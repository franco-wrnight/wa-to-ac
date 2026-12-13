# Fuerza bruta: todas las n! permutaciones por posición (con repetidos), a un set, y se ordenan.
import sys
from itertools import permutations

s = sys.stdin.read().strip()
todas = sorted({"".join(p) for p in permutations(s)})
print(len(todas))
print("\n".join(todas))
