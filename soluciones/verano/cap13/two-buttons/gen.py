"""Codeforces 520B — Two Buttons: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap13/two-buttons soluciones/verano/cap13/two-buttons/brute.py \
        soluciones/verano/cap13/two-buttons/gen.py
"""
import random
import sys

TITULO = "Two Buttons"
URL = "https://codeforces.com/problemset/problem/520/B"
TL = 2.0  # segundos
ML = 256  # MB

MAXV = 10**4


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    xs = lineas[0].split(" ")
    assert len(xs) == 2 and all(x.isdigit() and str(int(x)) == x for x in xs), "línea mal escrita"
    n, m = map(int, xs)
    assert 1 <= n <= MAXV and 1 <= m <= MAXV, "n o m fuera de [1, 10^4]"
    assert n != m, "n y m deben ser distintos"


def aleatorio(r):
    """Input al azar para el stress test."""
    tope = r.choice([10, 100, MAXV])
    n, m = r.sample(range(1, tope + 1), 2)
    return f"{n} {m}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "4 6\n", "2\n"),
         ("ex2", "ejemplo 2 del enunciado", "10 1\n", "9\n")]

    def add(nombre, desc, n, m):
        c.append((nombre, desc, f"{n} {m}\n", None))

    add("b1", "n = 1, m = 2: un ×2", 1, 2)
    add("b2", "n = 2, m = 1: un -1", 2, 1)
    add("b3", "n = 1, m = 10^4", 1, MAXV)
    add("b4", "n = 10^4, m = 1: solo restar", MAXV, 1)
    add("b5", "m impar justo sobre n: conviene ×2 y después -1", 5, 9)
    add("b6", "n = 9999, m = 10^4", 9999, MAXV)
    add("b7", "n = 3, m = 8: ¿restar primero o duplicar primero?", 3, 8)
    add("b8", "m = 2^13 + 1 desde 1", 1, 8193)
    for k in range(1, 7):
        n, m = r.sample(range(1, MAXV + 1), 2)
        add(f"r{k}", "al azar", n, m)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
