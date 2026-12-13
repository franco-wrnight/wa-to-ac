"""CSES 1068 — Weird Algorithm: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap01/weird soluciones/verano/cap01/weird/brute.py \
        soluciones/verano/cap01/weird/gen.py
"""
import random
import sys

TITULO = "Weird Algorithm"
URL = "https://cses.fi/problemset/task/1068"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    n = int(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^6]"


def aleatorio(r):
    """Input al azar para el stress test."""
    return f"{r.randint(1, r.choice([10, 1000, MAXN]))}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [
        ("ex", "ejemplo del enunciado", "3\n", "3 10 5 16 8 4 2 1\n"),
        ("b1", "n = 1: la secuencia es solo 1 (no entra al ciclo)", "1\n", "1\n"),
        ("b2", "n = 2: un solo paso", "2\n", "2 1\n"),
        ("b3", "n = 27: 111 pasos y sube hasta 9232 (la figura del libro)", "27\n", None),
        ("b4", "n = 113383: primer n cuya secuencia pasa de 2^31 - 1 (llega a 2 482 111 348)",
         "113383\n", None),
        ("b5", "n = 159487: primer n que pasa de 2^32 - 1 (rompe también unsigned int)",
         "159487\n", None),
        ("b6", "n = 704511: el pico más alto con n <= 10^6 (56 991 483 520)", "704511\n", None),
        ("b7", "n = 837799: la secuencia más larga con n <= 10^6 (525 números)", "837799\n", None),
        ("b8", "n = 10^6: el máximo permitido", f"{MAXN}\n", None),
        ("b9", "n = 999999: impar, el máximo menos uno", "999999\n", None),
    ]
    for k in range(1, 4):
        c.append((f"r{k}", "n chico al azar", f"{r.randint(3, 100)}\n", None))
    for k in range(4, 7):
        c.append((f"r{k}", "n grande al azar", f"{r.randint(10**5, MAXN)}\n", None))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
