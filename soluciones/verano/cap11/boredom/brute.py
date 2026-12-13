# Fuerza bruta: juega el juego tal cual. Desde la secuencia actual prueba elegir cada valor
# a_k posible: gana a_k puntos y se borran ese elemento y todos los iguales a a_k - 1 y a_k + 1.
# Se queda con el máximo (memoizando por la secuencia ordenada).
import sys
from functools import lru_cache

n, *a = map(int, sys.stdin.read().split())


@lru_cache(maxsize=None)
def mejor(sec):
    res = 0
    for x in set(sec):
        resto = list(sec)
        resto.remove(x)
        resto = tuple(y for y in resto if y != x - 1 and y != x + 1)
        res = max(res, x + mejor(resto))
    return res


print(mejor(tuple(sorted(a))))
