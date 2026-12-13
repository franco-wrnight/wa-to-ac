# Fuerza bruta: recursión que prueba, desde cada posición, cada palabra del diccionario
# (con memo por posición para que no explote en inputs chicos). Sin trie.
import sys
from functools import lru_cache

datos = sys.stdin.read().split()
s, k, palabras = datos[0], int(datos[1]), datos[2:]
MOD = 10**9 + 7
sys.setrecursionlimit(10000)


@lru_cache(maxsize=None)
def formas(i):
    if i == len(s):
        return 1
    return sum(formas(i + len(w)) for w in palabras if s.startswith(w, i)) % MOD


print(formas(0))
