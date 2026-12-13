"""CSES 2420 — Palindrome Queries: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap17/palindrome-queries soluciones/verano/cap17/palindrome-queries/brute.py \
        soluciones/verano/cap17/palindrome-queries/gen.py
"""
import random
import sys

TITULO = "Palindrome Queries"
URL = "https://cses.fi/problemset/task/2420"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 2 * 10**5
ABC = "abcdefghijklmnopqrstuvwxyz"


def _entero(x):
    assert x.isdigit() and str(int(x)) == x, f"entero mal escrito: {x[:20]!r}"
    return int(x)


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) >= 4 and lineas[-1] == "", "formato: n m, el string y m operaciones"
    nm = lineas[0].split(" ")
    assert len(nm) == 2, "la primera línea debe tener n y m"
    n, m = map(_entero, nm)
    assert 1 <= n <= MAXN and 1 <= m <= MAXN, f"n = {n} o m = {m} fuera de [1, 2·10^5]"
    assert len(lineas[1]) == n and set(lineas[1]) <= set(ABC), "el string debe tener n letras a-z"
    ops = lineas[2:-1]
    assert len(ops) == m, f"se esperaban {m} operaciones y hay {len(ops)}"
    for op in ops:
        t = op.split(" ")
        assert len(t) == 3 and t[0] in ("1", "2"), f"operación mal escrita: {op!r}"
        if t[0] == "1":
            k = _entero(t[1])
            assert 1 <= k <= n and len(t[2]) == 1 and t[2] in ABC, f"cambio inválido: {op!r}"
        else:
            a, b = _entero(t[1]), _entero(t[2])
            assert 1 <= a <= b <= n, f"consulta inválida: {op!r}"


def entrada(s, ops):
    return f"{len(s)} {len(ops)}\n{s}\n" + "".join(f"{t} {x} {y}\n" for t, x, y in ops)


def respuesta(s, ops):
    """Simulación directa con bytearray (comparaciones a velocidad de C)."""
    b = bytearray(s.encode())
    res = []
    for t, x, y in ops:
        if t == 1:
            b[x - 1] = ord(y)
        else:
            sub = b[x - 1:y]
            res.append("YES" if sub == sub[::-1] else "NO")
    return "".join(r + "\n" for r in res)


def ops_al_azar(r, n, m, letras, p_cambio=0.4, palin=0.5):
    """Operaciones al azar; muchas consultas centradas para que haya YES."""
    ops = []
    for _ in range(m):
        if r.random() < p_cambio:
            ops.append((1, r.randint(1, n), r.choice(letras)))
        elif r.random() < palin:
            c = r.randint(1, n)
            rad = r.randint(0, min(c - 1, n - c))
            if r.random() < 0.5 or c == n:
                ops.append((2, c - rad, c + rad))
            else:
                rad = min(rad, n - c - 1)
                ops.append((2, c - rad, c + 1 + rad))
        else:
            a = r.randint(1, n)
            ops.append((2, a, r.randint(a, n)))
    return ops


def aleatorio(r):
    """Input al azar para el stress test (pocas letras para que haya palíndromos)."""
    n = r.randint(1, r.choice([3, 10, 30]))
    letras = r.choice(["a", "ab", "abc"])
    s = "".join(r.choice(letras) for _ in range(n))
    return entrada(s, ops_al_azar(r, n, r.randint(1, 15), letras))


def thue_morse(n):
    return "".join("ab"[bin(i).count("1") & 1] for i in range(n))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado",
          "7 5\naybabtu\n2 3 5\n1 3 x\n2 3 5\n1 5 x\n2 3 5\n", "YES\nNO\nYES\n")]

    def add(nombre, desc, s, ops):
        c.append((nombre, desc, entrada(s, ops), respuesta(s, ops)))

    add("b1", "n = 1: un caracter siempre es palíndromo", "q", [(2, 1, 1), (1, 1, "z"), (2, 1, 1)])
    add("b2", "consultas de largo 1 y 2", "abba", [(2, 2, 2), (2, 1, 2), (2, 2, 3), (2, 3, 4), (2, 1, 4)])
    add("b3", "cambiar una letra por la misma", "abcba", [(1, 3, "c"), (2, 1, 5), (1, 1, "a"), (2, 1, 5)])
    add("b4", "romper y arreglar el palíndromo varias veces", "racecar",
        [(2, 1, 7), (1, 1, "x"), (2, 1, 7), (2, 2, 6), (1, 7, "x"), (2, 1, 7), (1, 4, "q"), (2, 1, 7)])
    add("b5", "solo cambios menos una consulta al final", "ab", [(1, 1, "b"), (1, 2, "a"), (1, 2, "b"), (2, 1, 2)])
    for k in range(1, 5):
        n = r.randint(5, 40)
        s = "".join(r.choice("ab") for _ in range(n))
        add(f"r{k}", "chico al azar en {a, b}", s, ops_al_azar(r, n, r.randint(10, 40), "ab"))
    n = MAXN
    s = "".join(r.choice("ab") for _ in range(n))
    add("g1", "n = 2·10^5, m = 8·10^4 al azar en {a, b}, consultas mayormente centradas",
        s, ops_al_azar(r, n, 80000, "ab"))
    s = "a" * n
    ops = [(2, 1, n) if i % 2 else (1, r.randint(1, n), "a") for i in range(40000)]
    add("g2", "n = 2·10^5 todas a, m = 4·10^4: consultas del string completo (todas YES)", s, ops)
    s = thue_morse(1 << 17)
    n = len(s)
    ops = []
    for _ in range(40000):
        L = 1 << r.randint(1, 17)
        st = r.randrange(0, n // L) * L
        ops.append((2, st + 1, st + L))
    add("g3", "Thue–Morse de largo 2^17, m = 4·10^4: rompe el hashing con overflow natural (mod 2^64)",
        s, ops)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
