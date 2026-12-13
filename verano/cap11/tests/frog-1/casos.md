# Casos de prueba: Frog 1 (https://atcoder.jp/contests/dp/tasks/dp_a)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap11/frog-1/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 14 B | sí |
| `ex2` | ejemplo 2 del enunciado | 8 B | sí |
| `ex3` | ejemplo 3 del enunciado | 20 B | sí |
| `b1` | N = 2 con la diferencia máxima | 10 B | sí |
| `b2` | N = 3: conviene saltar de a 2 directo | 12 B | sí |
| `b3` | alternado alto/bajo: siempre saltar de a 2 | 45 B | sí |
| `b4` | creciente: cualquier camino cuesta lo mismo | 27 B | sí |
| `r1` | chico al azar | 28 B | sí |
| `r2` | chico al azar | 72 B | sí |
| `r3` | chico al azar | 53 B | sí |
| `r4` | chico al azar | 59 B | sí |
| `g1` | N = 10^5 al azar | 477 KB | no |
| `g2` | N = 10^5, 1 y 10^4 en bloques de 3 (costo total ~3·10^8) | 391 KB | no |
