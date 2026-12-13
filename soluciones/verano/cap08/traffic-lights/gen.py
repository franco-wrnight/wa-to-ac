"""CSES 1163 — Traffic Lights: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap08/traffic-lights soluciones/verano/cap08/traffic-lights/brute.py \
        soluciones/verano/cap08/traffic-lights/gen.py
"""
import random
import sys

TITULO = "Traffic Lights"
URL = "https://cses.fi/problemset/task/1163"
TL = 1.0  # segundos
ML = 512  # MB

MAXX = 10**9
MAXN = 2 * 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    x, n = _enteros(lineas[0])
    assert 1 <= x <= MAXX, f"x = {x} fuera de [1, 10^9]"
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    p = _enteros(lineas[1])
    assert len(p) == n, f"se esperaban {n} posiciones y hay {len(p)}"
    assert all(0 < v < x for v in p), "hay un p_i fuera de (0, x)"
    assert len(set(p)) == n, "hay posiciones repetidas"


def entrada(x, p):
    return f"{x} {len(p)}\n{' '.join(map(str, p))}\n"


def respuesta(x, p):
    """Al revés: con todos los semáforos puestos, se sacan de atrás hacia adelante; al sacar
    uno, sus dos tramos vecinos se funden y el máximo solo puede crecer."""
    pts = sorted([0, x] + p)
    izq = {b: a for a, b in zip(pts, pts[1:])}
    der = {a: b for a, b in zip(pts, pts[1:])}
    mejor = max(b - a for a, b in zip(pts, pts[1:]))
    out = []
    for v in reversed(p):
        out.append(mejor)
        a, b = izq[v], der[v]
        der[a], izq[b] = b, a
        mejor = max(mejor, b - a)
    return " ".join(map(str, reversed(out))) + "\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    x = r.randint(2, r.choice([5, 20, 1000, MAXX]))
    n = r.randint(1, min(x - 1, 10))
    return entrada(x, r.sample(range(1, x), n))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "8 3\n3 6 2\n", "5 3 3\n")]

    def add(nombre, desc, x, p, esp=None):
        c.append((nombre, desc, entrada(x, p), esp if esp is not None else respuesta(x, p)))

    add("b1", "x = 2, un semáforo en el 1", 2, [1], "1\n")
    add("b2", "semáforos pegados a los extremos", 10, [1, 9], "9 8\n")
    add("b3", "dos tramos del mismo largo: al partir uno, el otro sigue (multiset, no set)",
        10, [5, 2], "5 5\n")
    add("b4", "todas las posiciones de 1 a x-1, en orden", 6, [1, 2, 3, 4, 5], "5 4 3 2 1\n")
    add("b5", "todas, en orden inverso", 6, [5, 4, 3, 2, 1], "5 4 3 2 1\n")
    add("b6", "x = 10^9 con semáforos en los extremos", MAXX, [1, MAXX - 1, MAXX // 2])
    for i in range(1, 5):
        x = r.randint(5, 40)
        add(f"r{i}", "chico al azar", x, r.sample(range(1, x), r.randint(1, min(x - 1, 12))))
    add("g1", "x = 10^9, n = 2·10^5 al azar", MAXX, r.sample(range(1, MAXX), MAXN))
    add("g2", "x = 2·10^4 + 1 y todas las posiciones 1..2·10^4 en orden", 20001,
        list(range(1, 20001)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
