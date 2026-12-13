"""CSES 1071 — Number Spiral: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap02/number-spiral soluciones/verano/cap02/number-spiral/brute.py \
        soluciones/verano/cap02/number-spiral/gen.py
"""
import random
import sys

TITULO = "Number Spiral"
URL = "https://cses.fi/problemset/task/1071"
TL = 1.0  # segundos
ML = 512  # MB

MAXT = 10**5
MAXV = 10**9


def _enteros(linea):
    xs = linea.split(" ")
    assert all(x.isdigit() and str(int(x)) == x for x in xs), f"línea mal escrita: {linea[:40]!r}"
    return [int(x) for x in xs]


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert lineas[-1] == "", "debe terminar en \\n"
    (t,) = _enteros(lineas[0])
    assert 1 <= t <= MAXT, f"t = {t} fuera de [1, 10^5]"
    assert len(lineas) == t + 2, f"se esperaban {t} consultas y hay {len(lineas) - 2}"
    for ln in lineas[1:-1]:
        q = _enteros(ln)
        assert len(q) == 2, f"consulta mal escrita: {ln!r}"
        assert all(1 <= v <= MAXV for v in q), f"y o x fuera de [1, 10^9]: {ln!r}"


def valor(y, x):
    """Con enteros de Python y otra cuenta: la diagonal de la capa k vale k^2 - k + 1 y desde ahí
    se suma o se resta la distancia (para confirmar los casos grandes que la bruta no alcanza)."""
    k = max(y, x)
    diag = k * k - k + 1
    if k % 2 == 0:  # la capa par baja por la columna k: arriba de la diagonal es menor
        return diag - (k - y) if x == k else diag + (k - x)
    return diag - (k - x) if y == k else diag + (k - y)


def entrada(qs):
    return f"{len(qs)}\n" + "".join(f"{y} {x}\n" for y, x in qs)


def respuesta(qs):
    return "".join(f"{valor(y, x)}\n" for y, x in qs)


def aleatorio(r):
    """Input al azar para el stress test (y, x chicos: la bruta arma la grilla entera)."""
    tope = r.choice([3, 10, 40])
    return entrada([(r.randint(1, tope), r.randint(1, tope)) for _ in range(r.randint(1, 10))])


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "3\n2 3\n1 1\n4 2\n", "8\n1\n15\n")]

    def add(nombre, desc, qs):
        c.append((nombre, desc, entrada(qs), respuesta(qs)))

    add("b1", "toda la grilla 5x5 del enunciado", [(y, x) for y in range(1, 6) for x in range(1, 6)])
    add("b2", "esquinas y diagonal de capas pares e impares", [(k, k) for k in range(1, 9)]
        + [(1, k) for k in range(1, 9)] + [(k, 1) for k in range(1, 9)])
    add("b3", "y = x = 10^9: la respuesta ~10^18 no cabe en int",
        [(MAXV, MAXV)])
    add("b4", "bordes de la capa 10^9 (par) y 10^9 - 1 (impar)",
        [(1, MAXV), (MAXV, 1), (MAXV - 1, 1), (1, MAXV - 1), (MAXV - 1, MAXV - 1), (MAXV, MAXV - 1),
         (MAXV - 1, MAXV), (46341, 1), (1, 46341), (65536, 65536)])
    for k in range(1, 4):
        add(f"r{k}", "consultas chicas al azar",
            [(r.randint(1, 30), r.randint(1, 30)) for _ in range(r.randint(5, 20))])
    add("r4", "consultas grandes al azar",
        [(r.randint(1, MAXV), r.randint(1, MAXV)) for _ in range(20)])
    def logu():  # magnitud al azar (de 1 a 10^9) para no inflar el archivo con puros números de 10 cifras
        return r.randint(1, 10 ** r.randint(1, 9))

    add("g1", "t = 10^5 consultas de magnitudes variadas (hasta 10^9)",
        [(logu(), logu()) for _ in range(MAXT)])
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
