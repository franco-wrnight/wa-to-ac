# Casos de prueba: Missing Coin Sum (CSES 2183)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap05/missing-coin-sum/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 12 B | sí |
| `b1` | n = 1 sin moneda de 1: la respuesta es 1 | 4 B | sí |
| `b2` | n = 1 con la moneda 1 | 4 B | sí |
| `b3` | potencias de 2: se forma todo hasta 2^k - 1 | 16 B | sí |
| `b4` | hueco justo: 1 2 4 9 (8 no se forma) | 10 B | sí |
| `b5` | moneda = s + 1 exacto sí sirve: 1 2 4 8 | 10 B | sí |
| `b6` | desordenado: sin ordenar se corta antes | 10 B | sí |
| `r1` | chico al azar | 16 B | sí |
| `r2` | chico al azar | 18 B | sí |
| `r3` | chico al azar | 16 B | sí |
| `g1` | n = 2·10^5: 1, 1, 2, ..., 2^29 y el resto 10^9; se forma todo (respuesta ~2·10^14) | 2.1 MB | no |
| `g2` | n = 2·10^5 puros 1: respuesta n + 1 | 391 KB | no |
| `g3` | n = 5·10^4 al azar con veinte monedas de 1 | 483 KB | no |
