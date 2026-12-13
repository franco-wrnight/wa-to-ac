# Casos de prueba: Round Trip (CSES 1669)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap13/round-trip/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que
en CPH un WA puede ser otra respuesta correcta.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 28 B | sí |
| `b1` | n = 2 con un camino: ir y volver por el mismo no vale | 8 B | sí |
| `b2` | triángulo: el ciclo más chico posible | 16 B | sí |
| `b3` | camino 1-2-3-4: IMPOSSIBLE | 16 B | sí |
| `b4` | el ciclo está en otro componente, lejos de la ciudad 1 | 24 B | sí |
| `b5` | bosque con varios árboles: IMPOSSIBLE | 24 B | sí |
| `r1` | chico al azar | 12 B | sí |
| `r2` | chico al azar | 28 B | sí |
| `r3` | chico al azar | 24 B | sí |
| `r4` | chico al azar | 32 B | sí |
| `g1` | n = 3·10^4, árbol al azar: IMPOSSIBLE | 330 KB | no |
| `g2` | n = 10^5, un solo ciclo que pasa por todas las ciudades (DFS muy profundo) | 1.1 MB | no |
| `g3` | n = 10^5, árbol al azar más un camino extra: un solo ciclo, largo y escondido | 1.1 MB | no |
