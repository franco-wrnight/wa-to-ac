"""CSES 1666 — Building Roads: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap13/building-roads soluciones/verano/cap13/building-roads/brute.py \
        soluciones/verano/cap13/building-roads/gen.py
Hay varias respuestas válidas: ./cses test usa checker.py.
"""
import random
import sys

TITULO = "Building Roads"
URL = "https://cses.fi/problemset/task/1666"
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


def componentes(n, aristas):
    padre = list(range(n + 1))

    def raiz(x):
        while padre[x] != x:
            padre[x] = padre[padre[x]]
            x = padre[x]
        return x

    for a, b in aristas:
        padre[raiz(a)] = raiz(b)
    return len({raiz(v) for v in range(1, n + 1)})


def respuesta(n, aristas):
    """Solo k: el checker no usa más de la salida esperada."""
    return f"{componentes(n, aristas) - 1}\n"


def al_azar(r, n, m):
    aristas = set()
    while len(aristas) < m:
        a, b = r.randint(1, n), r.randint(1, n)
        if a != b:
            aristas.add((min(a, b), max(a, b)))
    res = [(a, b) if r.random() < 0.5 else (b, a) for a, b in aristas]
    r.shuffle(res)
    return res


def aleatorio(r):
    """Input al azar para el stress test (grafos chicos)."""
    n = r.randint(2, 9)
    m = r.randint(1, min(n * (n - 1) // 2, r.choice([2, 5, 12])))
    return entrada(n, al_azar(r, n, m))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 2\n1 2\n3 4\n", "1\n2 3\n")]

    def add(nombre, desc, n, aristas):
        c.append((nombre, desc, entrada(n, aristas), respuesta(n, aristas)))

    add("b1", "n = 2 ya conectado: 0 caminos", 2, [(1, 2)])
    add("b2", "n = 5 con un solo camino: 3 caminos nuevos", 5, [(4, 2)])
    add("b3", "ciudades aisladas al final", 6, [(1, 2), (2, 3), (3, 1)])
    add("b4", "la ciudad 1 aislada", 4, [(2, 3), (3, 4)])
    for k in range(1, 5):
        n = r.randint(5, 15)
        add(f"r{k}", "chico al azar", n, al_azar(r, n, r.randint(1, n)))
    add("g1", "n = m = 10^5 al azar (un componente gigante y miles chicos)", MAXN, al_azar(r, MAXN, MAXN))
    add("g2", "n = 10^5, m = 1: hay que construir 99998 caminos", MAXN, [(1, MAXN)])
    camino = list(range(1, MAXN + 1))
    r.shuffle(camino)
    add("g3", "n = 10^5, un solo camino largo con los nodos revueltos: DFS recursivo profundo",
        MAXN, list(zip(camino, camino[1:])))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
