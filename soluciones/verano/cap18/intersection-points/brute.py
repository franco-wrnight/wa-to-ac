# Fuerza bruta: revisa cada pareja horizontal-vertical y cuenta las que se cruzan.
import sys

d = list(map(int, sys.stdin.read().split()))
n = d[0]
S = [tuple(d[1 + 4 * i: 5 + 4 * i]) for i in range(n)]
H = [s for s in S if s[1] == s[3]]
V = [s for s in S if s[0] == s[2]]
print(sum(1 for (hx1, hy, hx2, _) in H for (vx, vy1, _, vy2) in V
          if hx1 <= vx <= hx2 and vy1 <= hy <= vy2))
