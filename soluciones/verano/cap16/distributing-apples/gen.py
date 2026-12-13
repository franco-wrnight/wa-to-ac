"""CSES 1716 — Distributing Apples: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap16/distributing-apples soluciones/verano/cap16/distributing-apples/brute.py \
        soluciones/verano/cap16/distributing-apples/gen.py
"""
import math
import random
import sys

TITULO = "Distributing Apples"
URL = "https://cses.fi/problemset/task/1716"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6
MOD = 10**9 + 7


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    nm = _enteros(lineas[0])
    assert len(nm) == 2, "se esperan dos enteros n y m"
    assert all(1 <= x <= MAXN for x in nm), "n o m fuera de [1, 10^6]"


def respuesta(n, m):
    """Coeficiente binomial exacto (enteros de Python) y recién al final el módulo."""
    return f"{math.comb(n + m - 1, m) % MOD}\n"


def aleatorio(r):
    """Input al azar para el stress test (chico: la fuerza bruta es una DP O(n·m))."""
    return f"{r.randint(1, r.choice([3, 10, 60]))} {r.randint(1, r.choice([3, 10, 60]))}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3 2\n", "6\n")]

    def add(nombre, desc, n, m):
        c.append((nombre, desc, f"{n} {m}\n", respuesta(n, m)))

    add("b1", "n = m = 1", 1, 1)
    add("b2", "un solo niño se lleva todo (n = 1, m = 10^6): 1 forma", 1, MAXN)
    add("b3", "una manzana para 10^6 niños: 10^6 formas", MAXN, 1)
    add("b4", "n = m = 40: el número exacto ya no cabe en 64 bits", 40, 40)
    for k in range(1, 4):
        add(f"r{k}", "chico al azar", r.randint(1, 30), r.randint(1, 30))
    add("g1", "n = m = 10^6: factoriales hasta 2·10^6 - 1 (no hasta 10^6)", MAXN, MAXN)
    add("g2", "n y m grandes al azar", r.randint(MAXN // 2, MAXN), r.randint(MAXN // 2, MAXN))
    add("g3", "n = 10^6, m = 2", MAXN, 2)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
