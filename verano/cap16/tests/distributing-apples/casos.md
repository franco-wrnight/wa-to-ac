# Casos de prueba: Distributing Apples (CSES 1716)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap16/distributing-apples/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 4 B | sí |
| `b1` | n = m = 1 | 4 B | sí |
| `b2` | un solo niño se lleva todo (n = 1, m = 10^6): 1 forma | 10 B | sí |
| `b3` | una manzana para 10^6 niños: 10^6 formas | 10 B | sí |
| `b4` | n = m = 40: el número exacto ya no cabe en 64 bits | 6 B | sí |
| `r1` | chico al azar | 5 B | sí |
| `r2` | chico al azar | 6 B | sí |
| `r3` | chico al azar | 5 B | sí |
| `g1` | n = m = 10^6: factoriales hasta 2·10^6 - 1 (no hasta 10^6) | 16 B | sí |
| `g2` | n y m grandes al azar | 14 B | sí |
| `g3` | n = 10^6, m = 2 | 10 B | sí |
