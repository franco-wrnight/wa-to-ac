# Casos de prueba: Restaurant Customers (CSES 1619)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap05/restaurant-customers/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 14 B | sí |
| `b1` | n = 1 | 15 B | sí |
| `b2` | uno se va justo antes de que llegue el otro (b1 < a2, consecutivos) | 10 B | sí |
| `b3` | intervalos anidados: todos adentro a la vez | 54 B | sí |
| `b4` | disjuntos y desordenados | 18 B | sí |
| `b5` | uno largo y muchos cortos adentro | 24 B | sí |
| `r1` | chico al azar | 50 B | sí |
| `r2` | chico al azar | 160 B | sí |
| `r3` | chico al azar | 154 B | sí |
| `r4` | tiempos hasta 10^9 al azar | 989 B | sí |
| `g1` | n = 5·10^4 anidados: (1, 10^5), (2, 10^5 - 1), ...: todos a la vez | 575 KB | no |
| `g2` | n = 2·10^5 al azar con tiempos en [1, 4·10^5] | 2.6 MB | no |
