"""CSES 1641 — Sum of Three Values: validador, generador aleatorio y casos fijos.

Varias respuestas válidas: los .out traen una de ellas y checker.py acepta cualquiera.
Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap07/sum-of-three-values \
        soluciones/verano/cap07/sum-of-three-values/brute.py \
        soluciones/verano/cap07/sum-of-three-values/gen.py
"""
import random
import sys

TITULO = "Sum of Three Values"
URL = "https://cses.fi/problemset/task/1641"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 5000
MAXV = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    n, x = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 5000]"
    assert 1 <= x <= MAXV, f"x = {x} fuera de [1, 10^9]"
    a = _enteros(lineas[1])
    assert len(a) == n, f"se esperaban {n} números y hay {len(a)}"
    assert all(1 <= v <= MAXV for v in a), "hay un a_i fuera de [1, 10^9]"


def entrada(x, a):
    return f"{len(a)} {x}\n{' '.join(map(str, a))}\n"


def aleatorio(r):
    """Input al azar para el stress test (mitad con solución, mitad probablemente sin)."""
    n = r.randint(1, 12)
    tope = r.choice([5, 20, 1000])
    a = [r.randint(1, tope) for _ in range(n)]
    if n >= 3 and r.random() < 0.5:
        x = sum(r.sample(a, 3))
    else:
        x = r.randint(1, 3 * tope)
    return entrada(x, a)


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, una salida válida o None)."""
    c = [("ex", "ejemplo del enunciado", "4 8\n2 7 5 1\n", "1 3 4\n")]

    def add(nombre, desc, x, a, esp=None):
        c.append((nombre, desc, entrada(x, a), esp))

    add("b1", "n = 1: imposible", 3, [1], "IMPOSSIBLE\n")
    add("b2", "n = 2: imposible", 3, [1, 2], "IMPOSSIBLE\n")
    add("b3", "n = 3 con solución: los tres", 6, [1, 2, 3], "1 2 3\n")
    add("b4", "el mismo valor en tres posiciones distintas", 6, [2, 2, 2], "1 2 3\n")
    add("b5", "2 + 2 + 2 = 6 pero el 2 está una sola vez: no se puede repetir posición", 6,
        [2, 5, 9], "IMPOSSIBLE\n")
    add("b6", "valores 10^9: la suma de tres (3·10^9) no cabe en int", MAXV, [MAXV] * 4,
        "IMPOSSIBLE\n")
    add("b7", "solución con los tres valores más grandes y x = 10^9", MAXV,
        [1, 333333333, 2, 333333333, 333333334], "2 4 5\n")
    for i in range(1, 6):
        n = r.randint(3, 15)
        a = [r.randint(1, 30) for _ in range(n)]
        x = sum(r.sample(a, 3)) if i % 2 else r.randint(1, 90)
        add(f"r{i}", "chico al azar", x, a)
    # grandes: el caso imposible obliga a recorrer los O(n^2) pares
    a = [2 * r.randint(1, MAXV // 2) for _ in range(MAXN)]
    add("g1", "n = 5000 todos pares y x = 999999999 impar: imposible tras recorrer todo",
        MAXV - 1, a, "IMPOSSIBLE\n")
    a = [r.randint(1, MAXV // 3) for _ in range(MAXN)]
    i, j, k = r.sample(range(MAXN), 3)
    add("g2", "n = 5000 al azar con un trío plantado", a[i] + a[j] + a[k], a,
        f"{i + 1} {j + 1} {k + 1}\n")
    add("g3", "n = 5000 todos 10^9 y x = 10^9: imposible (y la suma desborda int)", MAXV,
        [MAXV] * MAXN, "IMPOSSIBLE\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
