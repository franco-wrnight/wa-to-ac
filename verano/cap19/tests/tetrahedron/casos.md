# Casos de prueba: Tetrahedron (https://codeforces.com/problemset/problem/166/E)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap19/tetrahedron/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | primer ejemplo del enunciado | 2 B | sí |
| `ex2` | segundo ejemplo del enunciado | 2 B | sí |
| `b1` | n = 1: no se puede volver en un paso | 2 B | sí |
| `b2` | n = 3 | 2 B | sí |
| `b3` | n = 20: la respuesta (3^20 + 3)/4 = 871 696 101 todavía no necesita módulo | 3 B | sí |
| `b4` | n = 21: el primer n en que la respuesta pasa 10^9+7 (hace falta el módulo) | 3 B | sí |
| `r1` | n mediano al azar | 6 B | sí |
| `r2` | n mediano al azar | 6 B | sí |
| `r3` | n mediano al azar | 5 B | sí |
| `g1` | n = 10^7 (el máximo) | 9 B | sí |
| `g2` | n = 10^7 - 1 (impar) | 8 B | sí |
