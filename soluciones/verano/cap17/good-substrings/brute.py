# Fuerza bruta: para cada largo L, mete en un set todos los substrings de largo L con a lo más
# k letras malas (contadas a mano) y suma los tamaños.
import sys

s, good, k = sys.stdin.read().split()
k = int(k)
n = len(s)
mala = [good[ord(ch) - 97] == "0" for ch in s]
pre = [0]
for m in mala:
    pre.append(pre[-1] + m)
total = 0
for L in range(1, n + 1):
    total += len({s[i:i + L] for i in range(n - L + 1) if pre[i + L] - pre[i] <= k})
print(total)
