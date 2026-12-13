# Casos de prueba: Money Sums (CSES 1745)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap12/money-sums/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 10 B | sí |
| `b1` | n = 1, moneda mínima | 4 B | sí |
| `b2` | n = 1, moneda máxima | 7 B | sí |
| `b3` | monedas repetidas: cada moneda se usa a lo más una vez | 10 B | sí |
| `b4` | potencias de 2: todas las sumas de 1 a 63 | 16 B | sí |
| `b5` | monedas grandes que no se mezclan | 13 B | sí |
| `r1` | chico al azar | 14 B | sí |
| `r2` | chico al azar | 9 B | sí |
| `r3` | chico al azar | 26 B | sí |
| `r4` | chico al azar | 24 B | sí |
| `g1` | n = 100 al azar en [1, 1000] | 396 B | no |
| `g2` | n = 100, todas 1000: suma máxima 10^5 (el bitset debe llegar hasta ahí) | 504 B | sí |
| `g3` | n = 100 todas distintas y grandes: casi todo de 1 a ~10^5 | 394 B | no |
