# Casos de prueba: Removing Digits (CSES 1637)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap11/removing-digits/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 3 B | sí |
| `b1` | n = 1 | 2 B | sí |
| `b2` | n = 9: un solo paso | 2 B | sí |
| `b3` | n = 10: el 0 no sirve, hay que restar 1 | 3 B | sí |
| `b4` | n = 100: muchos ceros | 4 B | sí |
| `b5` | n = 1000 | 5 B | sí |
| `r1` | n chico al azar | 4 B | sí |
| `r2` | n chico al azar | 4 B | sí |
| `r3` | n chico al azar | 4 B | sí |
| `r4` | n mediano al azar | 6 B | sí |
| `r5` | n mediano al azar | 6 B | sí |
| `g1` | n = 10^6 (el máximo) | 8 B | sí |
| `g2` | n = 999 999 | 7 B | sí |
| `g3` | n grande al azar | 7 B | sí |
