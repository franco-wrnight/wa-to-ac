# Casos de prueba: Dijkstra? (https://codeforces.com/problemset/problem/20/C)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap14/dijkstra/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 40 B | sí |
| `b1` | m = 0: no hay camino | 4 B | sí |
| `b2` | n = 2, una arista escrita al revés (no dirigido) | 10 B | sí |
| `b3` | lazos y aristas repetidas: usa la más liviana | 40 B | sí |
| `b4` | n en otro componente | 16 B | sí |
| `b5` | el camino con más aristas es más corto | 29 B | sí |
| `r1` | chico al azar | 58 B | sí |
| `r2` | chico al azar | 52 B | sí |
| `r3` | chico al azar | 52 B | sí |
| `r4` | chico al azar | 47 B | sí |
| `r5` | chico al azar | 47 B | sí |
| `g1` | n = m = 10^5: cadena por todos los vértices con pesos 10^6 y un atajo (distancia ~10^11) | 1.9 MB | no |
| `g2` | n = 10^5, m = 3·10^4 al azar, pero ninguna arista toca a n: -1 | 547 KB | no |
