"""CSES 1094 — Increasing Array: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap01/increasing-array soluciones/verano/cap01/increasing-array/brute.py \
        soluciones/verano/cap01/increasing-array/gen.py
"""
import random
import sys

TITULO = "Increasing Array"
URL = "https://cses.fi/problemset/task/1094"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXX = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    xs = _enteros(lineas[1])
    assert len(xs) == n, f"se esperaban {n} números y hay {len(xs)}"
    assert all(1 <= x <= MAXX for x in xs), "hay un x_i fuera de [1, 10^9]"


def entrada(xs):
    return f"{len(xs)}\n{' '.join(map(str, xs))}\n"


def respuesta(xs):
    """Con enteros de Python: sirve para confirmar que la referencia no desborda."""
    mx = tot = 0
    for x in xs:
        mx = max(mx, x)
        tot += mx - x
    return f"{tot}\n"


def aleatorio(r):
    """Input al azar para el stress test (valores chicos: la fuerza bruta sube de a 1)."""
    n = r.randint(1, 8)
    tope = r.choice([3, 10, 30])
    return entrada([r.randint(1, tope) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n3 2 5 1 7\n", "5\n")]

    def add(nombre, desc, xs):
        c.append((nombre, desc, entrada(xs), respuesta(xs)))

    add("b1", "n = 1: no hay nada que arreglar", [7])
    add("b2", "ya es creciente", [1, 2, 3, 4, 5])
    add("b3", "todos iguales (no decreciente basta)", [4, 4, 4, 4])
    add("b4", "estrictamente decreciente chico", [5, 4, 3, 2, 1])
    add("b5", "n = 2 con el salto máximo", [MAXX, 1])
    add("b6", "n = 4: la respuesta 2 999 999 997 ya no cabe en int", [MAXX, 1, 1, 1])
    add("b7", "el máximo aparece tarde", [2, 1, 3, 1, 2, 9, 1])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", [r.randint(1, 20) for _ in range(r.randint(2, 12))])
    add("g1", "n = 5000 al azar", [r.randint(1, MAXX) for _ in range(5000)])
    add("g2", "n = 2·10^5: 10^9 y después puros 1 (respuesta ~2·10^14)", [MAXX] + [1] * (MAXN - 1))
    add("g3", "n = 2·10^5 estrictamente decreciente: n, n-1, ..., 1 (respuesta ~2·10^10)",
        list(range(MAXN, 0, -1)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
