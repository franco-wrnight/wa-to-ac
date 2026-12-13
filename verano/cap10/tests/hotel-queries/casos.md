# Casos de prueba: Hotel Queries (CSES 1143)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap10/hotel-queries/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 30 B | sí |
| `b1` | n = m = 1, cabe justo (h = r) | 8 B | sí |
| `b2` | n = m = 1, no cabe | 8 B | sí |
| `b3` | el mismo hotel se vacía de a poco y después nadie cabe | 14 B | sí |
| `b4` | valores de 10^9: un grupo llena el último hotel | 47 B | sí |
| `b5` | el primer hotel que cabe está al final | 24 B | sí |
| `r1` | chico al azar | 91 B | sí |
| `r2` | chico al azar | 84 B | sí |
| `r3` | chico al azar | 54 B | sí |
| `r4` | chico al azar | 213 B | sí |
| `g1` | n = m = 2·10^5, todas las piezas = 1: el grupo i va al hotel i (búsqueda lineal = O(nm)) | 781 KB | no |
| `g2` | n = m = 3·10^4 al azar | 345 KB | no |
| `g3` | n = m = 2·10^4, hoteles crecientes y grupos grandes (cada uno va lejos) | 389 KB | no |
