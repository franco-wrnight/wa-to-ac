# Casos de prueba: Sum of Three Values (CSES 1641)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap07/sum-of-three-values/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 12 B | sí |
| `b1` | n = 1: imposible | 6 B | sí |
| `b2` | n = 2: imposible | 8 B | sí |
| `b3` | n = 3 con solución: los tres | 10 B | sí |
| `b4` | el mismo valor en tres posiciones distintas | 10 B | sí |
| `b5` | 2 + 2 + 2 = 6 pero el 2 está una sola vez: no se puede repetir posición | 10 B | sí |
| `b6` | valores 10^9: la suma de tres (3·10^9) no cabe en int | 57 B | sí |
| `b7` | solución con los tres valores más grandes y x = 10^9 | 47 B | sí |
| `r1` | chico al azar | 19 B | sí |
| `r2` | chico al azar | 47 B | sí |
| `r3` | chico al azar | 42 B | sí |
| `r4` | chico al azar | 21 B | sí |
| `r5` | chico al azar | 33 B | sí |
| `g1` | n = 5000 todos pares y x = 999999999 impar: imposible tras recorrer todo | 48 KB | no |
| `g2` | n = 5000 al azar con un trío plantado | 47 KB | no |
| `g3` | n = 5000 todos 10^9 y x = 10^9: imposible (y la suma desborda int) | 54 KB | no |
