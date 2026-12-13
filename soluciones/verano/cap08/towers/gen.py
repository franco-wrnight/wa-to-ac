"""CSES 1073 — Towers: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap08/towers soluciones/verano/cap08/towers/brute.py \
        soluciones/verano/cap08/towers/gen.py
"""
import bisect
import random
import sys

TITULO = "Towers"
URL = "https://cses.fi/problemset/task/1073"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXK = 10**9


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
    k = _enteros(lineas[1])
    assert len(k) == n, f"se esperaban {n} números y hay {len(k)}"
    assert all(1 <= v <= MAXK for v in k), "hay un k_i fuera de [1, 10^9]"


def entrada(k):
    return f"{len(k)}\n{' '.join(map(str, k))}\n"


def respuesta(k):
    """Por Dilworth: cubrir con torres (subsecuencias estrictamente decrecientes) necesita
    exactamente tantas como el largo de la subsecuencia no decreciente más larga."""
    colas = []
    for v in k:
        i = bisect.bisect_right(colas, v)
        if i == len(colas):
            colas.append(v)
        else:
            colas[i] = v
    return f"{len(colas)}\n"


def aleatorio(r):
    """Input al azar para el stress test (con repetidos: el tope tiene que ser estrictamente mayor)."""
    n = r.randint(1, 8)
    tope = r.choice([2, 4, 10, MAXK])
    return entrada([r.randint(1, tope) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n3 8 2 1 5\n", "2\n")]

    def add(nombre, desc, k, esp=None):
        c.append((nombre, desc, entrada(k), esp if esp is not None else respuesta(k)))

    add("b1", "n = 1", [MAXK], "1\n")
    add("b2", "todos iguales: un cubo no va sobre otro del mismo tamaño", [3, 3, 3, 3], "4\n")
    add("b3", "estrictamente decreciente: una sola torre", [5, 4, 3, 2, 1], "1\n")
    add("b4", "creciente: una torre por cubo", [1, 2, 3, 4, 5], "5\n")
    add("b5", "hay que elegir la torre con el menor tope mayor, no cualquiera", [5, 3, 4, 2, 1])
    add("b6", "repetidos mezclados (upper_bound, no lower_bound)", [4, 2, 2, 4, 1, 3, 3])
    for i in range(1, 5):
        add(f"r{i}", "chico al azar", [r.randint(1, 10) for _ in range(r.randint(2, 15))])
    add("g1", "n = 2·10^5 al azar en [1, 10^9]", [r.randint(1, MAXK) for _ in range(MAXN)])
    add("g2", "n = 5·10^4 creciente: 5·10^4 torres", list(range(1, 50001)), "50000\n")
    add("g3", "n = 2·10^5 con valores en [1, 100]: muchísimos repetidos",
        [r.randint(1, 100) for _ in range(MAXN)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
