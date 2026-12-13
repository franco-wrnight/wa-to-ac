"""CSES 1083 — Missing Number: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap01/missing-number soluciones/verano/cap01/missing-number/brute.py \
        soluciones/verano/cap01/missing-number/gen.py
"""
import random
import sys

TITULO = "Missing Number"
URL = "https://cses.fi/problemset/task/1083"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 2 <= n <= MAXN, f"n = {n} fuera de [2, 2·10^5]"
    xs = _enteros(lineas[1])
    assert len(xs) == n - 1, f"se esperaban {n - 1} números y hay {len(xs)}"
    assert all(1 <= x <= n for x in xs), "hay un número fuera de [1, n]"
    assert len(set(xs)) == n - 1, "hay números repetidos"


def caso(n, falta, orden="azar", r=None):
    """Input con 1..n sin `falta`, en el orden pedido, y su respuesta."""
    xs = [v for v in range(1, n + 1) if v != falta]
    if orden == "azar":
        r.shuffle(xs)
    elif orden == "desc":
        xs.reverse()
    return f"{n}\n{' '.join(map(str, xs))}\n", f"{falta}\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(2, r.choice([5, 20, 300]))
    return caso(n, r.randint(1, n), "azar", r)[0]


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n2 3 1 5\n", "4\n")]

    def add(nombre, desc, n, falta, orden="azar"):
        c.append((nombre, desc, *caso(n, falta, orden, r)))

    add("b1", "n = 2 y falta el 2 (el último)", 2, 2)
    add("b2", "n = 2 y falta el 1", 2, 1)
    add("b3", "falta el 1, el resto ordenado", 10, 1, "asc")
    add("b4", "falta n, el resto ordenado", 10, 10, "asc")
    add("b5", "falta uno del medio, orden descendente", 9, 5, "desc")
    for k in range(1, 5):
        n = r.randint(3, 50)
        add(f"r{k}", "n chico al azar", n, r.randint(1, n))
    n = r.randint(5000, 10000)
    add("g1", "n mediano al azar", n, r.randint(1, n))
    add("g2", "n = 46341: el menor n con n·(n+1) > 2^31 - 1 (overflow si usas int)",
        46341, r.randint(1, 46341))
    add("g3", "n = 65536 y falta el 1: la suma de los datos ya no cabe en int", 65536, 1)
    add("g4", "n = 2·10^5 (el máximo), falta uno al azar", MAXN, r.randint(1, MAXN))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
