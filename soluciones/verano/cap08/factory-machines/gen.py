"""CSES 1620 — Factory Machines: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap08/factory-machines soluciones/verano/cap08/factory-machines/brute.py \
        soluciones/verano/cap08/factory-machines/gen.py
"""
import heapq
import random
import sys

TITULO = "Factory Machines"
URL = "https://cses.fi/problemset/task/1620"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXT = 10**9
MAXK = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    n, t = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    assert 1 <= t <= MAXT, f"t = {t} fuera de [1, 10^9]"
    k = _enteros(lineas[1])
    assert len(k) == n, f"se esperaban {n} números y hay {len(k)}"
    assert all(1 <= v <= MAXK for v in k), "hay un k_i fuera de [1, 10^9]"


def entrada(t, k):
    return f"{len(k)} {t}\n{' '.join(map(str, k))}\n"


def respuesta_heap(t, k):
    """Simula producto por producto con un heap (lo que pide el libro): O(t log n), solo t chico."""
    h = [(v, v) for v in k]  # (cuándo termina su próximo producto, k_i)
    heapq.heapify(h)
    fin = 0
    for _ in range(t):
        fin, v = heapq.heappop(h)
        heapq.heappush(h, (fin + v, v))
    return f"{fin}\n"


def aleatorio(r):
    """Input al azar para el stress test (la fuerza bruta simula segundo a segundo)."""
    n = r.randint(1, 6)
    tope = r.choice([1, 3, 10, 50])
    return entrada(r.randint(1, 30), [r.randint(1, tope) for _ in range(n)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3 7\n3 2 5\n", "8\n")]

    def add(nombre, desc, t, k, esp=None):
        if esp is None:
            esp = respuesta_heap(t, k)
        c.append((nombre, desc, entrada(t, k), esp))

    add("b1", "n = t = k = 1", 1, [1], "1\n")
    add("b2", "una máquina: la respuesta es k·t", 5, [7], "35\n")
    add("b3", "n = 1, k = t = 10^9: respuesta 10^18 (cabe justo en long long)", MAXT, [MAXK],
        f"{MAXK * MAXT}\n")
    add("b4", "dos máquinas k = 10^9, t = 10^9: respuesta 5·10^17", MAXT, [MAXK, MAXK],
        f"{MAXK * MAXT // 2}\n")
    add("b5", "una máquina rapidísima y otras lentas", 10, [1, 100, 100])
    for i in range(1, 5):
        add(f"r{i}", "chico al azar", r.randint(1, 40), [r.randint(1, 15) for _ in range(r.randint(1, 6))])
    add("g1", "n = 2·10^5 máquinas k = 10^9 y t = 10^9: respuesta 5·10^12",
        MAXT, [MAXK] * MAXN, f"{MAXK * (MAXT // MAXN + (MAXT % MAXN > 0))}\n")
    add("g2", "n = 2·10^5 máquinas k = 1, t = 10^9: con hi = 10^18 y sin cortar la suma, desborda",
        MAXT, [1] * MAXN, f"{MAXT // MAXN + (MAXT % MAXN > 0)}\n")
    add("g3", "n = 5·10^4 con k al azar, t = 10^5 (confirmado simulando con heap)", 10**5,
        [r.randint(1, MAXK) for _ in range(50000)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
