# Casos de prueba: New Roads Queries (CSES 2101)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap09/new-roads-queries/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 34 B | sí |
| `b1` | n = 2, un camino: día 1 | 18 B | sí |
| `b2` | solo bucles y caminos repetidos: el día que cuenta es el primero útil | 38 B | sí |
| `b3` | n = 2 y solo un bucle: nunca se conectan (-1) | 14 B | sí |
| `b4` | la conexión llega por un camino largo armado al revés | 46 B | sí |
| `b5` | estrella: el día de cada par es el de la hoja más nueva | 46 B | sí |
| `r1` | chico al azar | 99 B | sí |
| `r2` | chico al azar | 187 B | sí |
| `r3` | chico al azar | 263 B | sí |
| `r4` | chico al azar | 244 B | sí |
| `g1` | n = 2·10^5 (el máximo), m = q = 6·10^4 al azar (muchos -1) | 1.5 MB | no |
| `g2` | n = 6·10^4: un camino largo construido en desorden, 6·10^4 consultas | 1.3 MB | no |
