"""Checker de CSES 1193 — Labyrinth: cualquier camino más corto es válido.

chequear(inp, salida, esperado) hace assert de que `salida` es correcta; de `esperado` (una
respuesta correcta) solo usa si hay camino y su largo. Uso con ./cses test:
    python3 checker.py input tu_salida salida_esperada   (sale 0 si es válida, 1 si no)
"""
import sys


def chequear(inp, salida, esperado):
    d = inp.split()
    n, m = int(d[0]), int(d[1])
    g = d[2:2 + n]
    tok, exp = salida.split(), esperado.split()
    if exp[0] == "NO":
        assert tok == ["NO"], "no hay camino: se esperaba NO"
        return
    assert tok and tok[0] == "YES", "sí hay camino: se esperaba YES"
    assert len(tok) == 3, "tras YES van el largo y el camino"
    largo = int(tok[1])
    assert largo == int(exp[1]), f"el camino más corto mide {exp[1]} y dijiste {largo}"
    camino = tok[2]
    assert len(camino) == largo, f"dijiste largo {largo} pero el camino tiene {len(camino)} pasos"
    x, y = next((i, j) for i in range(n) for j in range(m) if g[i][j] == "A")
    movs = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    for k, c in enumerate(camino, 1):
        assert c in movs, f"paso {k}: {c!r} no es L, R, U ni D"
        x, y = x + movs[c][0], y + movs[c][1]
        assert 0 <= x < n and 0 <= y < m, f"paso {k}: te sales del mapa"
        assert g[x][y] != "#", f"paso {k}: chocas con una pared en ({x + 1}, {y + 1})"
    assert g[x][y] == "B", f"el camino termina en ({x + 1}, {y + 1}), no en B"


if __name__ == "__main__":
    inp, sal, esp = (open(f).read() for f in sys.argv[1:4])
    try:
        chequear(inp, sal, esp)
    except (AssertionError, ValueError, IndexError) as e:
        print(f"WA: {e}")
        sys.exit(1)
