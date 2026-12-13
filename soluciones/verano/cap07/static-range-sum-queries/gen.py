"""CSES 1646 — Static Range Sum Queries: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap07/static-range-sum-queries \
        soluciones/verano/cap07/static-range-sum-queries/brute.py \
        soluciones/verano/cap07/static-range-sum-queries/gen.py
"""
import random
import sys

TITULO = "Static Range Sum Queries"
URL = "https://cses.fi/problemset/task/1646"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXQ = 2 * 10**5
MAXX = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) >= 4 and lineas[-1] == "", "el input debe terminar en \\n"
    n, q = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    assert 1 <= q <= MAXQ, f"q = {q} fuera de [1, 2·10^5]"
    xs = _enteros(lineas[1])
    assert len(xs) == n, f"se esperaban {n} números y hay {len(xs)}"
    assert all(1 <= x <= MAXX for x in xs), "hay un x_i fuera de [1, 10^9]"
    assert len(lineas) == 2 + q + 1, f"se esperaban {q} líneas de consultas"
    for ln in lineas[2:2 + q]:
        a, b = _enteros(ln)
        assert 1 <= a <= b <= n, f"consulta ({a}, {b}) no cumple 1 <= a <= b <= n"


def entrada(xs, qs):
    return f"{len(xs)} {len(qs)}\n{' '.join(map(str, xs))}\n" + "".join(f"{a} {b}\n" for a, b in qs)


def respuesta(xs, qs):
    p = [0]
    for x in xs:
        p.append(p[-1] + x)
    return "".join(f"{p[b] - p[a - 1]}\n" for a, b in qs)


def consultas(r, n, q):
    out = []
    for _ in range(q):
        a, b = sorted((r.randint(1, n), r.randint(1, n)))
        out.append((a, b))
    return out


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, 12)
    tope = r.choice([5, 100, MAXX])
    return entrada([r.randint(1, tope) for _ in range(n)], consultas(r, n, r.randint(1, 10)))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "8 4\n3 2 4 5 1 1 5 3\n2 4\n5 6\n1 8\n3 3\n",
          "11\n2\n24\n4\n")]

    def add(nombre, desc, xs, qs):
        c.append((nombre, desc, entrada(xs, qs), respuesta(xs, qs)))

    add("b1", "n = q = 1", [7], [(1, 1)])
    add("b2", "rangos de largo 1 en los extremos (a = b = 1 y a = b = n)", [4, 9, 2], [(1, 1), (3, 3)])
    add("b3", "rango completo con 3 valores 10^9: 3·10^9 no cabe en int", [MAXX] * 3,
        [(1, 3), (2, 3), (1, 1)])
    for i in range(1, 5):
        n = r.randint(1, 15)
        add(f"r{i}", "chico al azar", [r.randint(1, 50) for _ in range(n)],
            consultas(r, n, r.randint(1, 10)))
    add("g1", "n = q = 2·10^4 al azar", [r.randint(1, MAXX) for _ in range(20000)],
        consultas(r, 20000, 20000))
    add("g2", "n = 2·10^5 (el máximo) valores 10^9, q = 5·10^4 rangos largos: sumas ~2·10^14",
        [MAXX] * MAXN, [(r.randint(1, 9), r.randint(MAXN - 9999, MAXN)) for _ in range(50000)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
