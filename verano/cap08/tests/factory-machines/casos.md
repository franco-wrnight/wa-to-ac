# Casos de prueba: Factory Machines (CSES 1620)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap08/factory-machines/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 10 B | sí |
| `b1` | n = t = k = 1 | 6 B | sí |
| `b2` | una máquina: la respuesta es k·t | 6 B | sí |
| `b3` | n = 1, k = t = 10^9: respuesta 10^18 (cabe justo en long long) | 24 B | sí |
| `b4` | dos máquinas k = 10^9, t = 10^9: respuesta 5·10^17 | 35 B | sí |
| `b5` | una máquina rapidísima y otras lentas | 15 B | sí |
| `r1` | chico al azar | 17 B | sí |
| `r2` | chico al azar | 14 B | sí |
| `r3` | chico al azar | 9 B | sí |
| `r4` | chico al azar | 15 B | sí |
| `g1` | n = 2·10^5 máquinas k = 10^9 y t = 10^9: respuesta 5·10^12 | 2.1 MB | no |
| `g2` | n = 2·10^5 máquinas k = 1, t = 10^9: con hi = 10^18 y sin cortar la suma, desborda | 391 KB | no |
| `g3` | n = 5·10^4 con k al azar, t = 10^5 (confirmado simulando con heap) | 483 KB | no |
