# Fuerza bruta: escribe la etiqueta del montón de cada gusano, uno por uno, y consulta directo.
import sys

d = list(map(int, sys.stdin.read().split()))
n = d[0]
a = d[1:1 + n]
m = d[1 + n]
monton = [0]  # monton[q] = montón del gusano q (1-indexado)
for i, ai in enumerate(a, 1):
    monton.extend([i] * ai)
print("\n".join(str(monton[q]) for q in d[2 + n:2 + n + m]))
