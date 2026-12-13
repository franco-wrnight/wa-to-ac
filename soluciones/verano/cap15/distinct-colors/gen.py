"""CSES 1139 — Distinct Colors: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap15/distinct-colors soluciones/verano/cap15/distinct-colors/brute.py \
        soluciones/verano/cap15/distinct-colors/gen.py
"""
import random
import sys

TITULO = "Distinct Colors"
URL = "https://cses.fi/problemset/task/1139"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
MAXC = 10**9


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
    assert len(lineas) == n + 1, f"se esperaban la línea de colores y {n - 1} aristas"
    col = _enteros(lineas[1])
    assert len(col) == n, f"se esperaban {n} colores y hay {len(col)}"
    assert all(1 <= x <= MAXC for x in col), "hay un c_i fuera de [1, 10^9]"
    aristas = []
    for ln in lineas[2:]:
        e = _enteros(ln)
        assert len(e) == 2, "cada arista son dos enteros"
        aristas.append(e)
    _es_arbol(n, aristas)


def entrada(col, aristas):
    return f"{len(col)}\n{' '.join(map(str, col))}\n" + "".join(f"{u} {v}\n" for u, v in aristas)


def respuesta(col, aristas):
    """Otra idea que la de ref: recorrido de Euler (cada subárbol es un rango) y contar valores
    distintos en rangos offline con un Fenwick (solo cuenta la última aparición de cada color)."""
    n = len(col)
    g = [[] for _ in range(n + 1)]
    for u, v in aristas:
        g[u].append(v)
        g[v].append(u)
    tin, tout = [0] * (n + 1), [0] * (n + 1)
    seq, t = [], 0
    pila, visto = [(1, False)], [False] * (n + 1)
    while pila:
        v, salida = pila.pop()
        if salida:
            tout[v] = t - 1
            continue
        visto[v] = True
        tin[v] = t
        seq.append(col[v - 1])
        t += 1
        pila.append((v, True))
        for w in g[v]:
            if not visto[w]:
                pila.append((w, False))
    por_fin = [[] for _ in range(n)]
    for v in range(1, n + 1):
        por_fin[tout[v]].append(v)
    bit = [0] * (n + 1)

    def suma(i):  # prefijo [0, i]
        s, i = 0, i + 1
        while i > 0:
            s += bit[i]
            i -= i & -i
        return s

    def sumar(i, d):
        i += 1
        while i <= n:
            bit[i] += d
            i += i & -i

    ultimo, res = {}, [0] * (n + 1)
    for i, x in enumerate(seq):
        if x in ultimo:
            sumar(ultimo[x], -1)
        ultimo[x] = i
        sumar(i, 1)
        for v in por_fin[i]:
            res[v] = suma(i) - (suma(tin[v] - 1) if tin[v] > 0 else 0)
    return " ".join(map(str, res[1:])) + "\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 8, 30]))
    tipo = r.choice(["azar", "azar", "camino", "estrella", "oruga", "profundo", "binario"])
    tope = r.choice([1, 2, 4, n, MAXC])
    return entrada([r.randint(1, tope) for _ in range(n)], arbol(n, tipo, r))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n2 3 2 2 1\n1 2\n1 3\n3 4\n3 5\n", "3 1 2 1 1\n")]

    def add(nombre, desc, col, aristas):
        c.append((nombre, desc, entrada(col, aristas), respuesta(col, aristas)))

    add("b1", "n = 1", [MAXC], [])
    add("b2", "todos del mismo color", [7] * 6, arbol(6, "azar", r))
    add("b3", "todos distintos: la respuesta es el tamaño del subárbol", list(range(1, 9)),
        arbol(8, "azar", r))
    add("b4", "colores hasta 10^9 (no sirve un arreglo indexado por color)",
        [MAXC, 1, MAXC, 999999999, 1, 5], arbol(6, "azar", r))
    add("b5", "aristas con el hijo antes que el padre: la raíz es 1", [1, 2, 3, 1, 2],
        [(2, 1), (3, 2), (4, 3), (5, 4)])
    for k in range(1, 5):
        n = r.randint(5, 40)
        add(f"r{k}", "árbol chico al azar", [r.randint(1, 5) for _ in range(n)],
            arbol(n, r.choice(["azar", "oruga", "profundo"]), r))
    add("g1", "n = 2·10^5 al azar, 1000 colores", [r.randint(1, 1000) for _ in range(MAXN)],
        arbol(MAXN, "azar", r))
    add("g2", "n = 2·10^5 camino desde la raíz, todos distintos hasta 10^9 (recursión de "
        "profundidad n; fusionar sin small to large es cuadrático)",
        r.sample(range(1, MAXC + 1), MAXN), arbol(MAXN, "camino", r, False))
    add("g3", "n = 2·10^5 escoba (camino y estrella), colores al azar hasta 10^9",
        [r.randint(1, MAXC) for _ in range(MAXN)], arbol(MAXN, "escoba", r))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
