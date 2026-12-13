# wa-to-ac

> De `WA` a `AC`: soluciones en C++ del CSES Problem Set y la suite que las prueba.

Soluciones del [CSES Problem Set](https://cses.fi/problemset/) y una pequeña suite (`./cses`)
para compilar rápido, correr contra los tests con diff y hacer stress testing.

Requiere solo `g++`, `gcc` y `python3` (sin dependencias de pip).

## Inicio rápido

```bash
./cses new sorting/distinct 1621      # crea sorting/distinct.cpp + baja los ejemplos
# ... escribís la solución ...
./cses test sorting/distinct          # compila y corre todos los tests con diff
```

Ese es el ciclo normal: editar → `./cses test` → repetir.

> Tip: agregá un alias en tu `~/.zshrc` para usarlo desde cualquier carpeta del repo:
> `alias cses="$HOME/src/cses-solutions/cses"`

## Comandos

En todos, el archivo puede ir con o sin `.cpp` (`sorting/distinct` o `sorting/distinct.cpp`).
Cada comando tiene un alias de una letra (`n`, `b`, `r`, `t`, `s`, `f`).

| Comando | Qué hace |
|---|---|
| `./cses new <dir/nombre> [id]` | Crea la solución desde `templates/template.cpp`. Con el id (o la URL) de la tarea, baja los ejemplos. |
| `./cses test <archivo> [tests...]` | Compila (si cambió) y corre contra los tests: veredicto, tiempo, memoria y diff. |
| `./cses run <archivo> [input]` | Compila y corre. Sin input lee del teclado (terminá con Ctrl‑D); el input puede ser un archivo o el nombre de un test (`ex`, `3`). |
| `./cses build <archivo>` | Solo compila e imprime la ruta del binario. `-f` fuerza la recompilación. |
| `./cses stress <sol> <brute> <gen>` | Compara tu solución contra una fuerza bruta con inputs aleatorios. |
| `./cses fetch <archivo> [id]` | (Re)baja los ejemplos. `--all` baja todos los tests (requiere `login`). |
| `./cses import <archivo> <zip>` | Importa el zip de tests que bajaste a mano de CSES. |
| `./cses login` | Inicia sesión en CSES (para `fetch --all`). |
| `./cses info <archivo>` | Muestra la metadata (id, time limit, etc.) y cuántos tests hay. |
| `./cses clean` | Borra `.build/` (binarios y headers precompilados). |

### `test` en detalle

```
$ ./cses test sorting/distinct
▶ sorting/distinct.cpp  (4 tests, TL 1s, fast)
  AC      ex   0.002s     3.8 MB
  WA       1   0.003s     3.9 MB
    input:
    5
    2 3 2 2 3
   línea  esperado  │ tu salida
≠      1  2         │ 3
    primera diferencia: línea 1, token 1: esperado 2, obtuviste 3
  ...
✘ 3/4 AC  AC:3  WA:1  (peor tiempo 0.003s)
```

- **Veredictos:** `AC`, `WA`, `RE` (crash; muestra la señal y el stderr), `TLE` (pasó el time limit) y `??` (falta el `.out`).
- **Time limit:** se usa el de la tarea (se guarda en `meta.json` al bajar los ejemplos) o 1 s. Cambialo con `-t 2`. El tiempo sale en amarillo si pasa la mitad del TL y en rojo si lo pasa. Un programa colgado se mata a las 2.5×TL.
- **Comparación:** por tokens, como el juez de CSES: espacios y saltos de línea de más no importan.
- **Diff:** muestra el input, las líneas esperadas contra las tuyas alrededor de la primera diferencia, y el token exacto que difiere. Lo que imprimas a `stderr` (por ejemplo con `dbg`) también aparece.
- **Correr algunos tests:** `./cses test archivo 3 7 ex`.
- **Flags útiles:** `-x` para en el primer fallo, `-q` no muestra diffs, `-a` muestra el diff de todos los fallos (por defecto los primeros 3).
- Tu salida de cada test queda en `.build/out/<ruta>/<test>.out`, por si querés hacer `diff` a mano.
- Si no hay tests locales pero el archivo tiene la URL de la tarea (el template la pone en la primera línea), los ejemplos se bajan solos.

### Modo debug (`-d`)

`./cses test -d archivo` (también `run -d`, `build -d` y `stress -d`) compila con
`-O0 -g -fsanitize=address,undefined -D_GLIBCXX_DEBUG`. Detecta accesos fuera de rango en
`vector`, overflow de enteros con signo, use-after-free, etc., y muestra dónde pasó.
En este modo el TL se multiplica por 10, porque los sanitizers hacen el programa más lento.

Usalo cuando tenés un `RE` o un `WA` raro: muchos `WA` son en realidad accesos fuera de rango.

### Stress testing

Cuando falla un test y no sabés por qué (o no tenés los tests completos):

1. Escribí una fuerza bruta obviamente correcta, por ejemplo `sorting/distinct_brute.cpp`.
2. Escribí un generador que reciba una semilla en `argv[1]` e imprima un input chico:

   ```python
   # sorting/gen.py
   import random, sys
   random.seed(int(sys.argv[1]))
   n = random.randint(1, 8)
   print(n)
   print(*[random.randint(1, 5) for _ in range(n)])
   ```

3. Corré:

   ```bash
   ./cses stress sorting/distinct sorting/distinct_brute sorting/gen.py -n 1000
   ```

Al primer fallo muestra el input y el diff, y guarda el caso como test (`tests/<nombre>/stress<seed>.in/.out`),
así después `./cses test` lo sigue corriendo. El generador puede ser `.py`, `.cpp` (se compila
solo y es bastante más rápido) o cualquier ejecutable.

### Problemas con varias respuestas válidas

Algunos problemas aceptan cualquier respuesta correcta, así que comparar con el `.out` no sirve.
Para esos poné un checker en `tests/<nombre>/checker.py` (o `checker.cpp`). Recibe
`input tu_salida salida_esperada` como argumentos y sale con código 0 si la respuesta es correcta:

```python
import sys
inp, got, exp = (open(f).read().split() for f in sys.argv[1:4])
# ... validar `got` ...
sys.exit(0 if ok else 1)
```

### Tests completos de CSES

CSES deja bajar todos los tests de una tarea una vez que la resolviste, y hay que estar logueado.

- **Automático:** `./cses login` (una vez; la sesión queda en `~/.config/cses-suite/cookies.txt`
  con permisos 600), y después `./cses fetch archivo --all`.
- **Manual:** bajá el zip desde `https://cses.fi/problemset/tests/<id>/` y corré
  `./cses import archivo ~/Downloads/tests.zip`.

### Tests propios

Son archivos de texto: creá `tests/<nombre>/<algo>.in` y `<algo>.out` y `./cses test` los toma.

## Debug con `dbg(...)`

El template incluye `lib/debug.h` solo localmente (`-DLOCAL`):

```cpp
dbg(n, v, mp);   // stderr: [L12] n = 5 | v = {1, 2, 3} | mp = {(1, 2), (3, 4)}
```

Imprime vectores, sets, maps, pares, tuplas, colas, pilas, priority_queue y combinaciones de ellos.
En CSES `LOCAL` no está definido, así que `dbg` no hace nada y podés enviar el código sin borrarlo.

## Por qué compila rápido

- **Header precompilado:** `<bits/stdc++.h>` se precompila una sola vez por modo (tarda unos 3–4 s la primera vez)
  y queda en `.build/pch/`. Después cada compilación tarda unos **0.3 s** en vez de más de 1 s.
  Se incluye siempre con `-include`, así que también funciona si tu archivo usa `<iostream>` u otros headers.
- **Compilación incremental:** si el `.cpp` (y `lib/*.h`) no cambiaron desde la última compilación con los mismos
  flags, no se recompila.
- Los binarios van a `.build/bin/{fast,debug}/...`, así no ensucian las carpetas de soluciones.

## Configuración

Por variables de entorno:

| Variable | Default | |
|---|---|---|
| `CSES_CXX` | `g++` | compilador |
| `CSES_STD` | `c++20` | estándar de C++ (`c++17`, `c++23`, ...) |
| `NO_COLOR` | — | desactiva los colores |

Flags del modo normal: `-std=c++20 -O2 -pipe -Wall -Wextra -Wshadow -DLOCAL`. Para cambiar los flags
o los modos, editá `COMMON` y `MODES` al principio de `./cses`.

## Estructura del proyecto

```
cses-solutions/
├── cses                        # la herramienta (Python, un solo archivo, sin dependencias)
├── README.md
├── .gitignore
├── lib/
│   └── debug.h                 # dbg(...), solo se incluye con -DLOCAL
├── templates/
│   └── template.cpp            # template que usa `./cses new`
│
├── introductory/               # una carpeta por sección del problem set
│   ├── weird.cpp               # <sección>/<problema>.cpp
│   └── tests/
│       └── weird/              # tests de introductory/weird.cpp
│           ├── ex.in / ex.out  # ejemplo del enunciado
│           ├── 1.in / 1.out …  # tests completos (fetch --all / import) o propios
│           ├── stress<seed>.*  # casos guardados por `./cses stress`
│           ├── checker.py      # opcional, para problemas con varias respuestas
│           └── meta.json       # id de la tarea, time limit, etc.
│
├── 1069.cpp                    # soluciones sueltas en la raíz (sin sección)
├── 1083.cpp
├── 1094.cpp
├── tests/                      # tests de las soluciones sueltas de la raíz
│   ├── 1069/
│   └── 1083/
│
└── .build/                     # generado por ./cses (ignorado por git; `./cses clean` lo borra)
    ├── bin/{fast,debug}/…      # binarios + .flags (para la compilación incremental)
    ├── pch/                    # <bits/stdc++.h> precompilado por modo
    ├── out/<ruta>/<test>.out   # tu salida de cada test
    └── runner, runner.c        # helper en C que mide la memoria real (maxrss) del programa
```

Regla general: los tests de `<dir>/<nombre>.cpp` viven en `<dir>/tests/<nombre>/`.
