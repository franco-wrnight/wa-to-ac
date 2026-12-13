# Casos de prueba: Maximum Median (https://codeforces.com/problemset/problem/1201/C)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap06/maximum-median/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 10 B | sí |
| `ex2` | ejemplo 2 del enunciado | 14 B | sí |
| `ex3` | ejemplo 3 del enunciado | 18 B | sí |
| `b1` | n = 1: todo va al único elemento | 6 B | sí |
| `b2` | n = 1 con a = k = 10^9: respuesta 2·10^9 (no cabe en int) | 24 B | sí |
| `b3` | desordenado: hay que ordenar antes de mirar la mitad | 10 B | sí |
| `b4` | k no alcanza para subir el bloque de iguales | 14 B | sí |
| `b5` | k alcanza justo para subir el bloque de iguales en 1 | 14 B | sí |
| `b6` | la mediana alcanza al siguiente y hay que subir ambos | 17 B | sí |
| `r1` | chico al azar | 11 B | sí |
| `r2` | chico al azar | 14 B | sí |
| `r3` | chico al azar | 11 B | sí |
| `r4` | chico al azar | 15 B | sí |
| `g1` | n = 199999 con valores hasta 1000, k = 10^9 | 760 KB | no |
| `g2` | n = 199999 todos 10^9, k = 10^9: respuesta 10^9 + k / 100000 | 2.1 MB | no |
| `g3` | n = 199999 todos 1, k = 10^9: la binaria arranca con un rango enorme | 391 KB | no |
