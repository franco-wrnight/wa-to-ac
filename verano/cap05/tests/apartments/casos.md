# Casos de prueba: Apartments (CSES 1084)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap05/apartments/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 27 B | sí |
| `b1` | n = m = 1, calza justo en el borde a + k | 12 B | sí |
| `b2` | n = m = 1, se pasa por uno (a - k - 1) | 11 B | sí |
| `b3` | k = 0: solo tamaños exactos | 22 B | sí |
| `b4` | k = 10^9 y tamaños extremos: todos aceptan todo (a + k = 2·10^9 no cabe en int) | 65 B | sí |
| `b5` | un departamento sirve a dos; hay que dárselo al que no tiene otra opción | 14 B | sí |
| `b6` | más departamentos que postulantes | 21 B | sí |
| `b7` | nadie calza | 20 B | sí |
| `r1` | chico al azar | 74 B | sí |
| `r2` | chico al azar | 69 B | sí |
| `r3` | chico al azar | 100 B | sí |
| `g1` | n = m = 5·10^4 con tamaños hasta 10^9 y k = 5000 | 966 KB | no |
| `g2` | n = m = 2·10^5 con k = 0 (respuesta = tamaños en común, contada con Counter) | 1.9 MB | no |
