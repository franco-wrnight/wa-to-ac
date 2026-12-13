# Casos de prueba: Tree Distances II (CSES 1133)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap15/tree-distances-ii/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 18 B | sí |
| `b1` | n = 1: un solo nodo, sin aristas (la suma es 0) | 2 B | sí |
| `b2` | n = 2 | 6 B | sí |
| `b3` | camino 1-2-...-6 en orden | 22 B | sí |
| `b4` | estrella con centro 1 | 26 B | sí |
| `b5` | estrella con centro al azar | 26 B | sí |
| `b6` | escoba: camino largo con una estrella al final | 40 B | sí |
| `b7` | árbol binario completo | 70 B | sí |
| `r1` | árbol chico al azar | 140 B | sí |
| `r2` | árbol chico al azar | 212 B | sí |
| `r3` | árbol chico al azar | 175 B | sí |
| `r4` | árbol chico al azar | 212 B | sí |
| `g1` | n = 2·10^5 al azar | 2.5 MB | no |
| `g2` | n = 2·10^5 camino con 1 en un extremo: sumas ~2·10^10 (no caben en int) y recursión de profundidad n | 2.5 MB | no |
| `g3` | n = 2·10^5 escoba mezclada (sumas grandes) | 2.5 MB | no |
