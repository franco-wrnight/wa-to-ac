# Casos de prueba: Multiplication Table (https://codeforces.com/problemset/problem/448/D)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap06/multiplication-table/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 6 B | sí |
| `ex2` | ejemplo 2 del enunciado | 6 B | sí |
| `ex3` | ejemplo 3 del enunciado | 7 B | sí |
| `b1` | n = m = k = 1 | 6 B | sí |
| `b2` | k = n·m: el máximo de la tabla | 7 B | sí |
| `b3` | una sola columna (m = 1): la respuesta es k | 6 B | sí |
| `b4` | valores repetidos: en 6×6 el 6 aparece 4 veces | 7 B | sí |
| `r1` | chico al azar | 8 B | sí |
| `r2` | chico al azar | 9 B | sí |
| `r3` | chico al azar | 10 B | sí |
| `r4` | chico al azar | 9 B | sí |
| `g1` | n = m = 5·10^5, k = n·m: respuesta 2.5·10^11 (no cabe en int) | 27 B | sí |
| `g2` | n = m = 5·10^5, k = n·m - 3: el (n-1)^2, justo debajo de los dos n·(n-1) | 27 B | sí |
| `g3` | n = m = 5·10^5, k al azar | 25 B | sí |
| `g4` | n = 1, m = 5·10^5, k = m | 16 B | sí |
| `g5` | n = 5·10^5, m = 1, k = 1 | 11 B | sí |
