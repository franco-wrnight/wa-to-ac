"""CSES 1072 — Two Knights: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap02/two-knights soluciones/verano/cap02/two-knights/brute.py \
        soluciones/verano/cap02/two-knights/gen.py
"""
import random
import sys

TITULO = "Two Knights"
URL = "https://cses.fi/problemset/task/1072"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10000


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    n = int(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^4]"


def respuesta(n):
    """Con enteros de Python: C(k^2, 2) menos 2 pares atacados por cada rectángulo 2x3 o 3x2."""
    return "".join(f"{k * k * (k * k - 1) // 2 - 2 * 2 * (k - 1) * (k - 2)}\n" for k in range(1, n + 1))


def aleatorio(r):
    """Input al azar para el stress test (la bruta es O(n^5) en total)."""
    return f"{r.randint(1, 9)}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "8\n", "0\n6\n28\n96\n252\n550\n1056\n1848\n")]
    fijos = [
        (1, "n = 1: un tablero 1x1 no tiene dos casillas (0)"),
        (2, "n = 2: ningún par se ataca en 2x2"),
        (3, "n = 3: el primer tablero con ataques"),
        (12, "n = 12"),
        (216, "n = 216: k^4/2 ya pasa de 2^31 - 1 (overflow si usas int)"),
        (MAXN, "n = 10^4: el máximo (respuesta ~5·10^15)"),
    ]
    for k, (n, desc) in enumerate(fijos, 1):
        c.append((f"b{k}", desc, f"{n}\n", respuesta(n)))
    for k in range(1, 4):
        n = r.randint(13, 3000)
        c.append((f"r{k}", "n al azar", f"{n}\n", respuesta(n)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
