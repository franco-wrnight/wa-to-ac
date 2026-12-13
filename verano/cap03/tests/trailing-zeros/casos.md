# Casos de prueba: Trailing Zeros (CSES 1618)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap03/trailing-zeros/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 3 B | sí |
| `b1` | n = 1: 1! = 1, sin ceros | 2 B | sí |
| `b2` | n = 4: 24, todavía sin ceros | 2 B | sí |
| `b3` | n = 5: 120, el primer cero | 2 B | sí |
| `b4` | n = 24: justo antes del primer 25 | 3 B | sí |
| `b5` | n = 25: aporta dos factores 5 (contar solo n/5 da 5 en vez de 6) | 3 B | sí |
| `b6` | n = 125: aporta tres factores 5 | 4 B | sí |
| `b7` | n = 3125 = 5^5 | 5 B | sí |
| `b8` | n = 5^12 = 244140625: la potencia de 5 más grande <= 10^9 | 10 B | sí |
| `b9` | n = 10^9: el máximo | 11 B | sí |
| `b10` | n = 10^9 - 1 | 10 B | sí |
| `r1` | n chico al azar | 4 B | sí |
| `r2` | n chico al azar | 5 B | sí |
| `r3` | n chico al azar | 5 B | sí |
| `r4` | n grande al azar | 10 B | sí |
| `r5` | n grande al azar | 10 B | sí |
| `r6` | n grande al azar | 9 B | sí |
