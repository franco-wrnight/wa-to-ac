"""Checker de CSES 1680 — Longest Flight Route: cualquier ruta de largo máximo es válida.

chequear(inp, salida, esperado) hace assert de que `salida` es correcta; de `esperado` (una
respuesta correcta) solo usa si hay ruta y su cantidad máxima de ciudades. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import sys


def chequear(inp, salida, esperado):
    d = list(map(int, inp.split()))
    n, m = d[0], d[1]
    tok, exp = salida.split(), esperado.split()
    if exp[0] == "IMPOSSIBLE":
        assert tok == ["IMPOSSIBLE"], "no hay ruta de 1 a n: se esperaba IMPOSSIBLE"
        return
    assert tok and tok[0] != "IMPOSSIBLE", "sí hay ruta y dijiste IMPOSSIBLE"
    k = int(tok[0])
    assert k == int(exp[0]), f"la ruta más larga tiene {exp[0]} ciudades y dijiste {k}"
    c = [int(t) for t in tok[1:]]
    assert len(c) == k, f"dijiste {k} ciudades y hay {len(c)}"
    assert c[0] == 1 and c[-1] == n, f"la ruta debe ir de 1 a {n}"
    E = {(d[2 + 2 * i], d[3 + 2 * i]) for i in range(m)}
    for a, b in zip(c, c[1:]):
        assert (a, b) in E, f"no hay vuelo {a} → {b}"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
