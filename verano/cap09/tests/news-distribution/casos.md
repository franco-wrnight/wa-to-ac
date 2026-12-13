# Casos de prueba: News Distribution (https://codeforces.com/problemset/problem/1167/C)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap09/news-distribution/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 30 B | sí |
| `b1` | n = 1, m = 1 con un grupo vacío | 6 B | sí |
| `b2` | n = 1, el único usuario en su grupo | 8 B | sí |
| `b3` | puros grupos vacíos: cada uno se entera solo | 10 B | sí |
| `b4` | un grupo con todos | 18 B | sí |
| `b5` | grupos que se encadenan por un usuario en común | 32 B | sí |
| `r1` | chico al azar | 55 B | sí |
| `r2` | chico al azar | 26 B | sí |
| `r3` | chico al azar | 43 B | sí |
| `r4` | chico al azar | 89 B | sí |
| `g1` | n = 5·10^5 (el máximo), 10^5 grupos: uno de 5·10^4 y el resto vacíos | 526 KB | no |
| `g2` | n = 2·10^4, muchos grupos chicos al azar | 252 KB | no |
| `g3` | n = 50 001: 50 000 grupos de a dos, en desorden, que forman un solo camino | 662 KB | no |
