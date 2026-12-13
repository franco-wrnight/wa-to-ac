# Casos de prueba: Frog 2 (https://atcoder.jp/contests/dp/tasks/dp_b)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap11/frog-2/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 19 B | sí |
| `ex2` | ejemplo 2 del enunciado | 13 B | sí |
| `ex3` | ejemplo 3 del enunciado | 12 B | sí |
| `ex4` | ejemplo 4 del enunciado | 35 B | sí |
| `b1` | K = 1: un solo camino posible | 22 B | sí |
| `b2` | K = 100 > N: de un salto a la última | 24 B | sí |
| `b3` | N = 2, K = 1 | 12 B | sí |
| `b4` | K = N - 1: la mejor ruta usa piedras intermedias | 17 B | sí |
| `r1` | chico al azar | 71 B | sí |
| `r2` | chico al azar | 37 B | sí |
| `r3` | chico al azar | 19 B | sí |
| `r4` | chico al azar | 40 B | sí |
| `g1` | N = 10^5, K = 100 al azar (N·K = 10^7) | 477 KB | no |
| `g2` | N = 10^5, K = 1: el costo es la suma de todas las diferencias (~10^9) | 391 KB | no |
