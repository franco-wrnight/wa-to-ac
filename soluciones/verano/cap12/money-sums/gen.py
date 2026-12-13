"""CSES 1745 — Money Sums: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap12/money-sums soluciones/verano/cap12/money-sums/brute.py \
        soluciones/verano/cap12/money-sums/gen.py
"""
import random
import sys

TITULO = "Money Sums"
URL = "https://cses.fi/problemset/task/1745"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 100
MAXX = 1000


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 100]"
    xs = _enteros(lineas[1])
    assert len(xs) == n, f"se esperaban {n} números y hay {len(xs)}"
    assert all(1 <= x <= MAXX for x in xs), "hay un x_i fuera de [1, 1000]"


def entrada(xs):
    return f"{len(xs)}\n{' '.join(map(str, xs))}\n"


def respuesta(xs):
    """Conjunto de sumas alcanzables, agregando moneda por moneda (sin bitset)."""
    alc = {0}
    for x in xs:
        alc |= {s + x for s in alc}
    s = sorted(alc - {0})
    return f"{len(s)}\n{' '.join(map(str, s))}\n"


def aleatorio(r):
    """Input al azar para el stress test (n chico: la fuerza bruta enumera subconjuntos)."""
    n = r.randint(1, 10)
    tope = r.choice([3, 10, 50, MAXX])
    return entrada([r.randint(1, tope) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4\n4 2 5 2\n", "9\n2 4 5 6 7 8 9 11 13\n")]

    def add(nombre, desc, xs):
        c.append((nombre, desc, entrada(xs), respuesta(xs)))

    add("b1", "n = 1, moneda mínima", [1])
    add("b2", "n = 1, moneda máxima", [MAXX])
    add("b3", "monedas repetidas: cada moneda se usa a lo más una vez", [3, 3, 3, 3])
    add("b4", "potencias de 2: todas las sumas de 1 a 63", [1, 2, 4, 8, 16, 32])
    add("b5", "monedas grandes que no se mezclan", [MAXX, 999, 1])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", [r.randint(1, 30) for _ in range(r.randint(2, 12))])
    add("g1", "n = 100 al azar en [1, 1000]", [r.randint(1, MAXX) for _ in range(MAXN)])
    add("g2", "n = 100, todas 1000: suma máxima 10^5 (el bitset debe llegar hasta ahí)",
        [MAXX] * MAXN)
    add("g3", "n = 100 todas distintas y grandes: casi todo de 1 a ~10^5",
        r.sample(range(1, MAXX + 1), MAXN))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
