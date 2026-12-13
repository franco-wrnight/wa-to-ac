# Casos de prueba: Bit Strings (CSES 1617)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap03/bit-strings/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 2 B | sí |
| `b1` | n = 1, el mínimo | 2 B | sí |
| `b2` | n = 29: 2^29 todavía es menor que 10^9 + 7 | 3 B | sí |
| `b3` | n = 30: 2^30 > 10^9 + 7, el primero en que el módulo importa | 3 B | sí |
| `b4` | n = 31: 2^31 ya no cabe en int | 3 B | sí |
| `b5` | n = 62: sin reducir, 2^63 desbordaría long long en el paso siguiente | 3 B | sí |
| `b6` | n = 64: sin reducir, 2^64 da 0 en unsigned long long | 3 B | sí |
| `b7` | n = 10^6: el máximo | 8 B | sí |
| `r1` | n al azar | 7 B | sí |
| `r2` | n al azar | 7 B | sí |
| `r3` | n al azar | 7 B | sí |
| `r4` | n al azar | 7 B | sí |
