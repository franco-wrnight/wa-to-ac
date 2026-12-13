"""CSES 2205 — Gray Code: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap04/gray-code soluciones/verano/cap04/gray-code/brute.py \
        soluciones/verano/cap04/gray-code/gen.py
Hay varias respuestas válidas: ./cses test usa checker.py.
"""
import random
import sys

TITULO = "Gray Code"
URL = "https://cses.fi/problemset/task/2205"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 16


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    n = int(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 16]"


def respuesta(n):
    """Construcción por reflexión (otra idea que i ^ (i >> 1)): la lista de n-1 bits con un 0
    delante y después la misma lista al revés con un 1 delante."""
    lista = [""]
    for _ in range(n):
        lista = ["0" + s for s in lista] + ["1" + s for s in reversed(lista)]
    return "".join(s + "\n" for s in lista)


def aleatorio(r):
    """Input al azar para el stress test."""
    return f"{r.randint(1, 10)}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "2\n", "00\n01\n11\n10\n")]
    fijos = [
        (1, "n = 1: 0 y 1"),
        (3, "n = 3"),
        (5, "n = 5: los ceros a la izquierda cuentan (cada línea tiene n caracteres)"),
        (10, "n = 10"),
        (MAXN, "n = 16: el máximo (65536 líneas)"),
    ]
    for k, (n, desc) in enumerate(fijos, 1):
        c.append((f"b{k}", desc, f"{n}\n", respuesta(n)))
    for k, n in enumerate(r.sample([4, 6, 7, 8, 9, 11, 12, 13, 14, 15], 3), 1):
        c.append((f"r{k}", "n al azar", f"{n}\n", respuesta(n)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
