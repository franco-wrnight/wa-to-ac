# Casos de prueba: Labyrinth (CSES 1193)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap13/labyrinth/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 49 B | sí |
| `b1` | 1x2: A y B vecinos | 7 B | sí |
| `b2` | 1x3 con pared entre A y B: NO | 8 B | sí |
| `b3` | sin paredes alrededor: el camino puede ir por el borde del mapa | 12 B | sí |
| `b4` | B encerrada | 24 B | sí |
| `b5` | columna 5x1, B arriba de A (camino UUUU) | 14 B | sí |
| `r1` | chico al azar | 36 B | sí |
| `r2` | chico al azar | 28 B | sí |
| `r3` | chico al azar | 53 B | sí |
| `r4` | chico al azar | 32 B | sí |
| `g1` | 1000x1000 serpiente: camino de ~5·10^5 pasos | 978 KB | no |
| `g2` | 1000x1000 con 30% de paredes, A y B en esquinas opuestas, con camino | 978 KB | no |
