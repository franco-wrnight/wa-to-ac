"""Codeforces 4A — Watermelon: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap01/watermelon soluciones/verano/cap01/watermelon/brute.py \
        soluciones/verano/cap01/watermelon/gen.py
"""
import random
import sys

TITULO = "Watermelon"
URL = "https://codeforces.com/problemset/problem/4/A"
TL = 1.0  # segundos
ML = 64  # MB


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"w mal escrito: {lineas[0]!r}"
    assert 1 <= int(lineas[0]) <= 100, "w fuera de [1, 100]"


def aleatorio(r):
    """Input al azar para el stress test (con 1000 seeds se cubren los 100 valores de w)."""
    return f"{r.randint(1, 100)}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "8\n", "YES\n")]
    fijos = [
        (1, "w = 1, el mínimo"),
        (2, "w = 2: es par, pero 1 + 1 son impares (la trampa del problema)"),
        (3, "w = 3: impar"),
        (4, "w = 4 = 2 + 2: el menor que sí se puede"),
        (5, "w = 5: impar"),
        (6, "w = 6 = 2 + 4"),
        (99, "w = 99: impar grande"),
        (100, "w = 100, el máximo"),
    ]
    for k, (w, desc) in enumerate(fijos, 1):
        c.append((f"b{k}", desc, f"{w}\n", "YES\n" if w % 2 == 0 and w > 2 else "NO\n"))
    for k, w in enumerate(r.sample([w for w in range(7, 99)], 4), 1):
        c.append((f"r{k}", "w al azar", f"{w}\n", None))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
