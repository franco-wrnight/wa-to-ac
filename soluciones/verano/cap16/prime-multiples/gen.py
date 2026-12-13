"""CSES 2185 — Prime Multiples: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap16/prime-multiples soluciones/verano/cap16/prime-multiples/brute.py \
        soluciones/verano/cap16/prime-multiples/gen.py
"""
import random
import sys

TITULO = "Prime Multiples"
URL = "https://cses.fi/problemset/task/2185"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 10**18
MAXK = 20


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def es_primo(x):
    """Miller-Rabin determinista para x < 3.3·10^24 (bases = primeros 13 primos)."""
    if x < 2:
        return False
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in bases:
        if x % p == 0:
            return x == p
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        y = pow(a, d, x)
        if y in (1, x - 1):
            continue
        for _ in range(s - 1):
            y = y * y % x
            if y == x - 1:
                break
        else:
            return False
    return True


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 3 and lineas[2] == "", "deben ser dos líneas terminadas en \\n"
    nk = _enteros(lineas[0])
    assert len(nk) == 2, "la primera línea son n y k"
    n, k = nk
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^18]"
    assert 1 <= k <= MAXK, f"k = {k} fuera de [1, 20]"
    a = _enteros(lineas[1])
    assert len(a) == k, f"se esperaban {k} primos y hay {len(a)}"
    assert all(2 <= x <= n for x in a), "hay un a_i fuera de [2, n]"
    assert len(set(a)) == k, "los primos deben ser distintos"
    assert all(es_primo(x) for x in a), "hay un a_i que no es primo"


def entrada(n, a):
    return f"{n} {len(a)}\n{' '.join(map(str, a))}\n"


def respuesta(n, a):
    """Inclusión-exclusión con enteros de Python (los productos pueden crecer sin problema)."""
    tot = 0
    for mask in range(1, 1 << len(a)):
        prod, bits = 1, 0
        for i, p in enumerate(a):
            if mask >> i & 1:
                prod *= p
                bits += 1
        tot += (n // prod) if bits % 2 else -(n // prod)
    return f"{tot}\n"


PRIMOS = [p for p in range(2, 400) if es_primo(p)]


def aleatorio(r):
    """Input al azar para el stress test (n chico: la fuerza bruta recorre 1..n)."""
    n = r.randint(2, r.choice([10, 100, 1000]))
    cand = [p for p in PRIMOS if p <= n]
    k = r.randint(1, min(MAXK, len(cand)))
    return entrada(n, r.sample(cand, k))


def primo_cerca(x, hacia_abajo=True):
    """El primer primo desde x (hacia abajo o hacia arriba)."""
    while not es_primo(x):
        x += -1 if hacia_abajo else 1
    return x


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "20 2\n2 5\n", "12\n")]

    def add(nombre, desc, n, a):
        c.append((nombre, desc, entrada(n, a), respuesta(n, a)))

    add("b1", "n = 2, k = 1, a = 2", 2, [2])
    add("b2", "los 20 primos hasta 71 con n = 71: todos menos el 1", 71, PRIMOS[:20])
    add("b3", "a_i = n (un solo múltiplo)", 97, [97])
    add("b4", "n = 10^18, k = 1, a = 2: la respuesta 5·10^17 no cabe en int", MAXN, [2])
    for k in range(1, 4):
        n = r.randint(100, 5000)
        cand = [p for p in PRIMOS if p <= n]
        add(f"r{k}", "chico al azar", n, r.sample(cand, r.randint(1, 20)))
    add("g1", "n = 10^18 con los 20 primeros primos (2^20 subconjuntos)", MAXN, PRIMOS[:20])
    grandes, x = [], 10**9
    while len(grandes) < 20:
        x = primo_cerca(x + 1, hacia_abajo=False)
        grandes.append(x)
    add("g2", "n = 10^18 con 20 primos cerca de 10^9: el producto de tres ya desborda 64 bits",
        MAXN, grandes)
    enormes, x = [], MAXN
    while len(enormes) < 20:
        x = primo_cerca(x)
        enormes.append(x)
        x -= 1
    r.shuffle(enormes)
    add("g3", "n = 10^18 con los 20 primos más grandes <= 10^18: cualquier producto de dos desborda",
        MAXN, enormes)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
