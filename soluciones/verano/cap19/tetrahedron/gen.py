"""Codeforces 166E — Tetrahedron: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap19/tetrahedron soluciones/verano/cap19/tetrahedron/brute.py \
        soluciones/verano/cap19/tetrahedron/gen.py
"""
import random
import sys

TITULO = "Tetrahedron"
URL = "https://codeforces.com/problemset/problem/166/E"
TL = 2.0  # segundos
ML = 256  # MB

MAXN = 10**7
MOD = 10**9 + 7


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    assert 1 <= int(lineas[0]) <= MAXN, f"n = {lineas[0]} fuera de [1, 10^7]"


def respuesta(n):
    """Fórmula cerrada: (3^n + 3·(-1)^n) / 4, exacta usando aritmética módulo 4·MOD."""
    t = (pow(3, n, 4 * MOD) + (3 if n % 2 == 0 else -3)) % (4 * MOD)
    assert t % 4 == 0
    return f"{t // 4 % MOD}\n"


def aleatorio(r):
    """Input al azar para el stress test (n chico: la fuerza bruta enumera 3^n caminos)."""
    return f"{r.randint(1, 9)}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "primer ejemplo del enunciado", "2\n", "3\n"),
         ("ex2", "segundo ejemplo del enunciado", "4\n", "21\n")]

    def add(nombre, desc, n):
        c.append((nombre, desc, f"{n}\n", respuesta(n)))

    add("b1", "n = 1: no se puede volver en un paso", 1)
    add("b2", "n = 3", 3)
    add("b3", "n = 20: la respuesta (3^20 + 3)/4 = 871 696 101 todavía no necesita módulo", 20)
    add("b4", "n = 21: el primer n en que la respuesta pasa 10^9+7 (hace falta el módulo)", 21)
    for k in range(1, 4):
        add(f"r{k}", "n mediano al azar", r.randint(30, 10**5))
    add("g1", "n = 10^7 (el máximo)", MAXN)
    add("g2", "n = 10^7 - 1 (impar)", MAXN - 1)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
