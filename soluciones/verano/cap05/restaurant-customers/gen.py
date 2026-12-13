"""CSES 1619 — Restaurant Customers: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap05/restaurant-customers \
        soluciones/verano/cap05/restaurant-customers/brute.py \
        soluciones/verano/cap05/restaurant-customers/gen.py
"""
import random
import sys

TITULO = "Restaurant Customers"
URL = "https://cses.fi/problemset/task/1619"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXT = 10**9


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
    assert len(lineas) == n + 2, f"se esperaban {n} clientes y hay {len(lineas) - 2}"
    tiempos = []
    for ln in lineas[1:-1]:
        v = _enteros(ln)
        assert len(v) == 2, f"cliente mal escrito: {ln!r}"
        a, b = v
        assert 1 <= a < b <= MAXT, f"no cumple 1 <= a < b <= 10^9: {ln!r}"
        tiempos += v
    assert len(set(tiempos)) == len(tiempos), "los tiempos de llegada y salida no son todos distintos"


def entrada(cl):
    return f"{len(cl)}\n" + "".join(f"{a} {b}\n" for a, b in cl)


def respuesta(cl):
    """Barrido con enteros de Python: se ordenan llegadas y salidas por separado y se avanza."""
    ll, ss = sorted(a for a, _ in cl), sorted(b for _, b in cl)
    j = cur = mejor = 0
    for a in ll:
        while ss[j] < a:  # salidas antes de esta llegada (tiempos distintos: nunca empatan)
            j += 1
            cur -= 1
        cur += 1
        mejor = max(mejor, cur)
    return f"{mejor}\n"


def clientes(r, n, tope):
    """n clientes con 2n tiempos distintos en [1, tope], emparejados al azar."""
    t = r.sample(range(1, tope + 1), 2 * n)
    return [(min(t[2 * i], t[2 * i + 1]), max(t[2 * i], t[2 * i + 1])) for i in range(n)]


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, 10)
    return entrada(clientes(r, n, r.choice([2 * n, 3 * n, 100, MAXT])))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3\n5 8\n2 4\n3 9\n", "2\n")]

    def add(nombre, desc, cl, resp=None):
        c.append((nombre, desc, entrada(cl), resp or respuesta(cl)))

    add("b1", "n = 1", [(1, MAXT)])
    add("b2", "uno se va justo antes de que llegue el otro (b1 < a2, consecutivos)", [(1, 2), (3, 4)])
    add("b3", "intervalos anidados: todos adentro a la vez", [(i, 21 - i) for i in range(1, 11)], "10\n")
    add("b4", "disjuntos y desordenados", [(7, 8), (1, 2), (5, 6), (3, 4)], "1\n")
    add("b5", "uno largo y muchos cortos adentro", [(1, 100), (2, 3), (4, 5), (6, 7), (8, 9)], "2\n")
    for k in range(1, 4):
        n = r.randint(5, 30)
        add(f"r{k}", "chico al azar", clientes(r, n, 3 * n))
    add("r4", "tiempos hasta 10^9 al azar", clientes(r, 50, MAXT))
    n = 5 * 10**4
    add("g1", "n = 5·10^4 anidados: (1, 10^5), (2, 10^5 - 1), ...: todos a la vez",
        [(i, 2 * n + 1 - i) for i in range(1, n + 1)], f"{n}\n")
    add("g2", "n = 2·10^5 al azar con tiempos en [1, 4·10^5]", clientes(r, MAXN, 2 * MAXN))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
