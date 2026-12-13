"""CSES 1715 — Creating Strings II: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap16/creating-strings-ii soluciones/verano/cap16/creating-strings-ii/brute.py \
        soluciones/verano/cap16/creating-strings-ii/gen.py
"""
import math
import random
import string
import sys
from collections import Counter

TITULO = "Creating Strings II"
URL = "https://cses.fi/problemset/task/1715"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6
MOD = 10**9 + 7


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert 1 <= len(lineas[0]) <= MAXN, f"largo {len(lineas[0])} fuera de [1, 10^6]"
    assert set(lineas[0]) <= set(string.ascii_lowercase), "solo se permiten letras a-z"


def respuesta(t):
    """Elegir posiciones letra por letra: producto de binomiales, exactos si el string es chico."""
    quedan, res = len(t), 1
    for k in Counter(t).values():
        if len(t) <= 3000:
            res *= math.comb(quedan, k)
        else:  # binomial módulo p con un producto directo (sin tablas de factoriales)
            num = den = 1
            for i in range(k):
                num = num * (quedan - i) % MOD
                den = den * (i + 1) % MOD
            res = res * num % MOD * pow(den, MOD - 2, MOD) % MOD
        quedan -= k
    return f"{res % MOD}\n"


def aleatorio(r):
    """Input al azar para el stress test (largo <= 8: la fuerza bruta enumera permutaciones)."""
    letras = string.ascii_lowercase[:r.choice([1, 2, 3, 26])]
    return "".join(r.choice(letras) for _ in range(r.randint(1, 8))) + "\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "aabac\n", "20\n")]

    def add(nombre, desc, t):
        c.append((nombre, desc, t + "\n", respuesta(t)))

    add("b1", "una sola letra", "z")
    add("b2", "todas iguales: una sola forma", "q" * 7)
    add("b3", "26 letras distintas: 26! módulo p", string.ascii_lowercase)
    add("b4", "largo 2000 con 2 letras: el número exacto es enorme", "ab" * 1000)
    for k in range(1, 4):
        add(f"r{k}", "chico al azar", "".join(r.choice("abcd") for _ in range(r.randint(3, 8))))
    add("g1", "largo 10^6 al azar con las 26 letras",
        "".join(r.choice(string.ascii_lowercase) for _ in range(MAXN)))
    add("g2", "largo 10^6 todo 'a': 1 forma", "a" * MAXN)
    t = list("ab" * (MAXN // 2 - 12) + string.ascii_lowercase[2:] * 1)
    t += ["z"] * (MAXN - len(t))
    r.shuffle(t)
    add("g3", "largo 10^6: medio millón de a y de b, y unas pocas otras letras", "".join(t))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
