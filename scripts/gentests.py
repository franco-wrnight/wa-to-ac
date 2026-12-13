#!/usr/bin/env python3
"""gentests — genera y verifica los tests de los ejercicios del libro.

Cada problema vive en soluciones/<ruta>/<problema>/ con tres archivos:
  ref.cpp          solución de referencia (la que calcula las salidas esperadas)
  brute.py|.cpp    fuerza bruta obviamente correcta (lenta, sin trucos)
  gen.py           validar(input), aleatorio(rng), casos(rng) y TITULO/URL/TL/ML

Para cada uno, antes de escribir nada:
  1. valida que todos los inputs respeten el formato y las restricciones (gen.validar);
  2. stress: compara ref contra brute en N inputs aleatorios chicos;
  3. corre ref compilada con sanitizers en los casos fijos (un overflow con signo o un acceso
     fuera de rango aborta) y la compara con la respuesta conocida, si la hay, y con brute,
     si termina a tiempo; todo caso tiene que quedar confirmado por al menos una de las dos;
  4. mide ref con -O2 en cada caso: tiene que caber holgada en el time limit.
Si todo pasa, escribe <ruta>/tests/<problema>/{nombre}.in/.out, casos.md y meta.json.

Uso:
  python3 scripts/gentests.py verano/cap01                 # todos los problemas del capítulo
  python3 scripts/gentests.py verano/cap01 weird -n 3000   # uno, con más stress
  python3 scripts/gentests.py verano/cap01 --check         # solo verifica, no escribe nada
"""
import argparse
import importlib.util
import json
import os
import random
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True  # que importar los gen.py no deje __pycache__ en soluciones/
ROOT = Path(__file__).resolve().parent.parent
SOLS = ROOT / "soluciones"
BUILD = ROOT / ".build" / "gentests"
CXX = os.environ.get("CSES_CXX", "g++")
FLAGS = {
    "fast": ["-std=gnu++20", "-O2", "-pipe"],
    "san": ["-std=gnu++20", "-O1", "-g", "-pipe", "-fsanitize=address,undefined",
            "-fno-sanitize-recover=all", "-fno-omit-frame-pointer", "-D_GLIBCXX_DEBUG"],
}
BRUTE_TIMEOUT = 3.0   # s; si la fuerza bruta no termina, el caso se confirma por respuesta conocida
CPH_MAX_KB = 8        # mismo umbral que `./cses cph`: más grande que esto solo va a ./cses test
WORKERS = os.cpu_count() or 2
COLOR = sys.stdout.isatty() and not os.environ.get("NO_COLOR")


def c(t, code): return f"\033[{code}m{t}\033[0m" if COLOR else str(t)
def red(t): return c(t, "1;31")
def green(t): return c(t, "1;32")
def yellow(t): return c(t, "1;33")
def dim(t): return c(t, "2")
def bold(t): return c(t, "1")


class Falla(Exception):
    pass


def compilar(src, modo):
    out = BUILD / modo / src.relative_to(SOLS).with_suffix("")
    stamp = out.with_name(out.name + ".flags")
    flags = FLAGS[modo]
    if out.exists() and stamp.exists() and stamp.read_text() == " ".join(flags) \
            and out.stat().st_mtime >= src.stat().st_mtime:
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([CXX, *flags, str(src), "-o", str(out)], capture_output=True, text=True)
    if r.returncode != 0:
        raise Falla(f"no compila {src.relative_to(ROOT)}:\n{r.stderr}")
    stamp.write_text(" ".join(flags))
    return out


def correr(cmd, inp, timeout):
    """Devuelve (stdout, stderr, segundos); stdout None si se pasó del timeout o falló."""
    env = dict(os.environ, ASAN_OPTIONS="detect_leaks=0", UBSAN_OPTIONS="print_stacktrace=1")
    t = time.perf_counter()
    try:
        r = subprocess.run(cmd, input=inp.encode(), capture_output=True, timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return None, "timeout", timeout
    dt = time.perf_counter() - t
    err = r.stderr.decode(errors="replace")
    if r.returncode != 0:
        return None, f"código de salida {r.returncode}\n{err}", dt
    return r.stdout.decode(), err, dt


def iguales(a, b):
    return a.split() == b.split()


CHK = None  # chequear(inp, salida, esperado) del checker.py del problema, si tiene varias respuestas


def acepta(inp, salida, esperado):
    if CHK is None:
        return iguales(salida, esperado)
    try:
        CHK(inp, salida, esperado)
        return True
    except (AssertionError, ValueError, IndexError) as e:
        print(dim(f"      checker: {e}"))
        return False


def recorte(s, n=300):
    s = s if len(s) <= n else s[:n] + f"… ({len(s)} caracteres)"
    return "\n".join("      " + ln for ln in s.splitlines())


def cargar_gen(path):
    spec = importlib.util.spec_from_file_location(f"gen_{path.parent.name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for attr in ("TITULO", "URL", "TL", "ML", "validar", "aleatorio", "casos"):
        if not hasattr(mod, attr):
            raise Falla(f"{path.relative_to(ROOT)} no define {attr}")
    return mod


def validar(gen, nombre, inp):
    try:
        gen.validar(inp)
    except AssertionError as e:
        raise Falla(f"input inválido en {nombre}: {e}\n{recorte(inp)}")


def stress(ref, brute, gen, n, seed):
    inputs = []
    for i in range(1, n + 1):
        inp = gen.aleatorio(random.Random(seed * 1_000_003 + i))
        validar(gen, f"aleatorio #{i}", inp)
        inputs.append(inp)

    def uno(inp):
        return correr(ref, inp, 10), correr(brute, inp, BRUTE_TIMEOUT)

    with ThreadPoolExecutor(WORKERS) as ex:
        for i, (inp, ((ro, re_, _), (bo, be, _))) in enumerate(zip(inputs, ex.map(uno, inputs)), 1):
            if bo is None:
                raise Falla(f"stress #{i}: la fuerza bruta falló ({be.strip()[:200]})\n{recorte(inp)}")
            if ro is None:
                raise Falla(f"stress #{i}: la referencia falló ({re_.strip()[:400]})\n{recorte(inp)}")
            if not acepta(inp, ro, bo):
                raise Falla(f"stress #{i}: ref y brute difieren\n    input:\n{recorte(inp)}\n"
                            f"    ref:\n{recorte(ro)}\n    brute:\n{recorte(bo)}")


def verificar_casos(ref_san, ref_fast, brute, gen, casos):
    """Devuelve [(nombre, desc, inp, out, confirmado_por, tiempo)] o lanza Falla."""
    nombres = [k[0] for k in casos]
    if len(set(nombres)) != len(nombres):
        raise Falla("hay nombres de casos repetidos")
    for nombre, _, inp, _ in casos:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", nombre):
            raise Falla(f"nombre de caso inválido: {nombre!r}")
        validar(gen, nombre, inp)

    def uno(caso):
        nombre, _, inp, _ = caso
        return correr(ref_san, inp, 60), correr(brute, inp, BRUTE_TIMEOUT)

    with ThreadPoolExecutor(WORKERS) as ex:
        res = list(ex.map(uno, casos))
    hechos = []
    for (nombre, desc, inp, esperado), ((ro, re_, _), (bo, _, _)) in zip(casos, res):
        if ro is None:
            raise Falla(f"{nombre}: la referencia con sanitizers falló:\n{recorte(re_, 1500)}")
        por = []
        if esperado is not None:
            if not acepta(inp, ro, esperado):
                raise Falla(f"{nombre}: ref no coincide con la respuesta conocida\n"
                            f"    ref:\n{recorte(ro)}\n    esperado:\n{recorte(esperado)}")
            por.append("respuesta conocida")
        if bo is not None:
            if not acepta(inp, ro, bo):
                raise Falla(f"{nombre}: ref y brute difieren\n    ref:\n{recorte(ro)}\n"
                            f"    brute:\n{recorte(bo)}")
            por.append("brute")
        if not por:
            raise Falla(f"{nombre}: nadie confirma la salida (sin respuesta conocida y brute "
                        f"no terminó en {BRUTE_TIMEOUT:g}s)")
        hechos.append([nombre, desc, inp, ro, por, 0.0])
    # tiempos con -O2, uno a la vez para que la medición no compita por CPU
    for h in hechos:
        out, err, dt = correr(ref_fast, h[2], max(gen.TL * 5, 5))
        if out is None or not iguales(out, h[3]):
            raise Falla(f"{h[0]}: ref con -O2 falla o da otra salida que con sanitizers ({err[:200]})")
        h[5] = dt
    return hechos


def kb(nbytes):
    return f"{nbytes} B" if nbytes < 1024 else f"{nbytes / 1024:.0f} KB" if nbytes < 1 << 20 \
        else f"{nbytes / (1 << 20):.1f} MB"


def escribir(tdir, gen, ruta_sol, hechos):
    tdir.mkdir(parents=True, exist_ok=True)
    mp = tdir / "meta.json"
    meta = json.loads(mp.read_text()) if mp.exists() else {}
    nuevos = [h[0] for h in hechos]
    for viejo in meta.get("generados", "").split():
        if viejo not in nuevos:
            for suf in (".in", ".out"):
                (tdir / f"{viejo}{suf}").unlink(missing_ok=True)
    cambiados = 0
    for nombre, _, inp, out, _, _ in hechos:
        for suf, txt in ((".in", inp), (".out", out)):
            p = tdir / f"{nombre}{suf}"
            if not p.exists() or p.read_text() != txt:
                p.write_text(txt)
                cambiados += suf == ".in"
    m = re.search(r"cses\.fi/problemset/task/(\d+)", gen.URL)
    if m:
        meta["id"] = int(m.group(1))
    meta.update(title=gen.TITULO, url=gen.URL, time_limit=gen.TL, memory_limit_mb=gen.ML,
                generados=" ".join(nuevos))
    mp.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n")

    juez = f"CSES {meta['id']}" if m else gen.URL
    filas = []
    for nombre, desc, inp, out, por, _ in hechos:
        tam = len(inp.encode()) + len(out.encode())
        cph = "sí" if tam <= CPH_MAX_KB * 1024 else "no"
        filas.append(f"| `{nombre}` | {desc} | {kb(len(inp.encode()))} | {cph} |")
    (tdir / "casos.md").write_text(
        f"# Casos de prueba: {gen.TITULO} ({juez})\n\n"
        f"Generados con `python3 scripts/gentests.py` desde `{ruta_sol}/`.\n"
        "No los edites a mano: se sobrescriben al regenerar. Para agregar casos tuyos usa otro\n"
        "nombre (por ejemplo `mio1.in` / `mio1.out`); esos no se tocan.\n\n"
        "`ex` es el ejemplo del enunciado, `b*` son bordes, `r*` aleatorios y `g*` grandes.\n"
        f"A CPH solo pasan los de menos de {CPH_MAX_KB} KB (los demás llenan el panel); el set\n"
        "completo, con los grandes, se corre con `./cses test`.\n\n"
        + ("**Varias respuestas válidas:** `./cses test` usa `checker.py`; CPH compara exacto, así que\n"
           "en CPH un WA puede ser otra respuesta correcta.\n\n" if (tdir / "checker.py").exists() or CHK else "")
        +
        "| caso | qué prueba | input | en CPH |\n|---|---|---|---|\n" + "\n".join(filas) + "\n")
    return cambiados


def comparar_existentes(tdir, hechos):
    malos = []
    for nombre, _, inp, out, _, _ in hechos:
        pi, po = tdir / f"{nombre}.in", tdir / f"{nombre}.out"
        if not pi.exists() or not po.exists():
            malos.append(f"{nombre} (no existe)")
        elif pi.read_text() != inp or not iguales(po.read_text(), out):
            malos.append(f"{nombre} (distinto)")
    return malos


def procesar(ruta, pdir, a):
    global CHK
    gen = cargar_gen(pdir / "gen.py")
    chk = pdir / "checker.py"
    CHK = None
    if chk.exists():
        spec = importlib.util.spec_from_file_location(f"chk_{pdir.name}", chk)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        CHK = mod.chequear
    ref = pdir / "ref.cpp"
    brute = next((p for p in (pdir / "brute.py", pdir / "brute.cpp") if p.exists()), None)
    if not ref.exists() or brute is None:
        raise Falla(f"faltan ref.cpp o brute.py/.cpp en {pdir.relative_to(ROOT)}")
    ref_fast, ref_san = [str(compilar(ref, "fast"))], [str(compilar(ref, "san"))]
    brute_cmd = [sys.executable, str(brute)] if brute.suffix == ".py" \
        else [str(compilar(brute, "fast"))]

    t = time.time()
    stress(ref_san, brute_cmd, gen, a.n, a.seed)
    print(f"  stress  {a.n} inputs aleatorios: ref = brute {green('✔')} {dim(f'({time.time() - t:.1f}s)')}")

    hechos = verificar_casos(ref_san, ref_fast, brute_cmd, gen, gen.casos(random.Random(a.seed)))
    por_brute = sum("brute" in h[4] for h in hechos)
    por_conocida = sum("respuesta conocida" in h[4] for h in hechos)
    print(f"  casos   {len(hechos)} válidos, ref limpia con sanitizers {green('✔')}  "
          + dim(f"(confirmados: {por_brute} por brute, {por_conocida} por respuesta conocida)"))
    peor = max(hechos, key=lambda h: h[5])
    col = green if peor[5] <= gen.TL / 4 else yellow if peor[5] <= gen.TL / 2 else red
    print(f"  tiempo  peor caso de ref con -O2: {col(f'{peor[5]:.3f}s')} en {peor[0]} "
          + dim(f"(TL {gen.TL:g}s)"))
    if peor[5] > gen.TL / 2:
        raise Falla("la referencia usa más de la mitad del time limit: revisa ref.cpp o los casos")

    tdir = ROOT / ruta / "tests" / pdir.name
    if a.check:
        malos = comparar_existentes(tdir, hechos)
        if malos:
            raise Falla("los tests guardados no coinciden: " + ", ".join(malos))
        print(f"  check   tests en {tdir.relative_to(ROOT)}/ al día {green('✔')}")
    else:
        n = escribir(tdir, gen, (pdir.relative_to(ROOT)).as_posix(), hechos)
        if chk.exists():
            (tdir / "checker.py").write_text(chk.read_text())
        else:
            (tdir / "checker.py").unlink(missing_ok=True)
        print(f"  escrito {tdir.relative_to(ROOT)}/ " + dim(f"({len(hechos)} casos, {n} nuevos o cambiados)"))
        src = ROOT / ruta / f"{pdir.name}.cpp"
        if not src.exists():
            print(yellow(f"  ojo: no existe {src.relative_to(ROOT)} (créalo con ./cses new)"))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ruta", help="carpeta de ejercicios, ej: verano/cap01")
    ap.add_argument("problemas", nargs="*", help="solo estos (default: todos)")
    ap.add_argument("-n", type=int, default=1000, help="iteraciones de stress (default 1000)")
    ap.add_argument("--seed", type=int, default=1, help="semilla (default 1)")
    ap.add_argument("--check", action="store_true", help="verificar sin escribir")
    a = ap.parse_args()

    ruta = Path(a.ruta).as_posix().strip("/")
    base = SOLS / ruta
    if not base.is_dir():
        sys.exit(red("error: ") + f"no existe {base.relative_to(ROOT)}")
    dirs = sorted(p for p in base.iterdir() if (p / "gen.py").exists())
    if a.problemas:
        dirs = [p for p in dirs if p.name in a.problemas]
        faltan = set(a.problemas) - {p.name for p in dirs}
        if faltan:
            sys.exit(red("error: ") + "no encontré " + ", ".join(sorted(faltan)))
    fallas = 0
    for pdir in dirs:
        print(bold(f"▶ {ruta}/{pdir.name}"))
        try:
            procesar(ruta, pdir, a)
        except Falla as e:
            fallas += 1
            print(red("  ✘ ") + str(e))
    total = len(dirs)
    if fallas:
        sys.exit(red(f"✘ {fallas}/{total} problemas con fallas") + " (no se escribió nada de esos)")
    print(green(f"✔ {total}/{total} problemas verificados"))


if __name__ == "__main__":
    main()
