"""CSES 1630 — Tasks and Deadlines: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap05/tasks-and-deadlines \
        soluciones/verano/cap05/tasks-and-deadlines/brute.py \
        soluciones/verano/cap05/tasks-and-deadlines/gen.py
"""
import random
import sys

TITULO = "Tasks and Deadlines"
URL = "https://cses.fi/problemset/task/1630"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXV = 10**6


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "debe terminar en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    assert len(lineas) == n + 2, f"se esperaban {n} tareas y hay {len(lineas) - 2}"
    for ln in lineas[1:-1]:
        v = _enteros(ln)
        assert len(v) == 2, f"tarea mal escrita: {ln!r}"
        assert all(1 <= x <= MAXV for x in v), f"a o d fuera de [1, 10^6]: {ln!r}"


def entrada(ts):
    return f"{len(ts)}\n" + "".join(f"{a} {d}\n" for a, d in ts)


def respuesta(ts):
    """Con enteros de Python: suma de d menos sum_i a_(i) · (n - i) con las duraciones ordenadas
    (la tarea i-ésima más corta cuenta en el término de ella y de todas las que van después)."""
    a = sorted(x for x, _ in ts)
    n = len(a)
    return f"{sum(d for _, d in ts) - sum(a[i] * (n - i) for i in range(n))}\n"


def aleatorio(r):
    """Input al azar para el stress test (la bruta prueba los n! órdenes)."""
    tope = r.choice([5, 20, MAXV])
    return entrada([(r.randint(1, tope), r.randint(1, tope)) for _ in range(r.randint(1, 7))])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3\n6 10\n8 15\n5 12\n", "2\n")]

    def add(nombre, desc, ts):
        c.append((nombre, desc, entrada(ts), respuesta(ts)))

    add("b1", "n = 1 con recompensa positiva", [(1, MAXV)])
    add("b2", "n = 1 con recompensa negativa (la respuesta puede ser negativa)", [(MAXV, 1)])
    add("b3", "ordenar por deadline es la trampa: aquí da menos que ordenar por duración",
        [(10, 1), (1, 100)])
    add("b4", "duraciones iguales: el orden no importa", [(3, 5), (3, 1), (3, 9), (3, 2)])
    for k in range(1, 4):
        add(f"r{k}", "chico al azar", [(r.randint(1, 20), r.randint(1, 50)) for _ in range(r.randint(3, 7))])
    add("r4", "valores grandes al azar", [(r.randint(1, MAXV), r.randint(1, MAXV)) for _ in range(30)])
    add("g1", "n = 2·10^5 con a = 10^6 y d = 1: respuesta ~ -2·10^16 (no cabe en int)",
        [(MAXV, 1)] * MAXN)
    add("g2", "n = 10^5 al azar con valores hasta 10^6",
        [(r.randint(1, MAXV), r.randint(1, MAXV)) for _ in range(10**5)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
