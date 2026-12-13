"""CSES 1141 — Playlist: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap07/playlist soluciones/verano/cap07/playlist/brute.py \
        soluciones/verano/cap07/playlist/gen.py
"""
import random
import sys

TITULO = "Playlist"
URL = "https://cses.fi/problemset/task/1141"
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
    """Ventana deslizante con dict en Python."""
    ultimo = {}
    l = mejor = 0
    for r, v in enumerate(k):
        if ultimo.get(v, -1) >= l:
            l = ultimo[v] + 1
        ultimo[v] = r
        mejor = max(mejor, r - l + 1)
    return f"{mejor}\n"


def aleatorio(r):
    """Input al azar para el stress test (pocos valores distintos: muchas repeticiones)."""
    n = r.randint(1, 15)
    tope = r.choice([2, 4, 10, MAXK])
    return entrada([r.randint(1, tope) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "8\n1 2 1 3 2 7 4 2\n", "5\n")]

    def add(nombre, desc, k, esp=None):
        c.append((nombre, desc, entrada(k), esp if esp is not None else respuesta(k)))

    add("b1", "n = 1", [MAXK], "1\n")
    add("b2", "todas iguales: respuesta 1", [5] * 6, "1\n")
    add("b3", "todas distintas: respuesta n", [4, 1, 3, 2, 5], "5\n")
    add("b4", "la repetida está antes del inicio de la ventana (no debe retroceder l)",
        [1, 2, 3, 2, 1, 4, 5])
    add("b5", "valores hasta 10^9: no sirve un arreglo indexado por canción", [MAXK, 1, MAXK - 1, 1, MAXK])
    add("b6", "la mejor ventana está al final", [1, 1, 1, 2, 3, 4, 5])
    for i in range(1, 5):
        add(f"r{i}", "chico al azar", [r.randint(1, 6) for _ in range(r.randint(2, 20))])
    add("g1", "n = 2·10^5 todas distintas, valores hasta 10^9 (respuesta n)",
        r.sample(range(1, MAXK + 1), MAXN), f"{MAXN}\n")
    add("g2", "n = 2·10^5 con 1000 valores distintos al azar",
        [r.randint(1, 1000) for _ in range(MAXN)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
