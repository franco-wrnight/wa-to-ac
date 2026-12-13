"""Codeforces 1A — Theatre Square: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap03/theatre-square soluciones/verano/cap03/theatre-square/brute.py \
        soluciones/verano/cap03/theatre-square/gen.py
"""
import random
import sys

TITULO = "Theatre Square"
URL = "https://codeforces.com/problemset/problem/1/A"
TL = 1.0  # segundos
ML = 256  # MB

MAXV = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    v = _enteros(lineas[0])
    assert len(v) == 3, "se esperaban tres enteros n m a"
    assert all(1 <= x <= MAXV for x in v), "n, m o a fuera de [1, 10^9]"


def respuesta(n, m, a):
    return f"{(-(-n // a)) * (-(-m // a))}\n"


def aleatorio(r):
    """Input al azar para el stress test (n/a y m/a chicos: la bruta pone baldosa por baldosa)."""
    a = r.randint(1, r.choice([3, 10, 1000]))
    return f"{r.randint(1, 30 * a)} {r.randint(1, 30 * a)} {a}\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "6 6 4\n", "4\n")]
    fijos = [
        (1, 1, 1, "todo 1"),
        (1, 1, MAXV, "baldosa enorme para una plaza 1x1"),
        (6, 6, 3, "a divide exacto a n y m (ceil mal hecho suma una de más)"),
        (7, 5, 3, "ninguno es múltiplo de a"),
        (MAXV, MAXV, 1, "n = m = 10^9 y a = 1: la respuesta 10^18 no cabe en int"),
        (MAXV, MAXV, 2, "n = m = 10^9, a = 2: 2.5·10^17"),
        (MAXV, 1, 1, "una sola fila de 10^9 baldosas (cabe en int, 10^9 <= 2^31 - 1)"),
        (MAXV, MAXV, MAXV - 1, "n = m = 10^9, a = 10^9 - 1: (n + a - 1) pasa de 2^31 - 1"),
        (MAXV - 1, MAXV, 3, "multiplicación de dos ceil de ~3.3·10^8"),
    ]
    for k, (n, m, a, desc) in enumerate(fijos, 1):
        c.append((f"b{k}", desc, f"{n} {m} {a}\n", respuesta(n, m, a)))
    for k in range(1, 4):
        a = r.randint(1, 20)
        n, m = r.randint(1, 300), r.randint(1, 300)
        c.append((f"r{k}", "valores chicos al azar", f"{n} {m} {a}\n", respuesta(n, m, a)))
    for k in range(4, 7):
        n, m, a = r.randint(1, MAXV), r.randint(1, MAXV), r.randint(1, 10**5)
        c.append((f"r{k}", "valores grandes al azar", f"{n} {m} {a}\n", respuesta(n, m, a)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
