"""CSES 1618 — Trailing Zeros: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap03/trailing-zeros soluciones/verano/cap03/trailing-zeros/brute.py \
        soluciones/verano/cap03/trailing-zeros/gen.py
"""
import random
import sys

TITULO = "Trailing Zeros"
URL = "https://cses.fi/problemset/task/1618"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**9


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    n = int(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^9]"


def respuesta(n):
    """Legendre: exponente de 5 en n! (siempre hay más factores 2 que 5)."""
    tot, p = 0, 5
    while p <= n:
        tot += n // p
        p *= 5
    return f"{tot}\n"


def aleatorio(r):
    """Input al azar para el stress test (la bruta calcula n! entero)."""
    return f"{r.randint(1, r.choice([30, 200, 2000]))}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "20\n", "4\n")]
    fijos = [
        (1, "n = 1: 1! = 1, sin ceros"),
        (4, "n = 4: 24, todavía sin ceros"),
        (5, "n = 5: 120, el primer cero"),
        (24, "n = 24: justo antes del primer 25"),
        (25, "n = 25: aporta dos factores 5 (contar solo n/5 da 5 en vez de 6)"),
        (125, "n = 125: aporta tres factores 5"),
        (3125, "n = 3125 = 5^5"),
        (244140625, "n = 5^12 = 244140625: la potencia de 5 más grande <= 10^9"),
        (MAXN, "n = 10^9: el máximo"),
        (999999999, "n = 10^9 - 1"),
    ]
    for k, (n, desc) in enumerate(fijos, 1):
        c.append((f"b{k}", desc, f"{n}\n", respuesta(n)))
    for k in range(1, 4):
        n = r.randint(30, 2000)
        c.append((f"r{k}", "n chico al azar", f"{n}\n", respuesta(n)))
    for k in range(4, 7):
        n = r.randint(10**6, MAXN)
        c.append((f"r{k}", "n grande al azar", f"{n}\n", respuesta(n)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
