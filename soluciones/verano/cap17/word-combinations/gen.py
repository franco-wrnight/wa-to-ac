"""CSES 1731 — Word Combinations: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap17/word-combinations soluciones/verano/cap17/word-combinations/brute.py \
        soluciones/verano/cap17/word-combinations/gen.py
"""
import random
import sys

TITULO = "Word Combinations"
URL = "https://cses.fi/problemset/task/1731"
TL = 1.0  # segundos
ML = 512  # MB

MAXN = 5000
MAXK = 10**5
MAXTOT = 10**6
MOD = 10**9 + 7
LETRAS = set("abcdefghijklmnopqrstuvwxyz")


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) >= 4 and lineas[-1] == "", "formato: string, k y k palabras, cada una en su línea"
    texto = lineas[0]
    assert 1 <= len(texto) <= MAXN, f"largo del string {len(texto)} fuera de [1, 5000]"
    assert set(texto) <= LETRAS, "el string solo puede tener letras a-z"
    assert lineas[1].isdigit() and str(int(lineas[1])) == lineas[1], f"k mal escrito: {lineas[1]!r}"
    k = int(lineas[1])
    assert 1 <= k <= MAXK, f"k = {k} fuera de [1, 10^5]"
    ws = lineas[2:-1]
    assert len(ws) == k, f"se esperaban {k} palabras y hay {len(ws)}"
    assert all(w and set(w) <= LETRAS for w in ws), "hay una palabra vacía o con caracteres fuera de a-z"
    assert len(set(ws)) == k, "las palabras deben ser distintas"
    assert sum(map(len, ws)) <= MAXTOT, "el largo total de las palabras pasa de 10^6"


def entrada(texto, ws):
    return f"{texto}\n{len(ws)}\n" + "".join(w + "\n" for w in ws)


def respuesta(texto, ws):
    """DP directa con un set de palabras y los largos que existen (enteros de Python)."""
    conj = set(ws)
    largos = sorted(set(map(len, ws)))
    n = len(texto)
    dp = [0] * (n + 1)
    dp[n] = 1
    for i in range(n - 1, -1, -1):
        t = 0
        for L in largos:
            if i + L > n:
                break
            if dp[i + L] and texto[i:i + L] in conj:
                t += dp[i + L]
        dp[i] = t % MOD
    return f"{dp[0]}\n"


def al_azar(r, n, letras):
    return "".join(r.choice(letras) for _ in range(n))


def palabras_al_azar(r, k, maxlen, letras):
    ws = set()
    for _ in range(k * 5):
        if len(ws) == k:
            break
        ws.add(al_azar(r, r.randint(1, maxlen), letras))
    ws = sorted(ws)  # orden fijo: el orden de un set de strings cambia entre corridas
    r.shuffle(ws)
    return ws


def aleatorio(r):
    """Input al azar para el stress test (alfabeto chico para que haya muchas formas)."""
    letras = r.choice(["a", "ab", "abc"])
    texto = al_azar(r, r.randint(1, r.choice([5, 15, 40])), letras)
    ws = palabras_al_azar(r, r.randint(1, 8), r.choice([2, 4]), letras)
    # a veces metemos pedazos del texto como palabras
    if r.random() < 0.5:
        i = r.randrange(len(texto))
        w = texto[i:i + r.randint(1, 5)]
        if w not in ws:
            ws.append(w)
    return entrada(texto, ws)


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "ababc\n4\nab\nabab\nc\ncb\n", "2\n")]

    def add(nombre, desc, texto, ws):
        c.append((nombre, desc, entrada(texto, ws), respuesta(texto, ws)))

    add("b1", "n = 1, la única palabra es el string", "a", ["a"])
    add("b2", "n = 1 y ninguna palabra calza: 0", "a", ["b"])
    add("b3", "imposible: la última letra no está en ninguna palabra", "abababz", ["a", "b", "ab", "ba"])
    add("b4", "palabras más largas que el string", "abc", ["abcd", "abcde", "a", "bc"])
    add("b5", "aaaa con a, aa, aaa: composiciones de 4 con partes ≤ 3 (7)", "aaaa", ["a", "aa", "aaa"])
    add("b6", "una palabra es prefijo de otra (el trie no debe cortar en la primera)",
        "abcabc", ["a", "ab", "abc", "bc", "c", "cab"])
    for k in range(1, 5):
        letras = r.choice(["ab", "abc"])
        texto = al_azar(r, r.randint(10, 40), letras)
        add(f"r{k}", "chico al azar", texto, palabras_al_azar(r, r.randint(3, 12), 4, letras))
    add("g1", "n = 5000 de puras a, palabras a, aa, ..., a^1413 (casi 10^6 letras): módulo",
        "a" * MAXN, ["a" * L for L in range(1, 1414)])
    ws = palabras_al_azar(r, MAXK, 19, "ab")
    while sum(map(len, ws)) > MAXTOT:
        ws.pop()
    add("g2", "n = 5000 en {a, b} con ~10^5 palabras al azar de largo ≤ 19", al_azar(r, MAXN, "ab"), ws)
    ws = ["a" * L for L in range(1, 1000)] + ["b"]
    add("g3", "n = 5000: (a^999 b)^5 con a, aa, ..., a^999 y b", ("a" * 999 + "b") * 5, ws)
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
