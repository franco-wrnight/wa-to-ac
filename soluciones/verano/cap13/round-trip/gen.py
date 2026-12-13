"""CSES 1669 — Round Trip: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap13/round-trip soluciones/verano/cap13/round-trip/brute.py \
        soluciones/verano/cap13/round-trip/gen.py
Hay varios ciclos válidos: ./cses test usa checker.py.
"""
import random
import sys

TITULO = "Round Trip"
URL = "https://cses.fi/problemset/task/1669"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**5
MAXM = 2 * 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    t = _enteros(lineas[0])
    assert len(t) == 2, "la primera línea debe tener n y m"
    n, m = t
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^5]"
    assert 1 <= m <= MAXM, f"m = {m} fuera de [1, 2·10^5]"
    assert len(lineas) == m + 2, f"se esperaban {m} caminos y hay {len(lineas) - 2}"
    vistos = set()
    for i in range(1, m + 1):
        e = _enteros(lineas[i])
        assert len(e) == 2, f"línea {i + 1}: se esperaban 2 números"
        a, b = e
        assert 1 <= a <= n and 1 <= b <= n, f"línea {i + 1}: ciudad fuera de [1, n]"
        assert a != b, f"línea {i + 1}: camino de una ciudad a sí misma"
        par = (min(a, b), max(a, b))
        assert par not in vistos, f"línea {i + 1}: camino repetido {a}-{b}"
        vistos.add(par)


def entrada(n, aristas):
    return f"{n} {len(aristas)}\n" + "".join(f"{a} {b}\n" for a, b in aristas)


def ciclo(c):
    """Salida para un ciclo conocido c (lista de ciudades sin repetir la primera)."""
    return f"{len(c) + 1}\n{' '.join(map(str, c + [c[0]]))}\n"


def al_azar(r, n, m):
    aristas = set()
    while len(aristas) < m:
        a, b = r.randint(1, n), r.randint(1, n)
        if a != b:
            aristas.add((min(a, b), max(a, b)))
    res = [(a, b) if r.random() < 0.5 else (b, a) for a, b in aristas]
    r.shuffle(res)
    return res


def arbol(r, n):
    """Árbol al azar con las etiquetas revueltas: no tiene ciclos."""
    et = list(range(1, n + 1))
    r.shuffle(et)
    return [(et[i], et[r.randrange(i)]) for i in range(1, n)]


def camino_en_arbol(n, aristas, x, y):
    """Las ciudades del camino de x a y en el árbol (BFS con padre)."""
    adj = [[] for _ in range(n + 1)]
    for a, b in aristas:
        adj[a].append(b)
        adj[b].append(a)
    padre = [0] * (n + 1)
    padre[x] = x
    cola = [x]
    for u in cola:
        for v in adj[u]:
            if not padre[v]:
                padre[v] = u
                cola.append(v)
    res = [y]
    while res[-1] != x:
        res.append(padre[res[-1]])
    return res


def aleatorio(r):
    """Input al azar para el stress test (grafos chicos; a veces bosques, sin ciclo)."""
    n = r.randint(2, 7)
    if r.random() < 0.3:
        a = arbol(r, n)
        return entrada(n, a[:max(1, r.randint(len(a) // 2, len(a)))])
    m = r.randint(1, min(n * (n - 1) // 2, r.choice([3, 6, 12])))
    return entrada(n, al_azar(r, n, m))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5 6\n1 3\n1 2\n5 3\n1 5\n2 4\n4 5\n", "4\n3 5 1 3\n")]

    def add(nombre, desc, n, aristas, esp=None):
        c.append((nombre, desc, entrada(n, aristas), esp))

    add("b1", "n = 2 con un camino: ir y volver por el mismo no vale", 2, [(1, 2)], "IMPOSSIBLE\n")
    add("b2", "triángulo: el ciclo más chico posible", 3, [(1, 2), (2, 3), (3, 1)], ciclo([1, 2, 3]))
    add("b3", "camino 1-2-3-4: IMPOSSIBLE", 4, [(1, 2), (2, 3), (3, 4)], "IMPOSSIBLE\n")
    add("b4", "el ciclo está en otro componente, lejos de la ciudad 1", 7,
        [(1, 2), (2, 3), (5, 6), (6, 7), (7, 5)], ciclo([5, 6, 7]))
    add("b5", "bosque con varios árboles: IMPOSSIBLE", 8, [(1, 2), (3, 4), (4, 5), (6, 7), (6, 8)],
        "IMPOSSIBLE\n")
    for k in range(1, 5):
        n = r.randint(4, 7)
        add(f"r{k}", "chico al azar", n, al_azar(r, n, r.randint(2, n)))
    add("g1", "n = 3·10^4, árbol al azar: IMPOSSIBLE", 3 * 10**4, arbol(r, 3 * 10**4), "IMPOSSIBLE\n")
    et = list(range(1, MAXN + 1))
    r.shuffle(et)
    aristas = list(zip(et, et[1:])) + [(et[-1], et[0])]
    r.shuffle(aristas)
    add("g2", "n = 10^5, un solo ciclo que pasa por todas las ciudades (DFS muy profundo)",
        MAXN, aristas, ciclo(et))
    a = arbol(r, MAXN)
    usadas = {frozenset(e) for e in a}
    while True:
        x, y = r.sample(range(1, MAXN + 1), 2)
        if frozenset((x, y)) not in usadas:
            break
    add("g3", "n = 10^5, árbol al azar más un camino extra: un solo ciclo, largo y escondido",
        MAXN, a + [(x, y)], ciclo(camino_en_arbol(MAXN, a, x, y)))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
