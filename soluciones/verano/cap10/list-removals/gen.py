"""CSES 1749 — List Removals: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap10/list-removals soluciones/verano/cap10/list-removals/brute.py \
        soluciones/verano/cap10/list-removals/gen.py
"""
import random
import sys

TITULO = "List Removals"
URL = "https://cses.fi/problemset/task/1749"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXX = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 4 and lineas[3] == "", "deben ser tres líneas terminadas en \\n"
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    xs, ps = _enteros(lineas[1]), _enteros(lineas[2])
    assert len(xs) == n and len(ps) == n, "cantidad de x_i o p_i incorrecta"
    assert all(1 <= x <= MAXX for x in xs), "x_i fuera de [1, 10^9]"
    assert all(1 <= p <= n - i for i, p in enumerate(ps)), "algún p_i fuera de [1, n - i + 1]"


def entrada(xs, ps):
    return f"{len(xs)}\n{' '.join(map(str, xs))}\n{' '.join(map(str, ps))}\n"


def respuesta(xs, ps, B=512):
    """Otra idea que la referencia: la lista partida en trozos de a lo más B elementos."""
    trozos = [xs[i:i + B] for i in range(0, len(xs), B)]
    out = []
    for p in ps:
        t = 0
        while p > len(trozos[t]):
            p -= len(trozos[t])
            t += 1
        out.append(trozos[t].pop(p - 1))
        if not trozos[t]:
            trozos.pop(t)
    return " ".join(map(str, out)) + "\n"


def ps_azar(r, n):
    return [r.randint(1, n - i) for i in range(n)]


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 10, 40]))
    return entrada([r.randint(1, r.choice([5, MAXX])) for _ in range(n)], ps_azar(r, n))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n2 6 1 4 2\n3 1 3 1 1\n", "1 2 2 6 4\n")]

    def add(nombre, desc, xs, ps):
        c.append((nombre, desc, entrada(xs, ps), respuesta(xs, ps)))

    add("b1", "n = 1", [MAXX], [1])
    add("b2", "siempre el primero: sale en orden", [5, 4, 3, 2, 1], [1] * 5)
    add("b3", "siempre el último: sale al revés", [1, 2, 3, 4, 5], [5, 4, 3, 2, 1])
    add("b4", "valores repetidos: importa la posición, no el valor", [7, 7, 3, 7, 3, 3], [4, 2, 2, 1, 2, 1])
    for k in range(1, 5):
        n = r.randint(5, 50)
        add(f"r{k}", "chico al azar", [r.randint(1, 100) for _ in range(n)], ps_azar(r, n))
    n = MAXN
    add("g1", "n = 2·10^5 al azar (valores chicos, para que el archivo no pese tanto)",
        [r.randint(1, 99) for _ in range(n)], ps_azar(r, n))
    n = 5 * 10**4
    add("g2", "n = 5·10^4, siempre el del medio", list(range(1, n + 1)), [(n - i + 1) // 2 for i in range(n)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
