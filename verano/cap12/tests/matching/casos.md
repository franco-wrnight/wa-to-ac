# Casos de prueba: Matching (https://atcoder.jp/contests/dp/tasks/dp_o)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap12/matching/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex1` | ejemplo 1 del enunciado | 20 B | sí |
| `ex2` | ejemplo 2 del enunciado | 34 B | sí |
| `ex3` | ejemplo 3 del enunciado | 4 B | sí |
| `b1` | N = 1 compatible | 4 B | sí |
| `b2` | N = 8 todos compatibles: 8! | 130 B | sí |
| `b3` | una mujer que no es compatible con nadie: 0 | 130 B | sí |
| `r1` | chico al azar | 52 B | sí |
| `r2` | chico al azar | 52 B | sí |
| `r3` | chico al azar | 100 B | sí |
| `g1` | N = 21 todos compatibles: 21! mod 10^9+7 | 885 B | sí |
| `g2` | N = 21, tres bloques de unos revueltos: 8!·7!·6! mod 10^9+7 | 885 B | sí |
| `g3` | N = 21, matriz de Hessenberg de unos revuelta: 2^20 | 885 B | sí |
