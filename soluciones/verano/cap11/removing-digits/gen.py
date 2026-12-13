"""CSES 1637 — Removing Digits: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap11/removing-digits soluciones/verano/cap11/removing-digits/brute.py \
        soluciones/verano/cap11/removing-digits/gen.py
"""
import random
import sys

TITULO = "Removing Digits"
URL = "https://cses.fi/problemset/task/1637"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    assert 1 <= int(lineas[0]) <= MAXN, "n fuera de [1, 10^6]"


def codicioso(n):
    """Restar siempre el dígito más grande es óptimo (teorema conocido; otra idea que la DP)."""
    pasos = 0
    while n:
        n -= int(max(str(n)))
        pasos += 1
    return f"{pasos}\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    return f"{r.randint(1, r.choice([20, 200, 5000]))}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "27\n", "5\n")]

    def add(nombre, desc, n):
        c.append((nombre, desc, f"{n}\n", codicioso(n)))

    add("b1", "n = 1", 1)
    add("b2", "n = 9: un solo paso", 9)
    add("b3", "n = 10: el 0 no sirve, hay que restar 1", 10)
    add("b4", "n = 100: muchos ceros", 100)
    add("b5", "n = 1000", 1000)
    for k in range(1, 4):
        add(f"r{k}", "n chico al azar", r.randint(11, 999))
    for k in range(4, 6):
        add(f"r{k}", "n mediano al azar", r.randint(10**4, 10**5))
    add("g1", "n = 10^6 (el máximo)", MAXN)
    add("g2", "n = 999 999", MAXN - 1)
    add("g3", "n grande al azar", r.randint(9 * 10**5, MAXN))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
