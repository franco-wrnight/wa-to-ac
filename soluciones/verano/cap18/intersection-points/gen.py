"""CSES 1740 — Intersection Points: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap18/intersection-points \
        soluciones/verano/cap18/intersection-points/brute.py \
        soluciones/verano/cap18/intersection-points/gen.py
"""
import bisect
import random
import sys
from collections import defaultdict

TITULO = "Intersection Points"
URL = "https://cses.fi/problemset/task/1740"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**5
MAXC = 10**6


def _entero(x):
    assert x == str(int(x)) and x != "-0", f"entero mal escrito: {x[:20]!r}"
    return int(x)


def _problemas(S):
    """Revisa las garantías del enunciado en O(n log n): segmentos paralelos que se toquen y
    extremos que caigan sobre otro segmento. Devuelve un mensaje o None."""
    hor = defaultdict(list)  # y -> [(x1, x2)]
    ver = defaultdict(list)  # x -> [(y1, y2)]
    for x1, y1, x2, y2 in S:
        if y1 == y2:
            hor[y1].append((x1, x2))
        else:
            ver[x1].append((y1, y2))
    for dic in (hor, ver):
        for k, iv in dic.items():
            iv.sort()
            for (a1, b1), (a2, b2) in zip(iv, iv[1:]):
                if a2 <= b1:
                    return f"segmentos paralelos que se tocan en la recta {k}"
    hs = {y: ([a for a, _ in iv], [b for _, b in iv]) for y, iv in hor.items()}
    vs = {x: ([a for a, _ in iv], [b for _, b in iv]) for x, iv in ver.items()}

    def sobre(dic, linea, pos):
        if linea not in dic:
            return False
        ini, fin = dic[linea]
        i = bisect.bisect_right(ini, pos) - 1
        return i >= 0 and fin[i] >= pos

    for x1, y1, x2, y2 in S:
        for px, py in ((x1, y1), (x2, y2)):
            if y1 == y2 and sobre(vs, px, py):
                return f"el extremo ({px}, {py}) cae sobre un segmento vertical"
            if x1 == x2 and sobre(hs, py, px):
                return f"el extremo ({px}, {py}) cae sobre un segmento horizontal"
    return None


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    assert lineas[0].isdigit(), f"n mal escrito: {lineas[0]!r}"
    n = _entero(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^5]"
    assert len(lineas) == n + 2, f"se esperaban {n} segmentos"
    S = []
    for ln in lineas[1:-1]:
        t = ln.split(" ")
        assert len(t) == 4, f"línea mal escrita: {ln!r}"
        x1, y1, x2, y2 = map(_entero, t)
        assert -MAXC <= x1 <= x2 <= MAXC and -MAXC <= y1 <= y2 <= MAXC, f"coordenadas inválidas: {ln!r}"
        assert (x1, y1) != (x2, y2), "segmento de largo 0"
        assert x1 == x2 or y1 == y2, "segmento que no es horizontal ni vertical"
        S.append((x1, y1, x2, y2))
    p = _problemas(S)
    assert p is None, p


def entrada(S):
    return f"{len(S)}\n" + "".join(f"{a} {b} {c} {d}\n" for a, b, c, d in S)


def respuesta(S):
    """Barrido en Python con bisect sobre las y activas ordenadas (O(n·activos) en el peor caso,
    rápido en los grandes que generamos)."""
    ev = []
    for x1, y1, x2, y2 in S:
        if y1 == y2:
            ev.append((x1, 0, y1, 0))
            ev.append((x2, 2, y1, 0))
        else:
            ev.append((x1, 1, y1, y2))
    ev.sort()
    act = []
    tot = 0
    for x, t, a, b in ev:
        if t == 0:
            bisect.insort(act, a)
        elif t == 2:
            act.pop(bisect.bisect_left(act, a))
        else:
            tot += bisect.bisect_right(act, b) - bisect.bisect_left(act, a)
    return f"{tot}\n"


def al_azar(r, n, R):
    """Segmentos al azar que cumplen las garantías (rechazo, O(n^2): solo para n chico)."""
    S = []
    intentos = 0
    while len(S) < n and intentos < 50 * n:
        intentos += 1
        a, b = r.randint(-R, R), r.randint(-R, R)
        L = r.randint(1, R)
        seg = (a, b, a + L, b) if r.random() < 0.5 else (a, b, a, b + L)
        if max(map(abs, seg)) > MAXC:
            continue
        if _problemas(S + [seg]) is None:
            S.append(seg)
    return S


def grande(r, nh, nv, R, L):
    """Paridad: horizontales con y impar y x pares; verticales con x impar e y pares.
    Así ningún extremo cae sobre otro segmento; las y (o x) distintas evitan paralelos que se toquen."""
    ys = r.sample(range(-R // 2, R // 2), nh)
    xs = r.sample(range(-R // 2, R // 2), nv)
    S = []
    for y in ys:
        x1 = 2 * r.randint(-R // 2, R // 2 - 1)
        x2 = min(x1 + 2 * r.randint(1, L), 2 * (R // 2))
        S.append((x1, 2 * y + 1, x2, 2 * y + 1))
    for x in xs:
        y1 = 2 * r.randint(-R // 2, R // 2 - 1)
        y2 = min(y1 + 2 * r.randint(1, L), 2 * (R // 2))
        S.append((2 * x + 1, y1, 2 * x + 1, y2))
    r.shuffle(S)
    return S


def aleatorio(r):
    """Input al azar para el stress test."""
    return entrada(al_azar(r, r.randint(1, r.choice([3, 10, 25])), r.choice([3, 6, 20])))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3\n2 3 7 3\n3 1 3 5\n6 2 6 6\n", "2\n")]

    def add(nombre, desc, S, esp=None):
        c.append((nombre, desc, entrada(S), esp or respuesta(S)))

    M = MAXC
    add("b1", "n = 1", [(-M, 0, M, 0)])
    add("b2", "una cruz que usa todo el rango", [(-M, 0, M, 0), (0, -M, 0, M)])
    add("b3", "solo horizontales: 0", [(0, 1, 5, 1), (6, 1, 9, 1), (0, 2, 9, 2)])
    add("b4", "vertical que pasa justo al lado del extremo de una horizontal", [(0, 0, 5, 0), (6, -3, 6, 3), (5, 1, 5, 4)])
    add("b5", "grilla 3x3: 9 cruces", [(0, y, 10, y) for y in (2, 5, 8)] + [(x, 0, x, 10) for x in (1, 4, 7)])
    for k in range(1, 5):
        add(f"r{k}", "chico al azar", al_azar(r, r.randint(5, 25), 15))
    k, R = 46341, 50000  # 46341^2 = 2 147 488 281 > 2^31 - 1
    H = [(-R, y, R, y) for y in r.sample(range(-R + 1, R), k)]
    V = [(x, -R, x, R) for x in r.sample(range(-R + 1, R), k)]
    S = H + V
    r.shuffle(S)
    add("g1", "46 341 horizontales x 46 341 verticales que se cruzan todas: 2 147 488 281 > 2^31 - 1",
        S, f"{k * k}\n")
    add("g2", "n = 2·10^4 al azar, coordenadas hasta 10^6 y largos hasta 10^5",
        grande(r, 10000, 10000, MAXC, 50000))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
