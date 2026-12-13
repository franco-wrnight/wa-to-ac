# Casos de prueba: Graph Paths I (CSES 1723)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap19/graph-paths-i/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 22 B | sí |
| `b1` | n = 2, k = 1 con la arista 1 → 2 | 10 B | sí |
| `b2` | n = 2, k = 2: no se puede volver a 2 en 2 pasos | 14 B | sí |
| `b3` | n = 2, k = 10^9 con ida y vuelta: k par da 0 | 23 B | sí |
| `b4` | n = 2, k = 10^9 - 1 con ida y vuelta: 1 camino | 22 B | sí |
| `b5` | 1 sin aristas salientes: 0 | 14 B | sí |
| `b6` | completo de 3 nodos, k = 30: (2^30 - (-1)^30)/3 caminos (no cabe en int) | 31 B | sí |
| `r1` | chico al azar, k ≤ 200 | 131 B | sí |
| `r2` | chico al azar, k ≤ 200 | 121 B | sí |
| `r3` | chico al azar, k ≤ 200 | 165 B | sí |
| `r4` | chico al azar, k ≤ 200 | 97 B | sí |
| `g1` | completo de 100 nodos, k = 10^9: ((n-1)^k - 1)/n módulo 10^9+7 | 56 KB | no |
| `g2` | ciclo 1→2→…→100→1, k = 999 999 999 ≡ 99 (mod 100): 1 camino | 602 B | sí |
| `g3` | n = 100 con 2000 aristas al azar, k = 987 654 321 | 11 KB | no |
| `g4` | n = 100 con 9000 aristas al azar, k grande al azar | 51 KB | no |
