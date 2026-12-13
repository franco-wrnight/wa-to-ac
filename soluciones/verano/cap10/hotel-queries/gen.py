"""CSES 1143 — Hotel Queries: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap10/hotel-queries soluciones/verano/cap10/hotel-queries/brute.py \
        soluciones/verano/cap10/hotel-queries/gen.py
"""
import random
import sys

TITULO = "Hotel Queries"
URL = "https://cses.fi/problemset/task/1143"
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
    n, m = _enteros(lineas[0])
    assert 1 <= n <= MAXN and 1 <= m <= MAXN, "n o m fuera de [1, 2·10^5]"
    h, r = _enteros(lineas[1]), _enteros(lineas[2])
    assert len(h) == n and len(r) == m, "cantidad de h_i o r_i incorrecta"
    assert all(1 <= x <= MAXX for x in h + r), "h_i o r_i fuera de [1, 10^9]"


def entrada(h, rs):
    return f"{len(h)} {len(rs)}\n{' '.join(map(str, h))}\n{' '.join(map(str, rs))}\n"


def respuesta(h, rs, B=256):
    """Otra idea que la referencia: bloques de B hoteles con su máximo; se salta bloque a
    bloque hasta el primero cuyo máximo alcanza y ahí se busca hotel por hotel."""
    h = h[:]
    n = len(h)
    mx = [max(h[i:i + B]) for i in range(0, n, B)]
    res = []
    for r in rs:
        b = next((b for b in range(len(mx)) if mx[b] >= r), None)
        if b is None:
            res.append(0)
            continue
        i = next(i for i in range(b * B, min(n, b * B + B)) if h[i] >= r)
        h[i] -= r
        mx[b] = max(h[b * B:b * B + B])
        res.append(i + 1)
    return " ".join(map(str, res)) + "\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 10, 30]))
    top = r.choice([5, 20, MAXX])
    return entrada([r.randint(1, top) for _ in range(n)],
                   [r.randint(1, top) for _ in range(r.randint(1, 30))])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "8 5\n3 2 4 1 5 5 2 6\n4 4 7 1 1\n", "3 5 0 1 1\n")]

    def add(nombre, desc, h, rs, conocida=None):
        c.append((nombre, desc, entrada(h, rs), conocida or respuesta(h, rs)))

    add("b1", "n = m = 1, cabe justo (h = r)", [5], [5])
    add("b2", "n = m = 1, no cabe", [4], [5])
    add("b3", "el mismo hotel se vacía de a poco y después nadie cabe", [3], [1, 1, 1, 1])
    add("b4", "valores de 10^9: un grupo llena el último hotel", [1, 2, MAXX], [MAXX, 1, MAXX, 2, 1])
    add("b5", "el primer hotel que cabe está al final", [1, 1, 1, 1, 9], [2, 2, 1, 5, 5])
    for k in range(1, 5):
        n = r.randint(5, 40)
        add(f"r{k}", "chico al azar", [r.randint(1, 30) for _ in range(n)],
            [r.randint(1, 30) for _ in range(r.randint(5, 40))])
    n = MAXN
    add("g1", "n = m = 2·10^5, todas las piezas = 1: el grupo i va al hotel i (búsqueda lineal = O(nm))",
        [1] * n, [1] * n, " ".join(map(str, range(1, n + 1))) + "\n")
    n = 3 * 10**4
    h = [r.randint(1, 10**5) for _ in range(n)]
    add("g2", "n = m = 3·10^4 al azar", h, [r.randint(1, 10**5) for _ in range(n)])
    n = 2 * 10**4
    h = sorted(r.randint(1, MAXX) for _ in range(n))
    add("g3", "n = m = 2·10^4, hoteles crecientes y grupos grandes (cada uno va lejos)",
        h, [r.randint(MAXX // 2, MAXX) for _ in range(n)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
