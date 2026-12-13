# Casos de prueba: Longest Flight Route (CSES 1680)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap14/longest-flight-route/`.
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
| `b1` | n = 2 con el vuelo directo | 8 B | sí |
| `b2` | n = 2 con el vuelo al revés: IMPOSSIBLE | 8 B | sí |
| `b3` | vuelos repetidos | 20 B | sí |
| `b4` | el camino más largo del grafo no empieza en 1 (no sirve) | 24 B | sí |
| `b5` | nodos antes de 1 en el orden topológico, que apuntan a la ruta | 24 B | sí |
| `b6` | nodos inalcanzables desde 1 con más grado de entrada | 24 B | sí |
| `r1` | chico al azar | 53 B | sí |
| `r2` | chico al azar | 45 B | sí |
| `r3` | chico al azar | 45 B | sí |
| `r4` | chico al azar | 45 B | sí |
| `g1` | n = 10^5: una ruta que pasa por todas las ciudades, escondida entre atajos | 1.7 MB | no |
| `g2` | n = 10^5, DAG al azar sin vuelos que lleguen a n: IMPOSSIBLE | 690 KB | no |
