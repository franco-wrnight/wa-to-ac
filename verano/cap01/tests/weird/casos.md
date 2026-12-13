# Casos de prueba: Weird Algorithm (CSES 1068)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap01/weird/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 2 B | sí |
| `b1` | n = 1: la secuencia es solo 1 (no entra al ciclo) | 2 B | sí |
| `b2` | n = 2: un solo paso | 2 B | sí |
| `b3` | n = 27: 111 pasos y sube hasta 9232 (la figura del libro) | 3 B | sí |
| `b4` | n = 113383: primer n cuya secuencia pasa de 2^31 - 1 (llega a 2 482 111 348) | 7 B | sí |
| `b5` | n = 159487: primer n que pasa de 2^32 - 1 (rompe también unsigned int) | 7 B | sí |
| `b6` | n = 704511: el pico más alto con n <= 10^6 (56 991 483 520) | 7 B | sí |
| `b7` | n = 837799: la secuencia más larga con n <= 10^6 (525 números) | 7 B | sí |
| `b8` | n = 10^6: el máximo permitido | 8 B | sí |
| `b9` | n = 999999: impar, el máximo menos uno | 7 B | sí |
| `r1` | n chico al azar | 3 B | sí |
| `r2` | n chico al azar | 3 B | sí |
| `r3` | n chico al azar | 4 B | sí |
| `r4` | n grande al azar | 7 B | sí |
| `r5` | n grande al azar | 7 B | sí |
| `r6` | n grande al azar | 7 B | sí |
