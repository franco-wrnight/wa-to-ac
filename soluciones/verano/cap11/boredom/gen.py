"""Codeforces 455A — Boredom: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap11/boredom soluciones/verano/cap11/boredom/brute.py \
        soluciones/verano/cap11/boredom/gen.py
"""
import random
import sys
from collections import Counter

TITULO = "Boredom"
URL = "https://codeforces.com/problemset/problem/455/A"
TL = 1.0  # segundos
ML = 256  # MB

MAXN = 10**5
MAXA = 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^5]"
    a = _enteros(lineas[1])
    assert len(a) == n, f"se esperaban {n} números y hay {len(a)}"
    assert all(1 <= x <= MAXA for x in a), "a_i fuera de [1, 10^5]"


def entrada(a):
    return f"{len(a)}\n{' '.join(map(str, a))}\n"


def respuesta(a):
    """Otra formulación, con enteros de Python: los valores distintos se agrupan en tramos de
    valores consecutivos; en cada tramo se elige un subconjunto sin vecinos (tomar / no tomar)."""
    cnt = Counter(a)
    vals = sorted(cnt)
    total, tomar, saltar, prev = 0, 0, 0, None
    for v in vals:
        if prev is not None and v != prev + 1:  # empieza un tramo nuevo
            total += max(tomar, saltar)
            tomar = saltar = 0
        tomar, saltar = saltar + v * cnt[v], max(tomar, saltar)
        prev = v
    return f"{total + max(tomar, saltar)}\n"


def aleatorio(r):
    """Input al azar para el stress test (n chico: la fuerza bruta juega todas las partidas)."""
    n = r.randint(1, 8)
    top = r.choice([3, 6, 12, MAXA])
    return entrada([r.randint(1, top) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "2\n1 2\n", "2\n"),
         ("ex2", "ejemplo 2 del enunciado", "3\n1 2 3\n", "4\n"),
         ("ex3", "ejemplo 3 del enunciado", "9\n1 2 1 3 2 2 2 2 3\n", "10\n")]

    def add(nombre, desc, a):
        c.append((nombre, desc, entrada(a), respuesta(a)))

    add("b1", "n = 1", [1])
    add("b2", "n = 1 con el valor máximo", [MAXA])
    add("b3", "valores 10^5 - 1 y 10^5 (borde del arreglo de conteos)", [MAXA - 1, MAXA, MAXA])
    add("b4", "muchos 1 contra un 2: conviene tomar los 1", [1, 1, 1, 2])
    add("b5", "tramos separados: se suman independientes", [1, 2, 5, 5, 6, 9])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", [r.randint(1, 15) for _ in range(r.randint(5, 25))])
    add("g1", "n = 10^5 todos 10^5: 10^10 puntos, no cabe en int", [MAXA] * MAXN)
    add("g2", "n = 10^5 al azar en [1, 10^5]", [r.randint(1, MAXA) for _ in range(MAXN)])
    add("g3", "n = 10^5 en [1, 1000] (muchos repetidos, tramo largo)", [r.randint(1, 1000) for _ in range(MAXN)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
