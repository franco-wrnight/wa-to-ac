# Casos de prueba: Counting Numbers (CSES 2220)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap12/counting-numbers/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 8 B | sí |
| `b1` | a = b = 0: el 0 cuenta | 4 B | sí |
| `b2` | a = b = 11: un solo número y es malo | 6 B | sí |
| `b3` | de 0 a 100: el 0 sí cuenta, 100 no | 6 B | sí |
| `b4` | un número válido solo | 16 B | sí |
| `b5` | a = 10^18 = b: tiene ceros vecinos | 40 B | sí |
| `b6` | todo el rango [0, 10^18] | 22 B | sí |
| `b7` | b con dígitos vecinos iguales al principio | 13 B | sí |
| `b8` | [10^18 - 1000, 10^18] | 39 B | sí |
| `r1` | rango chico al azar | 12 B | sí |
| `r2` | rango chico al azar | 10 B | sí |
| `r3` | rango chico al azar | 12 B | sí |
| `g1` | a y b grandes al azar (respuesta ~10^17) | 38 B | sí |
| `g2` | a y b grandes al azar (respuesta ~10^17) | 38 B | sí |
| `g3` | a y b grandes al azar (respuesta ~10^17) | 37 B | sí |
