# Casos de prueba: Number of Ways (https://codeforces.com/problemset/problem/466/C)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap07/number-of-ways/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 12 B | sí |
| `ex2` | ejemplo 2 del enunciado | 11 B | sí |
| `ex3` | ejemplo 3 del enunciado | 6 B | sí |
| `b1` | n = 1: no se puede cortar en tres | 4 B | sí |
| `b2` | n = 2 con ceros: tampoco | 6 B | sí |
| `b3` | n = 3 con ceros: una sola forma | 8 B | sí |
| `b4` | suma total no divisible por 3 | 10 B | sí |
| `b5` | suma total negativa: -6 = 3·(-2) | 11 B | sí |
| `b6` | s = 0 con muchos ceros: los dos cortes no pueden coincidir | 12 B | sí |
| `b7` | suma de prefijos que no cabe en int | 68 B | sí |
| `r1` | chico al azar con suma múltiplo de 3 | 13 B | sí |
| `r2` | chico al azar con suma múltiplo de 3 | 18 B | sí |
| `r3` | chico al azar con suma múltiplo de 3 | 38 B | sí |
| `r4` | chico al azar con suma múltiplo de 3 | 41 B | sí |
| `g1` | n = 5·10^5 puros ceros: respuesta C(n-1, 2) ~ 1.25·10^11 (no cabe en int) | 977 KB | no |
| `g2` | n = 5·10^5 con valores en {-1, 0, 1}: muchos prefijos empatan | 1.1 MB | no |
