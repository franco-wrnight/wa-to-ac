# Casos de prueba: Meet in the Middle (CSES 1628)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap04/meet-in-the-middle/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 12 B | sí |
| `b1` | n = 1 y el único elemento es x | 6 B | sí |
| `b2` | n = 1 y no alcanza | 6 B | sí |
| `b3` | ningún subconjunto suma x | 12 B | sí |
| `b4` | n = 40, todos 1, x = 20: C(40, 20) = 137846528820 (no cabe en int) | 86 B | sí |
| `b5` | n = 40, todos 10^9, x = 10^9: 40 formas (las sumas llegan a 4·10^10) | 454 B | sí |
| `b6` | n = 40, potencias de 2 repetidas: muchas sumas iguales en cada mitad | 187 B | sí |
| `b7` | n = 40, todos 1, x = 1: 40 | 85 B | sí |
| `b8` | n = 39 (impar), todos 1, x = 19: C(39, 19) | 84 B | sí |
| `r1` | n chico y valores chicos al azar | 20 B | sí |
| `r2` | n chico y valores chicos al azar | 29 B | sí |
| `r3` | n chico y valores chicos al azar | 17 B | sí |
| `g1` | n = 40 con valores en [1, 20], x a la mitad de la suma total | 113 B | sí |
| `g2` | n = 40 con valores grandes; x es la suma de 20 de ellos | 367 B | sí |
