"""Checker de CSES 1197 — Cycle Finding: cualquier ciclo negativo es válido.

chequear(inp, salida, esperado) hace assert de que `salida` es correcta; de `esperado` (una
respuesta correcta) solo usa si hay ciclo negativo. Acepta cualquier recorrido cerrado
(primer nodo = último) que siga aristas del grafo y sume < 0; si hay aristas repetidas entre
dos nodos se usa la más barata. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import sys


def chequear(inp, salida, esperado):
    d = list(map(int, inp.split()))
    n, m = d[0], d[1]
    tok, exp = salida.split(), esperado.split()
    if exp[0] == "NO":
        assert tok == ["NO"], "no hay ciclo negativo: se esperaba NO"
        return
    assert tok and tok[0] == "YES", "sí hay un ciclo negativo: se esperaba YES"
    c = [int(t) for t in tok[1:]]
    assert len(c) >= 2, "el ciclo debe tener al menos 2 nodos (el inicial se repite al final)"
    assert c[0] == c[-1], "el ciclo debe empezar y terminar en el mismo nodo"
    w = {}
    for i in range(m):
        a, b, x = d[2 + 3 * i: 5 + 3 * i]
        w[(a, b)] = min(w.get((a, b), x), x)
    suma = 0
    for a, b in zip(c, c[1:]):
        assert (a, b) in w, f"no hay arista {a} → {b}"
        suma += w[(a, b)]
    assert suma < 0, f"el ciclo suma {suma}, no es negativo"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
