"""Codeforces 1092F — Tree with Maximum Cost: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap15/tree-with-maximum-cost \
        soluciones/verano/cap15/tree-with-maximum-cost/brute.py \
        soluciones/verano/cap15/tree-with-maximum-cost/gen.py
"""
import random
import sys

TITULO = "Tree with Maximum Cost"
URL = "https://codeforces.com/problemset/problem/1092/F"
TL = 2.0  # segundos
ML = 256  # MB

MAXN = 2 * 10**5
MAXA = 2 * 10**5


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def _es_arbol(n, aristas):
    padre = list(range(n + 1))

    def raiz(x):
        while padre[x] != x:
            padre[x] = padre[padre[x]]
            x = padre[x]
        return x

    for a, b in aristas:
        assert 1 <= a <= n and 1 <= b <= n, f"arista ({a}, {b}) fuera de [1, n]"
        assert a != b, f"arista ({a}, {a}) es un lazo"
        ra, rb = raiz(a), raiz(b)
        assert ra != rb, "las aristas forman un ciclo: no es un árbol"
        padre[ra] = rb


def padres(n, tipo, r):
    """par[i] para i = 1..n-1 (0-indexado), con par[i] < i."""
    if tipo == "azar":
        return [None] + [r.randrange(i) for i in range(1, n)]
    if tipo == "camino":
        return [None] + [i - 1 for i in range(1, n)]
    if tipo == "estrella":
        return [None] + [0] * (n - 1)
    if tipo == "binario":
        return [None] + [(i - 1) // 2 for i in range(1, n)]
    if tipo == "oruga":  # columna de n/2 nodos y una hoja colgando de cada uno
        k = max(1, n // 2)
        return [None] + [i - 1 if i < k else r.randrange(k) for i in range(1, n)]
    if tipo == "profundo":
        return [None] + [r.randint(max(0, i - 3), i - 1) for i in range(1, n)]
    if tipo == "escoba":  # camino largo y una estrella al final
        k = max(1, n // 2)
        return [None] + [i - 1 if i < k else k - 1 for i in range(1, n)]
    raise ValueError(tipo)


def arbol(n, tipo, r, mezclar=True):
    par = padres(n, tipo, r)
    perm = list(range(1, n + 1))
    if mezclar:
        r.shuffle(perm)
    aristas = []
    for i in range(1, n):
        a, b = perm[i], perm[par[i]]
        aristas.append((a, b) if r.random() < 0.5 else (b, a))
    if mezclar:
        r.shuffle(aristas)
    return aristas


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    lineas = lineas[:-1]
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    assert len(lineas) == n + 1, f"se esperaban la línea de a_i y {n - 1} aristas"
    a = _enteros(lineas[1])
    assert len(a) == n, f"se esperaban {n} valores a_i y hay {len(a)}"
    assert all(1 <= x <= MAXA for x in a), "hay un a_i fuera de [1, 2·10^5]"
    aristas = []
    for ln in lineas[2:]:
        e = _enteros(ln)
        assert len(e) == 2, "cada arista son dos enteros"
        aristas.append(e)
    _es_arbol(n, aristas)


def entrada(a, aristas):
    return f"{len(a)}\n{' '.join(map(str, a))}\n" + "".join(f"{u} {v}\n" for u, v in aristas)


def respuesta(a, aristas):
    """Con enteros de Python: costo desde el nodo 1 y luego mover la raíz arista por arista."""
    n = len(a)
    g = [[] for _ in range(n + 1)]
    for u, v in aristas:
        g[u].append(v)
        g[v].append(u)
    orden, par, dep = [1], [0] * (n + 1), [0] * (n + 1)
    par[1] = -1
    for v in orden:
        for w in g[v]:
            if w != par[v]:
                par[w] = v
                dep[w] = dep[v] + 1
                orden.append(w)
    peso = [0] + a[:]
    for v in reversed(orden):
        if par[v] > 0:
            peso[par[v]] += peso[v]
    total = sum(a)
    costo = [0] * (n + 1)
    costo[1] = sum(dep[v] * a[v - 1] for v in range(1, n + 1))
    for v in orden:
        if par[v] > 0:
            # al pasar la raíz de par[v] a v, el subárbol de v se acerca 1 y el resto se aleja 1
            costo[v] = costo[par[v]] - peso[v] + (total - peso[v])
    return f"{max(costo[1:])}\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 8, 30]))
    tipo = r.choice(["azar", "azar", "camino", "estrella", "oruga", "profundo"])
    tope = r.choice([3, 20, MAXA])
    return entrada([r.randint(1, tope) for _ in range(n)], arbol(n, tipo, r))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "primer ejemplo del enunciado",
          "8\n9 4 1 7 10 1 6 5\n1 2\n2 3\n1 4\n1 5\n5 6\n5 7\n5 8\n", "121\n"),
         ("ex2", "segundo ejemplo del enunciado (n = 1)", "1\n1337\n", "0\n")]

    def add(nombre, desc, a, aristas):
        c.append((nombre, desc, entrada(a, aristas), respuesta(a, aristas)))

    add("b1", "n = 2", [5, 3], [(1, 2)])
    add("b2", "camino con pesos iguales: conviene un extremo", [1] * 6, arbol(6, "camino", r, False))
    add("b3", "estrella: conviene una hoja, no el centro", [2] * 7, arbol(7, "estrella", r))
    add("b4", "un nodo muy pesado: la mejor raíz es la más lejana a él",
        [MAXA, 1, 1, 1, 1, 1], [(1, 2), (2, 3), (3, 4), (1, 5), (5, 6)])
    add("b5", "valores máximos en un camino", [MAXA] * 10, arbol(10, "camino", r))
    for k in range(1, 5):
        n = r.randint(5, 40)
        add(f"r{k}", "árbol chico al azar", [r.randint(1, 100) for _ in range(n)],
            arbol(n, r.choice(["azar", "oruga", "profundo"]), r))
    add("g1", "n = 2·10^5 al azar, a_i al azar", [r.randint(1, MAXA) for _ in range(MAXN)],
        arbol(MAXN, "azar", r))
    add("g2", "n = 2·10^5 camino con 1 en un extremo y a_i = 2·10^5: costo ~4·10^15 "
        "(no cabe en int; recursión de profundidad n)", [MAXA] * MAXN, arbol(MAXN, "camino", r, False))
    add("g3", "n = 2·10^5 escoba mezclada, a_i al azar", [r.randint(1, MAXA) for _ in range(MAXN)],
        arbol(MAXN, "escoba", r))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
