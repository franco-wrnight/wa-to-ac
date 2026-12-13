"""Checker de Codeforces 20C — Dijkstra?: cualquier camino más corto de 1 a n es válido.

chequear(inp, salida, esperado) hace assert de que `salida` es correcta; `esperado` (una
respuesta correcta) dice si hay camino y, con su largo, cuánto mide el más corto. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import sys


def _largo(w, n, c, quien):
    assert c, f"{quien}: camino vacío"
    assert c[0] == 1 and c[-1] == n, f"{quien}: el camino debe ir de 1 a {n}"
    total = 0
    for a, b in zip(c, c[1:]):
        assert (a, b) in w, f"{quien}: no hay arista entre {a} y {b}"
        total += w[(a, b)]
    return total


def chequear(inp, salida, esperado):
    d = list(map(int, inp.split()))
    n, m = d[0], d[1]
    tok, exp = salida.split(), esperado.split()
    if exp == ["-1"]:
        assert tok == ["-1"], "no hay camino de 1 a n: se esperaba -1"
        return
    assert tok != ["-1"], "sí hay camino y dijiste -1"
    w = {}
    for i in range(m):
        a, b, x = d[2 + 3 * i: 5 + 3 * i]
        for e in ((a, b), (b, a)):
            w[e] = min(w.get(e, x), x)
    mio = _largo(w, n, [int(t) for t in tok], "tu salida")
    opt = _largo(w, n, [int(t) for t in exp], "salida esperada")
    assert mio == opt, f"tu camino mide {mio} y el más corto mide {opt}"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
