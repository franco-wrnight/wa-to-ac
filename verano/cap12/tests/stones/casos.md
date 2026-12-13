# Casos de prueba: Stones (https://atcoder.jp/contests/dp/tasks/dp_k)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap12/stones/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 8 B | sí |
| `ex2` | ejemplo 2 del enunciado | 8 B | sí |
| `ex3` | ejemplo 3 del enunciado | 8 B | sí |
| `ex4` | ejemplo 4 del enunciado | 11 B | sí |
| `ex5` | ejemplo 5 del enunciado | 11 B | sí |
| `ex6` | ejemplo 6 del enunciado | 11 B | sí |
| `b1` | K = 1, a = {1}: el primero saca la única piedra | 6 B | sí |
| `b2` | a_N = K: el primero gana de una | 10 B | sí |
| `b3` | a = {2}, K = 3: queda 1 piedra y nadie puede jugar más | 6 B | sí |
| `b4` | a = {2}, K = 5: 5 → 3 → 1 y al primero no le queda jugada | 6 B | sí |
| `b5` | a = {2}, K = 4: 4 → 2 → 0, gana el segundo | 6 B | sí |
| `r1` | chico al azar | 11 B | sí |
| `r2` | chico al azar | 36 B | sí |
| `r3` | chico al azar | 10 B | sí |
| `g1` | N = 100, a = 1..100, K = 10^5 (no múltiplo de 101) | 303 B | sí |
| `g2` | N = 100, a = 1..100, K = 99990 = 101·990 | 302 B | sí |
| `g3` | N = 100 impares 1..199, K = 10^5 par | 356 B | sí |
