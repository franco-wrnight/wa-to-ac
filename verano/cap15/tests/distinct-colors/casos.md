# Casos de prueba: Distinct Colors (CSES 1139)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap15/distinct-colors/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 28 B | sí |
| `b1` | n = 1 | 13 B | sí |
| `b2` | todos del mismo color | 34 B | sí |
| `b3` | todos distintos: la respuesta es el tamaño del subárbol | 46 B | sí |
| `b4` | colores hasta 10^9 (no sirve un arreglo indexado por color) | 60 B | sí |
| `b5` | aristas con el hijo antes que el padre: la raíz es 1 | 28 B | sí |
| `r1` | árbol chico al azar | 202 B | sí |
| `r2` | árbol chico al azar | 220 B | sí |
| `r3` | árbol chico al azar | 40 B | sí |
| `r4` | árbol chico al azar | 127 B | sí |
| `g1` | n = 2·10^5 al azar, 1000 colores | 3.2 MB | no |
| `g2` | n = 2·10^5 camino desde la raíz, todos distintos hasta 10^9 (recursión de profundidad n; fusionar sin small to large es cuadrático) | 4.3 MB | no |
| `g3` | n = 2·10^5 escoba (camino y estrella), colores al azar hasta 10^9 | 4.3 MB | no |
