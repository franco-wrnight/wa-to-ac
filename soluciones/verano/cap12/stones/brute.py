# Fuerza bruta: minimax recursivo directo sobre el juego (gano si alguna jugada deja al rival
# en una posición perdedora), con memo para que termine. Solo para K chico.
import sys
from functools import lru_cache

d = list(map(int, sys.stdin.read().split()))
n, k, a = d[0], d[1], d[2:]
sys.setrecursionlimit(10000)


@lru_cache(maxsize=None)
def gana(piedras):
    return any(not gana(piedras - x) for x in a if x <= piedras)


print("First" if gana(k) else "Second")
