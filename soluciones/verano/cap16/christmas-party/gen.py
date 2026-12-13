"""CSES 1717 — Christmas Party: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap16/christmas-party soluciones/verano/cap16/christmas-party/brute.py \
        soluciones/verano/cap16/christmas-party/gen.py
"""
import random
import sys

TITULO = "Christmas Party"
URL = "https://cses.fi/problemset/task/1717"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6
MOD = 10**9 + 7


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    x = lineas[0]
    assert x.isdigit() and str(int(x)) == x, f"línea mal escrita: {x[:40]!r}"
    assert 1 <= int(x) <= MAXN, f"n = {x} fuera de [1, 10^6]"


def respuesta(n):
    """Otra fórmula que la de ref (inclusión-exclusión): D_n = sum_k (-1)^k · n!/k!.
    n!/k! = (k+1)(k+2)···n, que se arma de k = n hacia abajo."""
    res, prod = 0, 1
    for k in range(n, -1, -1):
        res += -prod if k % 2 else prod
        prod = prod * k % MOD
    return f"{res % MOD}\n"


def aleatorio(r):
    """Input al azar para el stress test (n <= 8: la fuerza bruta enumera permutaciones)."""
    return f"{r.randint(1, 8)}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4\n", "9\n")]

    def add(nombre, desc, n):
        c.append((nombre, desc, f"{n}\n", respuesta(n)))

    add("b1", "n = 1: nadie puede regalar, 0 formas", 1)
    add("b2", "n = 2: una sola forma (intercambiar)", 2)
    add("b3", "n = 3", 3)
    add("b4", "n = 13: D_13 ya no cabe en int", 13)
    add("b5", "n = 21: D_21 ya no cabe en 64 bits", 21)
    add("r1", "n mediano al azar", r.randint(100, 1000))
    add("r2", "n mediano al azar", r.randint(1000, 100000))
    add("g1", "n = 10^6 (el máximo)", MAXN)
    add("g2", "n = 10^6 - 1 (impar)", MAXN - 1)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
