# Casos de prueba: Police Chase (CSES 1695)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap19/police-chase/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 24 B | sí |
| `b1` | n = 2 con la calle directa | 8 B | sí |
| `b2` | 1 y n ya están desconectados: 0 calles | 12 B | sí |
| `b3` | calles escritas al revés (b a) | 12 B | sí |
| `b4` | dos caminos disjuntos | 24 B | sí |
| `b5` | cuello de botella en el medio (puente) | 32 B | sí |
| `b6` | trampa: hay que usar una arista en el sentido contrario del flujo | 36 B | sí |
| `r1` | chico al azar | 40 B | sí |
| `r2` | chico al azar | 45 B | sí |
| `r3` | chico al azar | 32 B | sí |
| `r4` | chico al azar | 36 B | sí |
| `g1` | n = 500, m = 1000 al azar | 7 KB | sí |
| `g2` | K45 (990 calles) con 1 adentro y n = 55 al final de una cola: corte 1 | 5 KB | sí |
| `g3` | K44 más n = 45 unido a todos salvo a 1: el corte son las 43 calles de n | 5 KB | sí |
| `g4` | dos K32 (1 en uno, n = 64 en el otro) unidos por 8 puentes: corte 8 en el medio | 6 KB | sí |
