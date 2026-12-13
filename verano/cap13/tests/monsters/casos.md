# Casos de prueba: Monsters (CSES 1194)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap13/monsters/`.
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
| `b1` | 1x1: A ya está en el borde (YES con 0 pasos y camino vacío) | 6 B | sí |
| `b2` | A en el borde aunque haya un monstruo al lado: escapa sin moverse | 8 B | sí |
| `b3` | A y un monstruo a la misma distancia de la única salida: NO (empate pierde) | 28 B | sí |
| `b4` | el monstruo está un paso más lejos de la salida: YES | 32 B | sí |
| `b5` | sin monstruos pero A encerrada: NO | 22 B | sí |
| `b6` | sin monstruos: cualquier camino al borde sirve | 28 B | sí |
| `b7` | monstruo encerrado que no puede salir de su pieza | 22 B | sí |
| `r1` | chico al azar | 49 B | sí |
| `r2` | chico al azar | 52 B | sí |
| `r3` | chico al azar | 28 B | sí |
| `r4` | chico al azar | 44 B | sí |
| `g1` | 1000x1000 serpiente con un monstruo pegado detrás: YES con ~5·10^5 pasos | 978 KB | no |
| `g2` | 1000x1000 serpiente con un monstruo cerca de la salida: NO | 978 KB | no |
| `g3` | 1000x1000 con 25% de paredes, A al centro y 30 monstruos: YES | 978 KB | no |
