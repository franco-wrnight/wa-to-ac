"""Checker de Police Chase (CSES 1695): cualquier conjunto mínimo de calles que separe 1 de n vale.

Uso con ./cses test: python3 checker.py input tu_salida salida_esperada  (sale 0 si es válida).
"""
import sys


def chequear(inp, salida, esperado):
    d = list(map(int, inp.split()))
    n, m = d[0], d[1]
    calles = {frozenset((d[2 + 2 * i], d[3 + 2 * i])) for i in range(m)}
    k_opt = int(esperado.split()[0])
    t = salida.split()
    k = int(t[0])
    assert k == k_opt, f"cerraste {k} calles, pero el mínimo es {k_opt}"
    assert len(t) == 1 + 2 * k, f"se esperaban {k} calles después de k"
    cerradas = set()
    for i in range(k):
        a, b = int(t[1 + 2 * i]), int(t[2 + 2 * i])
        e = frozenset((a, b))
        assert e in calles, f"la calle {a} {b} no existe"
        assert e not in cerradas, f"la calle {a} {b} aparece dos veces"
        cerradas.add(e)
    adj = {v: [] for v in range(1, n + 1)}
    for e in calles - cerradas:
        a, b = tuple(e) if len(e) == 2 else (next(iter(e)),) * 2
        adj[a].append(b)
        adj[b].append(a)
    vis = {1}
    pila = [1]
    while pila:
        u = pila.pop()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                pila.append(v)
    assert n not in vis, "después de cerrar esas calles todavía hay camino de 1 a n"


if __name__ == "__main__":
    leer = lambda p: open(p).read()
    try:
        chequear(leer(sys.argv[1]), leer(sys.argv[2]), leer(sys.argv[3]))
    except (AssertionError, ValueError, IndexError) as e:
        print(e)
        sys.exit(1)
