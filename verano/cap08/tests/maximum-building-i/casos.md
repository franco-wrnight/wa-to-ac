# Casos de prueba: Maximum Building I (CSES 1147)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap08/maximum-building-i/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 36 B | sí |
| `b1` | 1×1 libre | 6 B | sí |
| `b2` | una sola fila | 13 B | sí |
| `b3` | una sola columna | 16 B | sí |
| `b4` | una sola celda libre entre árboles | 16 B | sí |
| `b5` | alturas iguales seguidas (pila con >= vs >) | 19 B | sí |
| `b6` | tablero de ajedrez: el mejor es 1×1 | 19 B | sí |
| `b7` | el mejor es alto y angosto, no ancho y bajo | 40 B | sí |
| `r1` | chico al azar | 25 B | sí |
| `r2` | chico al azar | 10 B | sí |
| `r3` | chico al azar | 22 B | sí |
| `r4` | chico al azar | 67 B | sí |
| `g1` | 1000×1000 todo libre: respuesta 10^6 | 978 KB | no |
| `g2` | 1000×1000 con 1% de árboles al azar | 978 KB | no |
| `g3` | 1000×1000 tablero de ajedrez | 978 KB | no |
