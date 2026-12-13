"""Codeforces 126B — Password: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap17/password soluciones/verano/cap17/password/brute.py \
        soluciones/verano/cap17/password/gen.py
"""
import random
import sys

TITULO = "Password"
URL = "https://codeforces.com/problemset/problem/126/B"
TL = 2.0  # segundos
ML = 256  # MB

MAXN = 10**6
LETRAS = set("abcdefghijklmnopqrstuvwxyz")


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    assert 1 <= len(lineas[0]) <= MAXN, f"largo {len(lineas[0])} fuera de [1, 10^6]"
    assert set(lineas[0]) <= LETRAS, "solo se permiten letras a-z"


def respuesta(s):
    """Con la función Z (otra herramienta que la de ref): z[i] = largo del prefijo común con s[i:]."""
    n = len(s)
    z = [0] * n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    # t de largo L aparece en el medio si existe 1 <= i <= n-1-L con z[i] >= L,
    # es decir, max(min(z[i], n-1-i)) >= L
    medio = max((min(z[i], n - 1 - i) for i in range(1, n)), default=0)
    best = 0
    for i in range(1, n):
        if i + z[i] == n and z[i] <= medio:  # sufijo que también es prefijo
            best = max(best, z[i])
    return (s[:best] if best else "Just a legend") + "\n"


def al_azar(r, n, letras):
    return "".join(r.choice(letras) for _ in range(n))


def aleatorio(r):
    """Input al azar para el stress test (pocas letras, o repeticiones, para que haya bordes)."""
    if r.random() < 0.5:
        base = al_azar(r, r.randint(1, 4), r.choice(["a", "ab", "abc"]))
        s = (base * 20)[:r.randint(1, 30)]
        if r.random() < 0.5 and len(s) > 2:
            i = r.randrange(len(s))
            s = s[:i] + r.choice("abc") + s[i + 1:]
    else:
        s = al_azar(r, r.randint(1, r.choice([5, 15, 40])), r.choice(["a", "ab", "abc"]))
    return s + "\n"


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex1", "primer ejemplo del enunciado", "fixprefixsuffix\n", "fix\n"),
         ("ex2", "segundo ejemplo del enunciado", "abcdabc\n", "Just a legend\n")]

    def add(nombre, desc, s):
        c.append((nombre, desc, s + "\n", respuesta(s)))

    add("b1", "n = 1", "a")
    add("b2", "n = 2: aa (no hay medio)", "aa")
    add("b3", "n = 3: aaa", "aaa")
    add("b4", "el borde más largo no aparece en el medio, pero uno más corto sí", "abaxyzaba")
    add("b5", "el único borde (aab) no aparece en el medio", "aabaaab")
    add("b6", "trampa: el borde largo aparece en el medio solo pegado al final", "abab" + "c" + "abab")
    add("b7", "sin bordes", "abcdefg")
    for k in range(1, 5):
        base = al_azar(r, r.randint(2, 5), "ab")
        add(f"r{k}", "chico: repeticiones de un patrón con ruido",
            (base * 30)[:r.randint(15, 60)] + al_azar(r, r.randint(0, 3), "ab"))
    add("g1", "n = 5·10^5, todas a: la respuesta es a^(n-2)", "a" * (MAXN // 2))
    p = al_azar(r, 500, "ab")
    add("g2", "n ≈ 5·10^5: patrón de 500 letras repetido, con un cambio en el medio",
        p * 499 + "c" + p * 500)
    add("g3", "n = 10^6 (el máximo) al azar en {a, b}", al_azar(r, MAXN, "ab"))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
