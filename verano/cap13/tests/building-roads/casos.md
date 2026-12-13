# Casos de prueba: Building Roads (CSES 1666)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap13/building-roads/`.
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
| `b1` | n = 2 ya conectado: 0 caminos | 8 B | sí |
| `b2` | n = 5 con un solo camino: 3 caminos nuevos | 8 B | sí |
| `b3` | ciudades aisladas al final | 16 B | sí |
| `b4` | la ciudad 1 aislada | 12 B | sí |
| `r1` | chico al azar | 24 B | sí |
| `r2` | chico al azar | 14 B | sí |
| `r3` | chico al azar | 9 B | sí |
| `r4` | chico al azar | 46 B | sí |
| `g1` | n = m = 10^5 al azar (un componente gigante y miles chicos) | 1.1 MB | no |
| `g2` | n = 10^5, m = 1: hay que construir 99998 caminos | 18 B | no |
| `g3` | n = 10^5, un solo camino largo con los nodos revueltos: DFS recursivo profundo | 1.1 MB | no |
