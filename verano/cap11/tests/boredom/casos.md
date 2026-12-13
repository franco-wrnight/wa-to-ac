# Casos de prueba: Boredom (https://codeforces.com/problemset/problem/455/A)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap11/boredom/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 6 B | sí |
| `ex2` | ejemplo 2 del enunciado | 8 B | sí |
| `ex3` | ejemplo 3 del enunciado | 20 B | sí |
| `b1` | n = 1 | 4 B | sí |
| `b2` | n = 1 con el valor máximo | 9 B | sí |
| `b3` | valores 10^5 - 1 y 10^5 (borde del arreglo de conteos) | 22 B | sí |
| `b4` | muchos 1 contra un 2: conviene tomar los 1 | 10 B | sí |
| `b5` | tramos separados: se suman independientes | 14 B | sí |
| `r1` | chico al azar | 25 B | sí |
| `r2` | chico al azar | 49 B | sí |
| `r3` | chico al azar | 31 B | sí |
| `r4` | chico al azar | 27 B | sí |
| `g1` | n = 10^5 todos 10^5: 10^10 puntos, no cabe en int | 684 KB | no |
| `g2` | n = 10^5 al azar en [1, 10^5] | 575 KB | no |
| `g3` | n = 10^5 en [1, 1000] (muchos repetidos, tramo largo) | 380 KB | no |
