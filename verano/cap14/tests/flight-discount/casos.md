# Casos de prueba: Flight Discount (CSES 1195)

Generados con `python3 scripts/gentests.py` desde `soluciones/verano/cap14/flight-discount/`.
No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro
nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.

`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.
A CPH solo pasan los de menos de 8 KB (los demás llenan el panel); el set
completo, con los grandes, se corre con `./cses test`.

| caso | qué prueba | input | en CPH |
|---|---|---|---|
| `ex` | ejemplo del enunciado | 28 B | sí |
| `b1` | n = 2, un vuelo de precio 1: con cupón cuesta 0 | 10 B | sí |
| `b2` | precio impar: la mitad se redondea hacia abajo | 10 B | sí |
| `b3` | vuelos dirigidos: la vuelta n → 1 barata no sirve | 24 B | sí |
| `b4` | conviene un camino más caro con un vuelo enorme a mitad de precio | 30 B | sí |
| `b5` | camino 1 → n de 3 vuelos de 10^9: 2,5·10^9 no cabe en int | 49 B | sí |
| `b6` | vuelos repetidos entre las mismas ciudades y lazos | 34 B | sí |
| `r1` | chico al azar | 99 B | sí |
| `r2` | chico al azar | 102 B | sí |
| `r3` | chico al azar | 59 B | sí |
| `r4` | chico al azar | 74 B | sí |
| `g1` | n = 5·10^4, una cadena de vuelos de 10^9 (respuesta ~5·10^13) | 1.1 MB | no |
| `g2` | n = 5·10^4, m = 8·10^4 al azar con precios hasta 10^9 | 1.6 MB | no |
