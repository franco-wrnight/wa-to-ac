"""CSES 1133 — Tree Distances II: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap15/tree-distances-ii soluciones/verano/cap15/tree-distances-ii/brute.py \
        soluciones/verano/cap15/tree-distances-ii/gen.py
"""
import random
import sys

TITULO = "Tree Distances II"
URL = "https://cses.fi/problemset/task/1133"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5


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


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    lineas = lineas[:-1]
    (n,) = _enteros(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2·10^5]"
    assert len(lineas) == n, f"se esperaban {n - 1} aristas y hay {len(lineas) - 1}"
    aristas = []
    for ln in lineas[1:]:
        e = _enteros(ln)
        assert len(e) == 2, "cada arista son dos enteros"
        aristas.append(e)
    _es_arbol(n, aristas)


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


def entrada(n, aristas):
    return f"{n}\n" + "".join(f"{a} {b}\n" for a, b in aristas)


def respuesta(n, aristas):
    """Con enteros de Python: cada arista aporta, a la suma de v, el tamaño del lado que no tiene a v."""
    g = [[] for _ in range(n + 1)]
    for a, b in aristas:
        g[a].append(b)
        g[b].append(a)
    orden, par = [1], [0] * (n + 1)
    par[1] = -1
    for v in orden:
        for w in g[v]:
            if w != par[v]:
                par[w] = v
                orden.append(w)
    tam = [1] * (n + 1)
    for v in reversed(orden):
        if par[v] > 0:
            tam[par[v]] += tam[v]
    # contribución de la arista (v, par v): los nodos dentro del subárbol de v suman n - tam[v],
    # los de afuera suman tam[v]. Acumulamos "desde la raíz" lo que aporta cada arista del camino.
    total_afuera = sum(tam[v] for v in orden if par[v] > 0)  # suma para la raíz (nodo 1)
    res = [0] * (n + 1)
    res[1] = total_afuera
    for v in orden:
        if par[v] > 0:
            res[v] = res[par[v]] - tam[v] + (n - tam[v])
    return " ".join(map(str, res[1:])) + "\n"


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([3, 8, 30]))
    tipo = r.choice(["azar", "azar", "camino", "estrella", "oruga", "profundo"])
    return entrada(n, arbol(n, tipo, r))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "5\n1 2\n1 3\n3 4\n3 5\n", "6 9 5 8 8\n")]

    def add(nombre, desc, n, aristas):
        c.append((nombre, desc, entrada(n, aristas), respuesta(n, aristas)))

    add("b1", "n = 1: un solo nodo, sin aristas (la suma es 0)", 1, [])
    add("b2", "n = 2", 2, [(2, 1)])
    add("b3", "camino 1-2-...-6 en orden", 6, arbol(6, "camino", r, False))
    add("b4", "estrella con centro 1", 7, arbol(7, "estrella", r, False))
    add("b5", "estrella con centro al azar", 7, arbol(7, "estrella", r))
    add("b6", "escoba: camino largo con una estrella al final", 10, arbol(10, "escoba", r))
    add("b7", "árbol binario completo", 15, arbol(15, "binario", r))
    for k in range(1, 5):
        n = r.randint(5, 40)
        add(f"r{k}", "árbol chico al azar", n, arbol(n, r.choice(["azar", "oruga", "profundo"]), r))
    add("g1", "n = 2·10^5 al azar", MAXN, arbol(MAXN, "azar", r))
    add("g2", "n = 2·10^5 camino con 1 en un extremo: sumas ~2·10^10 (no caben en int) y "
        "recursión de profundidad n",
        MAXN, arbol(MAXN, "camino", r, False))
    add("g3", "n = 2·10^5 escoba mezclada (sumas grandes)", MAXN, arbol(MAXN, "escoba", r))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
