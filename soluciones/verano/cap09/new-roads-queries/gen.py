"""CSES 2101 — New Roads Queries: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap09/new-roads-queries soluciones/verano/cap09/new-roads-queries/brute.py \
        soluciones/verano/cap09/new-roads-queries/gen.py

Ojo: el enunciado no dice qué responder si a = b, así que ningún caso trae consultas con a = b.
"""
import random
import sys

TITULO = "New Roads Queries"
URL = "https://cses.fi/problemset/task/2101"
TL = 1.0  # segundos
ML = 512  # MB

MAX = 2 * 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    n, m, q = _enteros(lineas[0])
    assert 1 <= n <= MAX and 1 <= m <= MAX and 1 <= q <= MAX, "n, m o q fuera de [1, 2·10^5]"
    assert len(lineas) == m + q + 2, f"se esperaban {m} caminos y {q} consultas"
    for i, ln in enumerate(lineas[1:-1]):
        a, b = _enteros(ln)
        assert 1 <= a <= n and 1 <= b <= n, f"ciudad fuera de [1, n] en {ln!r}"
        if i >= m:
            assert a != b, "consulta con a = b: el enunciado no define la respuesta, no la usamos"


def entrada(n, caminos, cons):
    return (f"{n} {len(caminos)} {len(cons)}\n" + "".join(f"{a} {b}\n" for a, b in caminos)
            + "".join(f"{a} {b}\n" for a, b in cons))


def respuesta(n, caminos, cons):
    """Otra idea que la referencia: fusión de componentes de chico a grande, cada una con su
    lista de consultas pendientes; una consulta se responde el día en que sus dos ciudades
    caen en la misma componente."""
    comp = list(range(n + 1))
    miembros = [[v] for v in range(n + 1)]
    pend = [[] for _ in range(n + 1)]
    res = [-1] * len(cons)
    for i, (a, b) in enumerate(cons):
        pend[a].append(i)
        pend[b].append(i)
    for d, (a, b) in enumerate(caminos, 1):
        x, y = comp[a], comp[b]
        if x == y:
            continue
        if len(miembros[x]) + len(pend[x]) < len(miembros[y]) + len(pend[y]):
            x, y = y, x
        for i in pend[y]:  # y es la chica: se vuelca en x
            if res[i] == -1:
                u, v = cons[i]
                if {comp[u], comp[v]} == {x, y}:
                    res[i] = d
        for v in miembros[y]:
            comp[v] = x
        miembros[x] += miembros[y]
        pend[x] += pend[y]
        miembros[y], pend[y] = [], []
    return "".join(f"{v}\n" for v in res)


def par(r, n):
    a = r.randint(1, n)
    b = r.randint(1, n - 1)
    return a, b + (b >= a)


def aleatorio(r):
    """Input al azar para el stress test (los caminos pueden repetirse o ser bucles)."""
    n = r.randint(2, r.choice([3, 6, 10]))
    m = r.randint(1, r.choice([3, 8, 15]))
    caminos = [(r.randint(1, n), r.randint(1, n)) for _ in range(m)]
    return entrada(n, caminos, [par(r, n) for _ in range(r.randint(1, 8))])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5 4 3\n1 2\n2 3\n1 3\n2 5\n1 3\n3 4\n3 5\n", "2\n-1\n4\n")]

    def add(nombre, desc, n, caminos, cons):
        c.append((nombre, desc, entrada(n, caminos, cons), respuesta(n, caminos, cons)))

    add("b1", "n = 2, un camino: día 1", 2, [(1, 2)], [(1, 2), (2, 1)])
    add("b2", "solo bucles y caminos repetidos: el día que cuenta es el primero útil", 3,
        [(1, 1), (2, 3), (2, 3), (3, 2), (1, 3)], [(1, 2), (2, 3), (3, 1)])
    add("b3", "n = 2 y solo un bucle: nunca se conectan (-1)", 2,
        [(1, 1)], [(1, 2)])
    add("b4", "la conexión llega por un camino largo armado al revés", 6,
        [(5, 6), (4, 5), (3, 4), (2, 3), (1, 2)], [(1, 6), (5, 6), (1, 2), (3, 6), (2, 4)])
    add("b5", "estrella: el día de cada par es el de la hoja más nueva", 6,
        [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6)], [(2, 3), (6, 2), (4, 5), (3, 4), (1, 6)])
    for k in range(1, 5):
        n = r.randint(5, 30)
        caminos = [(r.randint(1, n), r.randint(1, n)) for _ in range(r.randint(1, 2 * n))]
        add(f"r{k}", "chico al azar", n, caminos, [par(r, n) for _ in range(20)])
    # grandes: con n, m, q al máximo el input pesa ~5 MB, así que m y q van más chicos
    n, m = MAX, 6 * 10**4
    caminos = [(r.randint(1, n), r.randint(1, n)) for _ in range(m)]
    add("g1", "n = 2·10^5 (el máximo), m = q = 6·10^4 al azar (muchos -1)", n, caminos, [par(r, n) for _ in range(m)])
    n = 6 * 10**4
    orden = list(range(1, n + 1))
    r.shuffle(orden)
    caminos = [(orden[i], orden[i + 1]) for i in range(n - 1)]
    r.shuffle(caminos)
    add("g2", "n = 6·10^4: un camino largo construido en desorden, 6·10^4 consultas", n, caminos,
        [par(r, n) for _ in range(n)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
