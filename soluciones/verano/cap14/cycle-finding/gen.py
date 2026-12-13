"""CSES 1197 — Cycle Finding: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap14/cycle-finding soluciones/verano/cap14/cycle-finding/brute.py \
        soluciones/verano/cap14/cycle-finding/gen.py
Hay varios ciclos válidos: ./cses test usa checker.py.
"""
import random
import re
import sys

TITULO = "Cycle Finding"
URL = "https://cses.fi/problemset/task/1197"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2500
MAXM = 5000
MAXC = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(re.fullmatch(r"-?\d+", x) and str(int(x)) == x for x in xs), \
        f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "el input debe terminar en \\n"
    t = _enteros(lineas[0])
    assert len(t) == 2, "la primera línea debe tener n y m"
    n, m = t
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 2500]"
    assert 1 <= m <= MAXM, f"m = {m} fuera de [1, 5000]"
    assert len(lineas) == m + 2, f"se esperaban {m} aristas y hay {len(lineas) - 2}"
    for i in range(1, m + 1):
        e = _enteros(lineas[i])
        assert len(e) == 3, f"línea {i + 1}: se esperaban 3 números"
        a, b, c = e
        assert 1 <= a <= n and 1 <= b <= n, f"línea {i + 1}: nodo fuera de [1, n]"
        assert -MAXC <= c <= MAXC, f"línea {i + 1}: largo fuera de [-10^9, 10^9]"


def entrada(n, E):
    return f"{n} {len(E)}\n" + "".join(f"{a} {b} {c}\n" for a, b, c in E)


def ciclo(c):
    return f"YES\n{' '.join(map(str, c + [c[0]]))}\n"


def aleatorio(r):
    """Input al azar para el stress test (grafos chicos)."""
    n = r.randint(1, 6)
    m = r.randint(1, 10)
    lo = r.choice([-3, -10, -MAXC])
    hi = r.choice([3, 10, MAXC])
    return entrada(n, [(r.randint(1, n), r.randint(1, n), r.randint(lo, hi)) for _ in range(m)])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "4 5\n1 2 1\n2 4 1\n3 1 1\n4 1 -3\n4 3 -2\n", "YES\n1 2 4 1\n")]

    def add(nombre, desc, n, E, esp=None):
        c.append((nombre, desc, entrada(n, E), esp))

    add("b1", "n = 1 con un lazo negativo", 1, [(1, 1, -1)], "YES\n1 1\n")
    add("b2", "n = 1 con un lazo positivo", 1, [(1, 1, 5)], "NO\n")
    add("b3", "ciclo de suma 0: no es negativo", 3, [(1, 2, 5), (2, 3, -2), (3, 1, -3)], "NO\n")
    add("b4", "el ciclo negativo no es alcanzable desde 1", 5,
        [(1, 2, 3), (3, 4, -1), (4, 5, -1), (5, 3, 1)], ciclo([3, 4, 5]))
    add("b5", "aristas negativas sin ciclo (DAG)", 4, [(1, 2, -5), (2, 3, -5), (1, 3, -1), (3, 4, -MAXC)], "NO\n")
    add("b6", "dos aristas en sentidos opuestos: ciclo de 2 nodos", 2, [(1, 2, 4), (2, 1, -5)],
        "YES\n1 2 1\n")
    add("b7", "aristas repetidas: la barata cierra el ciclo negativo", 2,
        [(1, 2, 4), (1, 2, -10), (2, 1, 5)], "YES\n1 2 1\n")
    for k in range(1, 6):
        n = r.randint(3, 6)
        add(f"r{k}", "chico al azar", n,
            [(r.randint(1, n), r.randint(1, n), r.randint(-10, 20)) for _ in range(r.randint(n, 10))])
    # DAG (de menor a mayor índice, revuelto) con pesos de todo signo: NO
    et = r.sample(range(1, MAXN + 1), MAXN)
    E = []
    while len(E) < MAXM:
        i, j = sorted(r.sample(range(MAXN), 2))
        E.append((et[i], et[j], r.randint(-MAXC, MAXC)))
    add("g1", "n = 2500, m = 5000, DAG con pesos de todo signo: NO", MAXN, E, "NO\n")
    # cadena de 2499 aristas de -10^9: distancias de ~-2,5·10^12, sin ciclo
    E = [(et[i], et[i + 1], -MAXC) for i in range(MAXN - 1)]
    E += [(et[i], et[j], r.randint(-MAXC, MAXC))
          for i, j in (sorted(r.sample(range(MAXN), 2)) for _ in range(MAXM - len(E)))]
    r.shuffle(E)
    add("g2", "cadena de 2499 aristas de -10^9 más atajos hacia adelante: NO (y overflow en int)",
        MAXN, E, "NO\n")
    # ciclo de 2500 nodos con suma -1 escondido entre aristas positivas
    pesos = [r.randint(-MAXC, MAXC) for _ in range(MAXN - 1)]
    pesos.append(-1 - sum(pesos))
    while not -MAXC <= pesos[-1] <= MAXC:
        pesos = [r.randint(-MAXC, MAXC) for _ in range(MAXN - 1)]
        pesos.append(-1 - sum(pesos))
    E = [(et[i], et[(i + 1) % MAXN], pesos[i]) for i in range(MAXN)]
    E += [(r.randint(1, MAXN), r.randint(1, MAXN), r.randint(10**6, MAXC)) for _ in range(MAXM - MAXN)]
    r.shuffle(E)
    add("g3", "un ciclo negativo de 2500 nodos (suma -1) entre aristas positivas", MAXN, E, ciclo(et))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
