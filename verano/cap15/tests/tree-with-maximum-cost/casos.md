# Casos de prueba: Tree with Maximum Cost (https://codeforces.com/problemset/problem/1092/F)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap15/tree-with-maximum-cost/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | primer ejemplo del enunciado | 47 B | sí |
| `ex2` | segundo ejemplo del enunciado (n = 1) | 7 B | sí |
| `b1` | n = 2 | 10 B | sí |
| `b2` | camino con pesos iguales: conviene un extremo | 34 B | sí |
| `b3` | estrella: conviene una hoja, no el centro | 40 B | sí |
| `b4` | un nodo muy pesado: la mejor raíz es la más lejana a él | 39 B | sí |
| `b5` | valores máximos en un camino | 111 B | sí |
| `r1` | árbol chico al azar | 311 B | sí |
| `r2` | árbol chico al azar | 116 B | sí |
| `r3` | árbol chico al azar | 97 B | sí |
| `r4` | árbol chico al azar | 33 B | sí |
| `g1` | n = 2·10^5 al azar, a_i al azar | 3.7 MB | no |
| `g2` | n = 2·10^5 camino con 1 en un extremo y a_i = 2·10^5: costo ~4·10^15 (no cabe en int; recursión de profundidad n) | 3.8 MB | no |
| `g3` | n = 2·10^5 escoba mezclada, a_i al azar | 3.6 MB | no |
