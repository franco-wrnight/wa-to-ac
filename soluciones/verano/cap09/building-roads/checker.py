"""Checker de CSES 1666 — Building Roads: cualquier conjunto mínimo de caminos que conecte todo.

Uso (lo llama ./cses test): python3 checker.py input tu_salida salida_esperada
"""
import sys


def chequear(inp, salida, esperado):
    it = iter(map(int, inp.split()))
    n, m = next(it), next(it)
    p = list(range(n + 1))

    def find(x):
        while p[x] != x:
            p[x] = p[p[x]]
            x = p[x]
        return x

    for _ in range(m):
        a, b = next(it), next(it)
        p[find(a)] = find(b)
    k_opt = int(esperado.split()[0])
    toks = salida.split()
    assert toks, "salida vacía"
    k = int(toks[0])
    assert k == k_opt, f"k = {k}, pero el mínimo es {k_opt}"
    assert len(toks) == 1 + 2 * k, f"se esperaban {k} caminos ({1 + 2 * k} números) y hay {len(toks)} números"
    for i in range(k):
        a, b = int(toks[1 + 2 * i]), int(toks[2 + 2 * i])
        assert 1 <= a <= n and 1 <= b <= n, f"camino {a} {b} con una ciudad fuera de [1, n]"
        p[find(a)] = find(b)
    raiz = find(1)
    assert all(find(v) == raiz for v in range(1, n + 1)), "con tus caminos el país no queda conectado"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
    sys.exit(0)
