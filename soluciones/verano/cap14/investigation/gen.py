"""CSES 1202 — Investigation: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap14/investigation soluciones/verano/cap14/investigation/brute.py \
        soluciones/verano/cap14/investigation/gen.py
"""
import random
import sys

TITULO = "Investigation"
URL = "https://cses.fi/problemset/task/1202"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**5
MAXM = 2 * 10**5
MAXC = 10**9
MOD = 10**9 + 7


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
    assert len(lineas) == m + 2, f"se esperaban {m} vuelos y hay {len(lineas) - 2}"
    adj = [[] for _ in range(n + 1)]
    for i in range(1, m + 1):
        e = _enteros(lineas[i])
        assert len(e) == 3, f"línea {i + 1}: se esperaban 3 números"
        a, b, c = e
        assert 1 <= a <= n and 1 <= b <= n, f"línea {i + 1}: ciudad fuera de [1, n]"
        assert 1 <= c <= MAXC, f"línea {i + 1}: precio fuera de [1, 10^9]"
        adj[a].append(b)
    vis = [False] * (n + 1)
    vis[1] = True
    pila = [1]
    while pila:
        for v in adj[pila.pop()]:
            if not vis[v]:
                vis[v] = True
                pila.append(v)
    assert vis[n], "el enunciado garantiza que se puede llegar de 1 a n"


def entrada(n, E):
    return f"{n} {len(E)}\n" + "".join(f"{a} {b} {c}\n" for a, b, c in E)


def al_azar(r, n, m, tope_c):
    """Garantiza un camino de 1 a n y completa con vuelos al azar (precios chicos = muchos empates)."""
    medio = r.sample(range(2, n), r.randint(0, min(n - 2, 4)))
    cad = [1] + medio + [n]
    E = [(x, y, r.randint(1, tope_c)) for x, y in zip(cad, cad[1:])]
    while len(E) < m:
        E.append((r.randint(1, n), r.randint(1, n), r.randint(1, tope_c)))
    r.shuffle(E)
    return E


def aleatorio(r):
    """Input al azar para el stress test (grafos chicos)."""
    n = r.randint(2, 7)
    return entrada(n, al_azar(r, n, r.randint(n, 14), r.choice([1, 2, 4, MAXC])))


def diamantes(k, c, revolver=None):
    """k eslabones h_i → h_{i+1}: directo con precio 2c, o por un nodo intermedio con c + c.
    Rutas mínimas: 2^k, todas de precio 2ck, con entre k y 2k vuelos. Total 2k + 1 ciudades."""
    n = 2 * k + 1
    hubs = list(range(1, k + 2))  # h_0 = 1 ... h_k = k + 1, después se renombra h_k como n
    et = {v: v for v in range(1, n + 1)}
    et[k + 1], et[n] = n, k + 1
    E = []
    for i in range(k):
        h, h2, mid = hubs[i], hubs[i + 1], k + 2 + i
        E += [(et[h], et[h2], 2 * c), (et[h], et[mid], c), (et[mid], et[h2], c)]
    if revolver:
        revolver.shuffle(E)
    return n, E


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 5\n1 4 5\n1 2 4\n2 4 5\n1 3 2\n3 4 3\n", "5 2 1 2\n")]

    def add(nombre, desc, n, E, esp=None):
        c.append((nombre, desc, entrada(n, E), esp))

    add("b1", "n = 2, un vuelo", 2, [(1, 2, 7)], "7 1 1 1\n")
    add("b2", "dos vuelos idénticos 1 → 2: son dos rutas distintas", 2, [(1, 2, 3), (1, 2, 3)], "3 2 1 1\n")
    add("b3", "la ruta con más vuelos es tan barata como la directa", 3,
        [(1, 3, 2), (1, 2, 1), (2, 3, 1)], "2 2 1 2\n")
    add("b4", "una ruta barata pero con más vuelos no cuenta si cuesta más", 3,
        [(1, 3, 2), (1, 2, 1), (2, 3, 2)], "2 1 1 1\n")
    n, E = diamantes(5, 1)
    add("b5", "5 diamantes: 32 rutas mínimas de entre 5 y 10 vuelos", n, E, "10 32 5 10\n")
    for k in range(1, 6):
        n = r.randint(4, 7)
        add(f"r{k}", "chico al azar con muchos empates", n, al_azar(r, n, r.randint(n, 14), 3))
    k = 30
    n, E = diamantes(k, MAXC // 2, r)
    add("b6", "30 diamantes: 2^30 rutas, más que 10^9+7 (hay que tomar módulo)", n, E,
        f"{2 * k * (MAXC // 2)} {2**k % MOD} {k} {2 * k}\n")
    k = (MAXN - 1) // 2
    n, E = diamantes(k, MAXC // 2, r)
    add("g1", f"{k} diamantes de precio 10^9: 2^{k} rutas mínimas, precio ~5·10^13", n, E,
        f"{2 * k * (MAXC // 2)} {pow(2, k, MOD)} {k} {2 * k}\n")
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
