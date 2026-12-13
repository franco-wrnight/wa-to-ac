# Fuerza bruta: prueba TODAS las formas de ir poniendo los cubos en orden (sobre cualquier torre
# cuyo tope sea estrictamente mayor, o empezando una torre nueva) y se queda con la mínima
# cantidad de torres. Exponencial: solo para n chico.
import sys

n, *k = map(int, sys.stdin.read().split())
mejor = n


def poner(i, topes):
    global mejor
    if len(topes) >= mejor:
        return  # ya no puede mejorar
    if i == n:
        mejor = len(topes)
        return
    for t in range(len(topes)):
        if topes[t] > k[i]:
            viejo = topes[t]
            topes[t] = k[i]
            poner(i + 1, topes)
            topes[t] = viejo
    topes.append(k[i])
    poner(i + 1, topes)
    topes.pop()


poner(0, [])
print(mejor)
