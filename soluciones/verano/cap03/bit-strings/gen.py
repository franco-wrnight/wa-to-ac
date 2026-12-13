"""CSES 1617 — Bit Strings: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap03/bit-strings soluciones/verano/cap03/bit-strings/brute.py \
        soluciones/verano/cap03/bit-strings/gen.py
"""
import random
import sys

TITULO = "Bit Strings"
URL = "https://cses.fi/problemset/task/1617"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**6
MOD = 10**9 + 7


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    n = int(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^6]"


def respuesta(n):
    return f"{pow(2, n, MOD)}\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    return f"{r.randint(1, r.choice([40, 1000, MAXN]))}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3\n", "8\n")]
    fijos = [
        (1, "n = 1, el mínimo"),
        (29, "n = 29: 2^29 todavía es menor que 10^9 + 7"),
        (30, "n = 30: 2^30 > 10^9 + 7, el primero en que el módulo importa"),
        (31, "n = 31: 2^31 ya no cabe en int"),
        (62, "n = 62: sin reducir, 2^63 desbordaría long long en el paso siguiente"),
        (64, "n = 64: sin reducir, 2^64 da 0 en unsigned long long"),
        (MAXN, "n = 10^6: el máximo"),
    ]
    for k, (n, desc) in enumerate(fijos, 1):
        c.append((f"b{k}", desc, f"{n}\n", respuesta(n)))
    for k in range(1, 5):
        n = r.randint(65, MAXN)
        c.append((f"r{k}", "n al azar", f"{n}\n", respuesta(n)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
