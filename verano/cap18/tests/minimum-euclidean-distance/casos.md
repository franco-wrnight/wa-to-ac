# Casos de prueba: Minimum Euclidean Distance (CSES 2194)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap18/minimum-euclidean-distance/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 18 B | sí |
| `b1` | n = 2 en esquinas opuestas: d^2 = 8·10^18 (cabe justo en long long) | 48 B | sí |
| `b2` | n = 2 vecinos | 10 B | sí |
| `b3` | todos en la misma x | 26 B | sí |
| `b4` | todos en la misma y | 33 B | sí |
| `b5` | puntos lejanos en x pero el par mínimo cruza la ventana | 26 B | sí |
| `r1` | chico al azar | 91 B | sí |
| `r2` | chico al azar | 212 B | sí |
| `r3` | chico al azar | 203 B | sí |
| `r4` | chico al azar | 40 B | sí |
| `g1` | n = 8·10^4 al azar con coordenadas hasta 10^9 | 1.6 MB | no |
| `g2` | grilla 200x200 (paso 5x7) con un punto plantado a distancia^2 5 | 625 KB | no |
| `g3` | n = 8·10^4 casi todos en la recta x = 0 (rompe el barrido sin set por y) | 667 KB | no |
