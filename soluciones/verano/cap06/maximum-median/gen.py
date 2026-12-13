"""Codeforces 1201C — Maximum Median: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap06/maximum-median soluciones/verano/cap06/maximum-median/brute.py \
        soluciones/verano/cap06/maximum-median/gen.py
"""
import random
import sys

TITULO = "Maximum Median"
URL = "https://codeforces.com/problemset/problem/1201/C"
TL = 2.0  # segundos
ML = 256  # MB

MAXN = 2 * 10**5
MAXK = 10**9
MAXA = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    n, k = _enteros(lineas[0])
    assert 1 <= n <= MAXN and n % 2 == 1, f"n = {n} no es impar en [1, 2·10^5]"
    assert 1 <= k <= MAXK, f"k = {k} fuera de [1, 10^9]"
    a = _enteros(lineas[1])
    assert len(a) == n, f"se esperaban {n} números y hay {len(a)}"
    assert all(1 <= x <= MAXA for x in a), "hay un a_i fuera de [1, 10^9]"


def entrada(k, a):
    return f"{len(a)} {k}\n{' '.join(map(str, a))}\n"


def respuesta(k, a):
    """Binaria con enteros de Python sobre la mitad superior ordenada."""
    s = sorted(a)
    sup = s[len(s) // 2:]

    def costo(M):
        return sum(M - x for x in sup if x < M)
    lo, hi = sup[0], sup[0] + k + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if costo(mid) <= k:
            lo = mid
        else:
            hi = mid
    return f"{lo}\n"


def aleatorio(r):
    """Input al azar para el stress test (n y k chicos: la fuerza bruta reparte de a uno)."""
    n = r.choice([1, 3, 3, 5, 5])
    k = r.randint(1, 8 if n == 5 else 12)
    tope = r.choice([3, 10, MAXA])
    return entrada(k, [r.randint(max(1, tope - 20), tope) if tope == MAXA else r.randint(1, tope)
                       for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "ejemplo 1 del enunciado", "3 2\n1 3 5\n", "5\n"),
         ("ex2", "ejemplo 2 del enunciado", "5 5\n1 2 1 1 1\n", "3\n"),
         ("ex3", "ejemplo 3 del enunciado", "7 7\n4 1 2 4 3 4 4\n", "5\n")]

    def add(nombre, desc, k, a, esp=None):
        c.append((nombre, desc, entrada(k, a), esp if esp is not None else respuesta(k, a)))

    add("b1", "n = 1: todo va al único elemento", 5, [3], "8\n")
    add("b2", "n = 1 con a = k = 10^9: respuesta 2·10^9 (no cabe en int)", MAXK, [MAXA],
        f"{2 * MAXA}\n")
    add("b3", "desordenado: hay que ordenar antes de mirar la mitad", 1, [9, 1, 5], "6\n")
    add("b4", "k no alcanza para subir el bloque de iguales", 2, [5, 5, 5, 5, 5], "5\n")
    add("b5", "k alcanza justo para subir el bloque de iguales en 1", 3, [5, 5, 5, 5, 5], "6\n")
    add("b6", "la mediana alcanza al siguiente y hay que subir ambos", 10, [1, 2, 3, 10, 20], "11\n")
    for i in range(1, 5):
        n = r.choice([3, 5])
        add(f"r{i}", "chico al azar", r.randint(1, 10), [r.randint(1, 10) for _ in range(n)])
    N = MAXN - 1
    add("g1", "n = 199999 con valores hasta 1000, k = 10^9", MAXK,
        [r.randint(1, 1000) for _ in range(N)])
    add("g2", "n = 199999 todos 10^9, k = 10^9: respuesta 10^9 + k / 100000", MAXK, [MAXA] * N,
        f"{MAXA + MAXK // (N // 2 + 1)}\n")
    add("g3", "n = 199999 todos 1, k = 10^9: la binaria arranca con un rango enorme", MAXK, [1] * N,
        f"{1 + MAXK // (N // 2 + 1)}\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
