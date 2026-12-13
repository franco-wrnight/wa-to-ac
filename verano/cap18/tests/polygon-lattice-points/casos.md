# Casos de prueba: Polygon Lattice Points (CSES 2193)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap18/polygon-lattice-points/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 18 B | sí |
| `b1` | triángulo mínimo (área 1/2): 0 adentro, 3 en el borde | 14 B | sí |
| `b2` | cuadrado 2x2 en sentido horario | 18 B | sí |
| `b3` | vértices colineales en un lado | 22 B | sí |
| `b4` | polígono no convexo (forma de L) | 26 B | sí |
| `b5` | triángulo flaco: lados con gcd 1 y 2 | 16 B | sí |
| `b6` | cuadrado [-10^9, 10^9]^2: el doble del área es 8·10^18 (justo bajo el límite de long long) | 94 B | sí |
| `b7` | triángulo enorme con lados de gcd 1 | 70 B | sí |
| `r1` | estrellado chico al azar | 38 B | sí |
| `r2` | estrellado chico al azar | 32 B | sí |
| `r3` | estrellado chico al azar | 43 B | sí |
| `r4` | estrellado chico al azar | 36 B | sí |
| `g1` | n = 7·10^4 estrellado al azar con coordenadas hasta 10^9 | 1.4 MB | no |
| `g2` | n = 10^5 estrellado con coordenadas hasta 10^3 (muchos puntos en los lados) | 859 KB | no |
