# Fuerza bruta: todas las permutaciones en un set; contar las distintas. Solo para largo <= 8.
import sys
from itertools import permutations

t = sys.stdin.read().strip()
print(len(set(permutations(t))) % (10**9 + 7))
