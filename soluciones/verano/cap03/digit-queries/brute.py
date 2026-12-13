# Fuerza bruta: escribe 123456789101112... hasta pasar la posición más grande consultada y mira.
import sys

q, *ks = map(int, sys.stdin.read().split())
partes, largo, i = [], 0, 0
while largo < max(ks):
    i += 1
    partes.append(str(i))
    largo += len(partes[-1])
s = "".join(partes)
print("\n".join(s[k - 1] for k in ks))
