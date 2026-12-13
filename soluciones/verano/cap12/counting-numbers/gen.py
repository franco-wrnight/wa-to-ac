"""CSES 2220 — Counting Numbers: validador, generador aleatorio y casos fijos.

Lo usa scripts/gentests.py. También sirve de generador para ./cses stress (recibe la seed):
    ./cses stress verano/cap12/counting-numbers soluciones/verano/cap12/counting-numbers/brute.py \
        soluciones/verano/cap12/counting-numbers/gen.py
"""
import random
import sys

TITULO = "Counting Numbers"
URL = "https://cses.fi/problemset/task/2220"
TL = 1.0  # segundos
ML = 512  # MB

MAXV = 10**18


def validar(s):
    """Falla con AssertionError si el input no respeta el formato o las restricciones."""
    lineas = s.split("\n")
    assert len(lineas) == 2 and lineas[1] == "", "debe ser una sola línea terminada en \\n"
    xs = lineas[0].split(" ")
    assert len(xs) == 2 and all(x.isdigit() and str(int(x)) == x for x in xs), "línea mal escrita"
    a, b = map(int, xs)
    assert 0 <= a <= b <= MAXV, "no se cumple 0 ≤ a ≤ b ≤ 10^18"


def hasta(x):
    """Cuántos números en [0, x] no tienen dígitos vecinos iguales, contando por combinatoria:
    los de menos dígitos son 9^L (primer dígito 1..9, cada siguiente distinto del anterior); los
    de igual largo se cuentan por el primer dígito donde quedan por debajo de x."""
    if x < 0:
        return 0
    s = str(x)
    L = len(s)
    total = 1  # el 0
    if x == 0:
        return total
    total += sum(9**l for l in range(1, L))
    for i in range(L):
        for d in range(1 if i == 0 else 0, int(s[i])):
            if i > 0 and d == int(s[i - 1]):
                continue
            total += 9 ** (L - 1 - i)
        if i > 0 and s[i] == s[i - 1]:
            return total  # el prefijo de x ya es malo: nada más con este prefijo
    return total + 1  # x mismo


def entrada(a, b):
    return f"{a} {b}\n"


def aleatorio(r):
    """Input al azar para el stress test (rangos chicos: la fuerza bruta recorre todo [a, b])."""
    a = r.choice([r.randint(0, 50), r.randint(0, 2000), max(0, 10 ** r.randint(1, 9) - r.randint(0, 30))])
    return entrada(a, a + r.randint(0, r.choice([10, 300, 2000])))


def casos(r):
    """Casos fijos: (nombre, qué prueba, input, salida esperada o None)."""
    c = [("ex", "ejemplo del enunciado", "123 321\n", "171\n")]

    def add(nombre, desc, a, b):
        c.append((nombre, desc, entrada(a, b), f"{hasta(b) - hasta(a - 1)}\n"))

    add("b1", "a = b = 0: el 0 cuenta", 0, 0)
    add("b2", "a = b = 11: un solo número y es malo", 11, 11)
    add("b3", "de 0 a 100: el 0 sí cuenta, 100 no", 0, 100)
    add("b4", "un número válido solo", 1010101, 1010101)
    add("b5", "a = 10^18 = b: tiene ceros vecinos", MAXV, MAXV)
    add("b6", "todo el rango [0, 10^18]", 0, MAXV)
    add("b7", "b con dígitos vecinos iguales al principio", 5, 1100000000)
    add("b8", "[10^18 - 1000, 10^18]", MAXV - 1000, MAXV)
    for k in range(1, 4):
        a = r.randint(0, 10**5)
        add(f"r{k}", "rango chico al azar", a, a + r.randint(0, 3000))
    for k in range(1, 4):
        a = r.randint(0, MAXV)
        add(f"g{k}", "a y b grandes al azar (respuesta ~10^17)", a, r.randint(a, MAXV))
    return c


if __name__ == "__main__":
    print(aleatorio(random.Random(int(sys.argv[1]))), end="")
