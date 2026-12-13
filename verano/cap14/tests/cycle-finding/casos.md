# Casos de prueba: Cycle Finding (CSES 1197)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap14/cycle-finding/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 36 B | sí |
| `b1` | n = 1 con un lazo negativo | 11 B | sí |
| `b2` | n = 1 con un lazo positivo | 10 B | sí |
| `b3` | ciclo de suma 0: no es negativo | 24 B | sí |
| `b4` | el ciclo negativo no es alcanzable desde 1 | 30 B | sí |
| `b5` | aristas negativas sin ciclo (DAG) | 41 B | sí |
| `b6` | dos aristas en sentidos opuestos: ciclo de 2 nodos | 17 B | sí |
| `b7` | aristas repetidas: la barata cierra el ciclo negativo | 24 B | sí |
| `r1` | chico al azar | 59 B | sí |
| `r2` | chico al azar | 26 B | sí |
| `r3` | chico al azar | 65 B | sí |
| `r4` | chico al azar | 41 B | sí |
| `r5` | chico al azar | 58 B | sí |
| `g1` | n = 2500, m = 5000, DAG con pesos de todo signo: NO | 95 KB | no |
| `g2` | cadena de 2499 aristas de -10^9 más atajos hacia adelante: NO (y overflow en int) | 99 KB | no |
| `g3` | un ciclo negativo de 2500 nodos (suma -1) entre aristas positivas | 94 KB | no |
