# Fuerza bruta: para cada k prueba todos los pares de casillas distintas y cuenta los que no se
# atacan (un caballo ataca a otro si la diferencia es (1, 2) o (2, 1)). O(k^4): solo n chico.
import sys

n = int(sys.stdin.read())
out = []
for k in range(1, n + 1):
    casillas = [(i, j) for i in range(k) for j in range(k)]
    cnt = 0
    for a in range(len(casillas)):
        for b in range(a + 1, len(casillas)):
            dy = abs(casillas[a][0] - casillas[b][0])
            dx = abs(casillas[a][1] - casillas[b][1])
            if sorted((dy, dx)) != [1, 2]:
                cnt += 1
    out.append(cnt)
print("\n".join(map(str, out)))
