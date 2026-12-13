"""CSES 2183 — Missing Coin Sum: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap05/missing-coin-sum soluciones/verano/cap05/missing-coin-sum/brute.py \
        soluciones/verano/cap05/missing-coin-sum/gen.py
"""
import random
import sys

TITULO = "Missing Coin Sum"
URL = "https://cses.fi/problemset/task/2183"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXV = 10**9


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
    x = _enteros(lineas[1])
    assert len(x) == n, f"se esperaban {n} monedas y hay {len(x)}"
    assert all(1 <= v <= MAXV for v in x), "hay una moneda fuera de [1, 10^9]"


def entrada(x):
    return f"{len(x)}\n{' '.join(map(str, x))}\n"


def respuesta(x):
    """Con enteros de Python: el mismo invariante, pero buscando el primer hueco con prefijos
    (la moneda i-ésima ordenada rompe si es mayor que 1 + la suma de las anteriores)."""
    x = sorted(x)
    pref = 0
    for c in x:
        if c > pref + 1:
            return f"{pref + 1}\n"
        pref += c
    return f"{pref + 1}\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, 12)
    tope = r.choice([3, 10, 40, MAXV])
    return entrada([r.randint(1, tope) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n2 9 1 2 7\n", "6\n")]

    def add(nombre, desc, x, resp=None):
        c.append((nombre, desc, entrada(x), resp or respuesta(x)))

    add("b1", "n = 1 sin moneda de 1: la respuesta es 1", [2], "1\n")
    add("b2", "n = 1 con la moneda 1", [1], "2\n")
    add("b3", "potencias de 2: se forma todo hasta 2^k - 1", [1, 2, 4, 8, 16, 32], "64\n")
    add("b4", "hueco justo: 1 2 4 9 (8 no se forma)", [9, 4, 2, 1], "8\n")
    add("b5", "moneda = s + 1 exacto sí sirve: 1 2 4 8", [8, 1, 4, 2], "16\n")
    add("b6", "desordenado: sin ordenar se corta antes", [5, 1, 2, 3], "12\n")
    for k in range(1, 4):
        add(f"r{k}", "chico al azar", [r.randint(1, 15) for _ in range(r.randint(3, 12))])
    xs = [1] + [2**i for i in range(30)] + [MAXV] * (MAXN - 31)
    r.shuffle(xs)
    add("g1", "n = 2·10^5: 1, 1, 2, ..., 2^29 y el resto 10^9; se forma todo (respuesta ~2·10^14)",
        xs, f"{sum(xs) + 1}\n")
    add("g2", "n = 2·10^5 puros 1: respuesta n + 1", [1] * MAXN, f"{MAXN + 1}\n")
    xs = [r.randint(1, MAXV) for _ in range(5 * 10**4 - 20)] + [1] * 20
    r.shuffle(xs)
    add("g3", "n = 5·10^4 al azar con veinte monedas de 1", xs)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
