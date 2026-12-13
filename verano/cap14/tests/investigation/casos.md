# Casos de prueba: Investigation (CSES 1202)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap14/investigation/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 34 B | sí |
| `b1` | n = 2, un vuelo | 10 B | sí |
| `b2` | dos vuelos idénticos 1 → 2: son dos rutas distintas | 16 B | sí |
| `b3` | la ruta con más vuelos es tan barata como la directa | 22 B | sí |
| `b4` | una ruta barata pero con más vuelos no cuenta si cuesta más | 22 B | sí |
| `b5` | 5 diamantes: 32 rutas mínimas de entre 5 y 10 vuelos | 100 B | sí |
| `r1` | chico al azar con muchos empates | 89 B | sí |
| `r2` | chico al azar con muchos empates | 65 B | sí |
| `r3` | chico al azar con muchos empates | 46 B | sí |
| `r4` | chico al azar con muchos empates | 77 B | sí |
| `r5` | chico al azar con muchos empates | 65 B | sí |
| `b6` | 30 diamantes: 2^30 rutas, más que 10^9+7 (hay que tomar módulo) | 1 KB | sí |
| `g1` | 49999 diamantes de precio 10^9: 2^49999 rutas mínimas, precio ~5·10^13 | 3.2 MB | no |
