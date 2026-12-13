"""CSES 2193 — Polygon Lattice Points: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap18/polygon-lattice-points \
        soluciones/verano/cap18/polygon-lattice-points/brute.py \
        soluciones/verano/cap18/polygon-lattice-points/gen.py
"""
import math
import random
import sys

TITULO = "Polygon Lattice Points"
URL = "https://cses.fi/problemset/task/2193"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**5
MAXC = 10**9


def _entero(x):
    assert x == str(int(x)) and x != "-0", f"entero mal escrito: {x[:20]!r}"
    return int(x)


def _cruz(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def _se_tocan(a, b, c, d):
    """¿Los segmentos cerrados ab y cd comparten algún punto?"""
    def sobre(p, q, r):  # r colineal con pq: ¿está en el segmento?
        return min(p[0], q[0]) <= r[0] <= max(p[0], q[0]) and min(p[1], q[1]) <= r[1] <= max(p[1], q[1])
    d1, d2, d3, d4 = _cruz(c, d, a), _cruz(c, d, b), _cruz(a, b, c), _cruz(a, b, d)
    if ((d1 > 0) != (d2 > 0) and d1 != 0 and d2 != 0) and ((d3 > 0) != (d4 > 0) and d3 != 0 and d4 != 0):
        return True
    return (d1 == 0 and sobre(c, d, a)) or (d2 == 0 and sobre(c, d, b)) or \
           (d3 == 0 and sobre(a, b, c)) or (d4 == 0 and sobre(a, b, d))


def _simple_cuadratico(P):
    """Polígono simple: lados no consecutivos disjuntos y consecutivos que solo comparten el
    vértice (sin volver sobre sí mismos), área no nula."""
    n = len(P)
    L = [(P[i], P[(i + 1) % n]) for i in range(n)]
    for i in range(n):
        a, b = L[i]
        if a == b:
            return False
        # consecutivo: el siguiente lado no puede doblar 180° sobre este
        c = P[(i + 2) % n]
        if _cruz(a, b, c) == 0 and (c[0] - b[0]) * (a[0] - b[0]) + (c[1] - b[1]) * (a[1] - b[1]) > 0:
            return False
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            if _se_tocan(a, b, *L[j]):
                return False
    return True


def _estrellado(P, c):
    """Simple si es estrellado respecto de c: cada lado gira estrictamente en el mismo sentido
    alrededor de c y la vuelta completa es una sola (O(n), exacto)."""
    n = len(P)
    sgn = None
    for i in range(n):
        cr = _cruz(c, P[i], P[(i + 1) % n])
        if cr == 0:
            return False
        s = cr > 0
        if sgn is None:
            sgn = s
        elif s != sgn:
            return False
    Q = P if sgn else P[::-1]
    # contar cuántas veces el ángulo (medido desde el eje +x en c) "da la vuelta"
    def mitad(p):
        dx, dy = p[0] - c[0], p[1] - c[1]
        return 0 if dy > 0 or (dy == 0 and dx > 0) else 1
    vueltas = 0
    for i in range(n):
        a, b = Q[i], Q[(i + 1) % n]
        ha, hb = mitad(a), mitad(b)
        if ha > hb:
            vueltas += 1
    return vueltas == 1


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    assert lineas[0].isdigit(), f"n mal escrito: {lineas[0]!r}"
    n = _entero(lineas[0])
    assert 3 <= n <= MAXN, f"n = {n} fuera de [3, 10^5]"
    assert len(lineas) == n + 2, f"se esperaban {n} vértices"
    P = []
    for ln in lineas[1:-1]:
        t = ln.split(" ")
        assert len(t) == 2, f"línea mal escrita: {ln!r}"
        x, y = map(_entero, t)
        assert -MAXC <= x <= MAXC and -MAXC <= y <= MAXC, "coordenada fuera de [-10^9, 10^9]"
        P.append((x, y))
    if n <= 300:
        assert _simple_cuadratico(P), "el polígono no es simple"
    else:
        # los grandes se generan estrellados respecto del origen
        assert _estrellado(P, (0, 0)), "polígono grande no estrellado respecto de (0,0): no sé validarlo"


def entrada(P):
    return f"{len(P)}\n" + "".join(f"{x} {y}\n" for x, y in P)


def respuesta(P):
    n = len(P)
    a2 = abs(sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)))
    b = sum(math.gcd(P[(i + 1) % n][0] - P[i][0], P[(i + 1) % n][1] - P[i][1]) for i in range(n))
    return f"{(a2 - b + 2) // 2} {b}\n"


def estrellado(r, n, R, centro=(0, 0)):
    """n puntos con ángulos distintos alrededor de `centro`, ordenados por ángulo."""
    pts = {}
    while len(pts) < n:
        x, y = r.randint(-R, R), r.randint(-R, R)
        if (x, y) == (0, 0):
            continue
        g = math.gcd(x, y)
        pts.setdefault((x // g, y // g), (x, y))  # una sola por dirección
    P = sorted(pts.values(), key=lambda p: math.atan2(p[1], p[0]))
    P = [(x + centro[0], y + centro[1]) for x, y in P]
    if r.random() < 0.5:
        P.reverse()
    k = r.randrange(n)
    return P[k:] + P[:k]


def aleatorio(r):
    """Polígono simple chico: estrellado, o una permutación al azar que resulte simple."""
    while True:
        n = r.randint(3, 7)
        R = r.choice([2, 4, 8])
        if r.random() < 0.5:
            P = [(r.randint(-R, R), r.randint(-R, R)) for _ in range(n)]
        else:
            c = (r.randint(-3, 3), r.randint(-3, 3))
            P = estrellado(r, n, R, c)
        if len(set(P)) == n and _simple_cuadratico(P):
            return entrada(P)


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4\n1 1\n5 3\n3 5\n1 4\n", "6 8\n")]

    def add(nombre, desc, P):
        c.append((nombre, desc, entrada(P), respuesta(P)))

    add("b1", "triángulo mínimo (área 1/2): 0 adentro, 3 en el borde", [(0, 0), (1, 0), (0, 1)])
    add("b2", "cuadrado 2x2 en sentido horario", [(0, 0), (0, 2), (2, 2), (2, 0)])
    add("b3", "vértices colineales en un lado", [(0, 0), (2, 0), (4, 0), (4, 4), (0, 4)])
    add("b4", "polígono no convexo (forma de L)", [(0, 0), (6, 0), (6, 2), (2, 2), (2, 6), (0, 6)])
    add("b5", "triángulo flaco: lados con gcd 1 y 2", [(0, 0), (10, 1), (20, 3)])
    M = MAXC
    add("b6", "cuadrado [-10^9, 10^9]^2: el doble del área es 8·10^18 (justo bajo el límite de long long)",
        [(-M, -M), (M, -M), (M, M), (-M, M)])
    add("b7", "triángulo enorme con lados de gcd 1", [(-M, -M), (M, -M + 1), (-M + 1, M)])
    for k in range(1, 5):
        add(f"r{k}", "estrellado chico al azar", estrellado(r, r.randint(5, 12), 10))
    add("g1", "n = 7·10^4 estrellado al azar con coordenadas hasta 10^9", estrellado(r, 70000, MAXC))
    add("g2", "n = 10^5 estrellado con coordenadas hasta 10^3 (muchos puntos en los lados)",
        estrellado(r, MAXN, 1000))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
