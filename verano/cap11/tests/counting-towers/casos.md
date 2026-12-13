# Casos de prueba: Counting Towers (CSES 2413)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap11/counting-towers/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 11 B | sí |
| `b1` | n = 1: 2 torres | 4 B | sí |
| `b2` | n = 1..8 (los que la fuerza bruta puede contar) | 18 B | sí |
| `b3` | n = 10^6 (el máximo), solo | 10 B | sí |
| `b4` | n repetidos | 10 B | sí |
| `r1` | t chico, n al azar | 17 B | sí |
| `r2` | t chico, n al azar | 12 B | sí |
| `r3` | t chico, n al azar | 41 B | sí |
| `g1` | t = 100, n grandes al azar | 704 B | sí |
| `g2` | t = 100, todos n = 10^6 | 804 B | sí |
