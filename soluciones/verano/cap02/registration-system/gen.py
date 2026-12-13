"""Codeforces 4C — Registration System: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap02/registration-system \
        soluciones/verano/cap02/registration-system/brute.py \
        soluciones/verano/cap02/registration-system/gen.py
"""
import random
import string
import sys

TITULO = "Registration System"
URL = "https://codeforces.com/problemset/problem/4/C"
TL = 5.0  # segundos
ML = 64  # MB

MAXN = 10**5
MAXL = 32


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "debe terminar en \\n"
    assert lineas[0].isdigit() and str(int(lineas[0])) == lineas[0], f"n mal escrito: {lineas[0]!r}"
    n = int(lineas[0])
    assert 1 <= n <= MAXN, f"n = {n} fuera de [1, 10^5]"
    assert len(lineas) == n + 2, f"se esperaban {n} nombres y hay {len(lineas) - 2}"
    for nombre in lineas[1:-1]:
        assert 1 <= len(nombre) <= MAXL, f"largo de nombre fuera de [1, 32]: {nombre[:40]!r}"
        assert all(ch in string.ascii_lowercase for ch in nombre), f"nombre con caracteres no válidos: {nombre!r}"


def entrada(nombres):
    return f"{len(nombres)}\n" + "".join(f"{s}\n" for s in nombres)


def respuesta(nombres):
    """Con un dict de Python (para los grandes, donde la bruta literal es cuadrática)."""
    vistos, out = {}, []
    for s in nombres:
        k = vistos.get(s, 0)
        out.append("OK" if k == 0 else f"{s}{k}")
        vistos[s] = k + 1
    return "\n".join(out) + "\n"


def palabra(r, largo, letras="abc"):
    return "".join(r.choice(letras) for _ in range(largo))


def aleatorio(r):
    """Input al azar para el stress test (pocas letras para que se repitan mucho)."""
    letras = r.choice(["a", "ab", "abc", string.ascii_lowercase])
    return entrada([palabra(r, r.randint(1, 3), letras) for _ in range(r.randint(1, 15))])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [
        ("ex1", "ejemplo 1 del enunciado", "4\nabacaba\nacaba\nabacaba\nacab\n",
         "OK\nOK\nabacaba1\nOK\n"),
        ("ex2", "ejemplo 2 del enunciado", "6\nfirst\nfirst\nsecond\nsecond\nthird\nthird\n",
         "OK\nfirst1\nOK\nsecond1\nOK\nthird1\n"),
    ]

    def add(nombre, desc, nombres):
        c.append((nombre, desc, entrada(nombres), respuesta(nombres)))

    add("b1", "n = 1", ["z"])
    add("b2", "el mismo nombre 12 veces: el contador pasa a dos dígitos (a10, a11)", ["a"] * 12)
    add("b3", "nombres de 32 letras repetidos", ["z" * 32, "y" * 32, "z" * 32, "z" * 32])
    add("b4", "prefijos uno del otro: a, aa, aaa se cuentan por separado",
        ["a", "aa", "a", "aaa", "aa", "a"])
    for k in range(1, 4):
        add(f"r{k}", "nombres cortos al azar con muchas repeticiones",
            [palabra(r, r.randint(1, 3), "ab") for _ in range(r.randint(10, 40))])
    add("g1", "n = 10^5, siempre el mismo nombre \"a\" (contador hasta 99999)", ["a"] * MAXN)
    add("g2", "n = 10^5 nombres de 1 a 4 letras de {a, b, c}",
        [palabra(r, r.randint(1, 4)) for _ in range(MAXN)])
    bases = [palabra(r, 31, string.ascii_lowercase) for _ in range(50)]
    add("g3", "n = 1.5·10^4 nombres largos (31-32 letras) que comparten prefijo",
        [b + r.choice(["", "a", "b"]) for b in (r.choice(bases) for _ in range(15000))])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
