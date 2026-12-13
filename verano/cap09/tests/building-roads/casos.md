# Casos de prueba: Building Roads (CSES 1666)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap09/building-roads/`.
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
| `b1` | n = 2 ya conectado: 0 caminos nuevos | 8 B | sí |
| `b2` | n = 3 con un solo camino: la ciudad 3 queda sola | 8 B | sí |
| `b3` | la ciudad 1 aislada y el resto conectado | 16 B | sí |
| `b4` | ciclo completo, 0 caminos nuevos | 28 B | sí |
| `b5` | muchas ciudades aisladas y un solo camino | 9 B | sí |
| `b6` | dos componentes con ciclos dentro | 32 B | sí |
| `r1` | chico al azar | 12 B | sí |
| `r2` | chico al azar | 43 B | sí |
| `r3` | chico al azar | 50 B | sí |
| `r4` | chico al azar | 20 B | sí |
| `g1` | n = 10^5, m = 10^5 al azar (varias componentes grandes) | 1.1 MB | no |
| `g2` | n = 10^5 y un solo camino: 99 998 caminos nuevos | 18 B | no |
| `g3` | n = 5·10^4, m = 2.5·10^4 al azar (muchas componentes) | 282 KB | no |
