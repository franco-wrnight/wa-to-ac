"""CSES 1662 — Subarray Divisibility: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap07/subarray-divisibility \
        soluciones/verano/cap07/subarray-divisibility/brute.py \
        soluciones/verano/cap07/subarray-divisibility/gen.py
"""
import random
import re
import sys

TITULO = "Subarray Divisibility"
URL = "https://cses.fi/problemset/task/1662"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXA = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(re.fullmatch(r"0|-?[1-9][0-9]*", x) for x in xs), \
        f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    a = _enteros(lineas[1])
    assert len(a) == n, f"se esperaban {n} números y hay {len(a)}"
    assert all(-MAXA <= x <= MAXA for x in a), "hay un a_i fuera de [-10^9, 10^9]"


def entrada(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


def respuesta(a):
    """Prefijos módulo n con enteros de Python (el % de Python ya da restos >= 0)."""
    n = len(a)
    cnt = {0: 1}
    p = tot = 0
    for x in a:
        p = (p + x) % n
        tot += cnt.get(p, 0)
        cnt[p] = cnt.get(p, 0) + 1
    return f"{tot}\n"


def aleatorio(r):
    """Input al azar para el stress test (con negativos)."""
    n = r.randint(1, 12)
    tope = r.choice([3, 10, MAXA])
    return entrada([r.randint(-tope, tope) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n3 1 2 7 4\n", "1\n")]

    def add(nombre, desc, a, esp=None):
        c.append((nombre, desc, entrada(a), esp if esp is not None else respuesta(a)))

    add("b1", "n = 1: todo entero es divisible por 1", [-7], "1\n")
    add("b2", "negativos: -1 % 3 en C++ da -1, no 2 (la trampa del libro)", [-1, -1, 2])
    add("b3", "todos negativos", [-3, -5, -2, -8])
    add("b4", "ceros: todo subarreglo es divisible", [0, 0, 0, 0], "10\n")
    add("b5", "valores extremos ±10^9 alternados", [MAXA, -MAXA, MAXA, -MAXA, MAXA])
    add("b6", "suma de prefijos que no cabe en int", [MAXA] * 6)
    for i in range(1, 5):
        add(f"r{i}", "chico al azar con negativos",
            [r.randint(-20, 20) for _ in range(r.randint(2, 15))])
    add("g1", "n = 2·10^5 al azar en [-10^9, 10^9]",
        [r.randint(-MAXA, MAXA) for _ in range(MAXN)])
    add("g2", "n = 2·10^5 puros ceros: respuesta n(n+1)/2 ~ 2·10^10 (no cabe en int)",
        [0] * MAXN, f"{MAXN * (MAXN + 1) // 2}\n")
    add("g3", "n = 2·10^4 todos -10^9: prefijos hasta -2·10^13 (y restos negativos)",
        [-MAXA] * 20000)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
