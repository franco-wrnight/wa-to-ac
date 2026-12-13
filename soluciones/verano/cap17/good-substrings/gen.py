"""Codeforces 271D — Good Substrings: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap17/good-substrings soluciones/verano/cap17/good-substrings/brute.py \
        soluciones/verano/cap17/good-substrings/gen.py
"""
import random
import sys

TITULO = "Good Substrings"
URL = "https://codeforces.com/problemset/problem/271/D"
TL = 2.0  # segundos
ML = 512  # MB

MAXN = 1500
ABC = "abcdefghijklmnopqrstuvwxyz"


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 4 and lineas[3] == "", "deben ser tres líneas terminadas en \\n"
    t, good, ks = lineas[:3]
    assert 1 <= len(t) <= MAXN, f"largo {len(t)} fuera de [1, 1500]"
    assert set(t) <= set(ABC), "el string solo puede tener letras a-z"
    assert len(good) == 26 and set(good) <= set("01"), "la segunda línea debe tener 26 caracteres 0/1"
    assert ks.isdigit() and str(int(ks)) == ks, f"k mal escrito: {ks!r}"
    assert 0 <= int(ks) <= len(t), f"k = {ks} fuera de [0, |s|]"


def entrada(t, good, k):
    return f"{t}\n{good}\n{k}\n"


def respuesta(t, good, k):
    """Por largos: set de substrings buenos de cada largo (memoria O(n) strings a la vez)."""
    n = len(t)
    pre = [0]
    for ch in t:
        pre.append(pre[-1] + (good[ord(ch) - 97] == "0"))
    total = 0
    for L in range(1, n + 1):
        total += len({t[i:i + L] for i in range(n - L + 1) if pre[i + L] - pre[i] <= k})
    return f"{total}\n"


def al_azar(r, n, letras):
    return "".join(r.choice(letras) for _ in range(n))


def good_al_azar(r):
    return "".join(r.choice("01") for _ in range(26))


def aleatorio(r):
    """Input al azar para el stress test."""
    n = r.randint(1, r.choice([5, 15, 40]))
    t = al_azar(r, n, r.choice(["ab", "abc", "abcd", ABC]))
    return entrada(t, good_al_azar(r), r.randint(0, n))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "primer ejemplo del enunciado", "ababab\n01000000000000000000000000\n1\n", "5\n"),
         ("ex2", "segundo ejemplo del enunciado", "acbacbacaa\n00000000000000000000000000\n2\n", "8\n")]

    def add(nombre, desc, t, good, k):
        c.append((nombre, desc, entrada(t, good, k), respuesta(t, good, k)))

    add("b1", "n = 1, letra mala y k = 0: 0", "a", "0" * 26, 0)
    add("b2", "n = 1, letra buena", "a", "1" * 26, 0)
    add("b3", "todas buenas: cuenta todos los substrings distintos", "abcabc", "1" * 26, 0)
    add("b4", "todas malas, k = |s|", "abcab", "0" * 26, 5)
    add("b5", "aaaa...: muchas repeticiones, distintos = n", "a" * 50, "1" * 26, 0)
    for k in range(1, 5):
        t = al_azar(r, r.randint(10, 60), "abc")
        add(f"r{k}", "chico al azar", t, good_al_azar(r), r.randint(0, 5))
    add("g1", "n = 1500 al azar, todas buenas: ~1.1·10^6 substrings distintos",
        al_azar(r, MAXN, ABC), "1" * 26, 0)
    add("g2", "n = 1500 al azar en {a, b}, a buena, b mala, k = 700", al_azar(r, MAXN, "ab"),
        "1" + "0" * 25, 700)
    add("g3", "n = 1500, todas a y mala, k = 1500 (respuesta 1500)", "a" * MAXN, "0" * 26, MAXN)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
