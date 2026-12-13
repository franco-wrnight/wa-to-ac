# Casos de prueba: School Dance (CSES 1696)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap19/school-dance/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 22 B | sí |
| `b1` | n = m = k = 1 | 10 B | sí |
| `b2` | todos quieren con la misma niña: 1 pareja | 22 B | sí |
| `b3` | trampa para el codicioso: hay que reasignar (camino aumentante) | 26 B | sí |
| `b4` | perfecto en cadena: cada niño i con las niñas i e i+1 | 42 B | sí |
| `b5` | niños y niñas que nadie elige | 18 B | sí |
| `r1` | chico al azar | 34 B | sí |
| `r2` | chico al azar | 30 B | sí |
| `r3` | chico al azar | 34 B | sí |
| `r4` | chico al azar | 18 B | sí |
| `g1` | n = m = 500, k = 1000 al azar | 7 KB | no |
| `g2` | escalera de 500 (niño i con niñas i+1 e i): caminos aumentantes largos | 7 KB | no |
| `g3` | 500 niños y 2 niñas con todas las parejas: respuesta 2 | 6 KB | sí |
