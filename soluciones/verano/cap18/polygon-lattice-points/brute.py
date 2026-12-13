# Fuerza bruta: recorre cada punto entero del rectángulo que encierra al polígono y lo clasifica:
# en el borde si está sobre algún lado (colineal y dentro del segmento), adentro si un rayo
# horizontal hacia la derecha cruza el borde un número impar de veces. Solo coordenadas chicas.
import sys

d = list(map(int, sys.stdin.read().split()))
n = d[0]
P = [(d[1 + 2 * i], d[2 + 2 * i]) for i in range(n)]
lados = [(P[i], P[(i + 1) % n]) for i in range(n)]


def en_lado(px, py, a, b):
    (ax, ay), (bx, by) = a, b
    if (bx - ax) * (py - ay) - (by - ay) * (px - ax) != 0:
        return False
    return min(ax, bx) <= px <= max(ax, bx) and min(ay, by) <= py <= max(ay, by)


def adentro(px, py):
    cruces = 0
    for (ax, ay), (bx, by) in lados:
        if (ay > py) != (by > py):  # el lado cruza la recta y = py (regla semiabierta)
            # x del cruce > px  <=>  comparación exacta con fracciones
            # x = ax + (py - ay) * (bx - ax) / (by - ay)
            num = (py - ay) * (bx - ax) + (ax - px) * (by - ay)
            if (num > 0) == (by - ay > 0):
                cruces += 1
    return cruces % 2 == 1


xs = [p[0] for p in P]
ys = [p[1] for p in P]
dentro = borde = 0
for px in range(min(xs), max(xs) + 1):
    for py in range(min(ys), max(ys) + 1):
        if any(en_lado(px, py, a, b) for a, b in lados):
            borde += 1
        elif adentro(px, py):
            dentro += 1
print(dentro, borde)
