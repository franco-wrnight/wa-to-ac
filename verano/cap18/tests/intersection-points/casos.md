# Casos de prueba: Intersection Points (CSES 1740)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap18/intersection-points/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 26 B | sí |
| `b1` | n = 1 | 23 B | sí |
| `b2` | una cruz que usa todo el rango | 44 B | sí |
| `b3` | solo horizontales: 0 | 26 B | sí |
| `b4` | vertical que pasa justo al lado del extremo de una horizontal | 27 B | sí |
| `b5` | grilla 3x3: 9 cruces | 56 B | sí |
| `r1` | chico al azar | 99 B | sí |
| `r2` | chico al azar | 187 B | sí |
| `r3` | chico al azar | 273 B | sí |
| `r4` | chico al azar | 238 B | sí |
| `g1` | 46 341 horizontales x 46 341 verticales que se cruzan todas: 2 147 488 281 > 2^31 - 1 | 2.3 MB | no |
| `g2` | n = 2·10^4 al azar, coordenadas hasta 10^6 y largos hasta 10^5 | 577 KB | no |
