# Casos de prueba: Playlist (CSES 1141)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap07/playlist/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 18 B | sí |
| `b1` | n = 1 | 13 B | sí |
| `b2` | todas iguales: respuesta 1 | 14 B | sí |
| `b3` | todas distintas: respuesta n | 12 B | sí |
| `b4` | la repetida está antes del inicio de la ventana (no debe retroceder l) | 16 B | sí |
| `b5` | valores hasta 10^9: no sirve un arreglo indexado por canción | 38 B | sí |
| `b6` | la mejor ventana está al final | 16 B | sí |
| `r1` | chico al azar | 14 B | sí |
| `r2` | chico al azar | 37 B | sí |
| `r3` | chico al azar | 27 B | sí |
| `r4` | chico al azar | 39 B | sí |
| `g1` | n = 2·10^5 todas distintas, valores hasta 10^9 (respuesta n) | 1.9 MB | no |
| `g2` | n = 2·10^5 con 1000 valores distintos al azar | 760 KB | no |
