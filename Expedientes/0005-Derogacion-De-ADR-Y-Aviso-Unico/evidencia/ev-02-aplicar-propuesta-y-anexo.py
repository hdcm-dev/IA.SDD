# Método: aplica por línea, desde abajo hacia arriba, los cambios «reemplazar» y «agregar después de la línea N»
# Base: `IA.SDD` `31dcdc3` (13.23); insumos, las actuaciones 003 y 007 de este expediente
# Quién: presidente de mesa, como implementador · Fecha-hora: 2026-12-11
# Aplica la propuesta (actuación 003) y su anexo (actuación 007), que prevalece donde sustituye,
# sobre un árbol de IA.SDD en 31dcdc3. Uso: python3 -I ev-02-aplicar-propuesta-y-anexo.py <árbol> [--escribir]
# Sin --escribir sólo informa. Falla si un bloque viejo no aparece una sola vez o si dos operaciones se solapan.
import re, sys, pathlib
A = pathlib.Path(__file__).resolve().parent.parent / "actuaciones"
raiz = pathlib.Path(sys.argv[1]); escribir = "--escribir" in sys.argv
CAMBIO = re.compile(r"^\*\*(C-[A-Z]+-\d+)[^*]*\*\*")
def parsear(ruta):
    lineas = ruta.read_text(encoding="utf-8").splitlines(); archivo = None; i = 0; out = {}
    while i < len(lineas):
        l = lineas[i]
        m = re.match(r"^### 4\.\d+ `([^`]+)`", l)
        if m: archivo = m.group(1)
        if re.match(r"^## [1-9]", l) and not l.startswith("## 1. Cambios"): pass
        m = CAMBIO.match(l)
        if m and archivo:
            cid = m.group(1); j = i + 1; bloques = []
            while j < len(lineas) and not CAMBIO.match(lineas[j]) and not lineas[j].startswith("### 4.") and not re.match(r"^## \d", lineas[j]):
                if lineas[j].startswith("````"):
                    k = j + 1
                    while not lineas[k].startswith("````"): k += 1
                    bloques.append(lineas[j+1:k]); j = k
                j += 1
            enc = " ".join(lineas[i:i+1])
            out[cid] = dict(archivo=archivo, enc=enc, bloques=bloques)
            i = j; continue
        i += 1
    return out
prop = parsear(A / "003-informe-propuesta-normativa.md"); anexo = parsear(A / "007-informe-anexo-de-correcciones.md")
cambios = dict(prop)
for cid, c in anexo.items():
    if "se quita" in c["enc"]: cambios.pop(cid, None); print("quitado", cid); continue
    print(("sustituye " if cid in cambios else "nuevo ") + cid); cambios[cid] = c
# Operaciones por archivo, en líneas del original
ops = {}
for cid, c in sorted(cambios.items()):
    ruta = raiz / c["archivo"]; t = ruta.read_text(encoding="utf-8").split("\n")
    enc = c["enc"]; b = c["bloques"]
    if "Reemplazar" in enc:
        pares = [(b[0], b[1])] + ([(b[2], ["**Fecha:** 2026-12-11"])] if cid == "C-CC-01" else [])
        if cid != "C-CC-01": pares = [(b[k], b[k+1]) for k in range(0, len(b) - 1, 2)]
        for viejo, nuevo in pares:
            n = len(viejo); hits = [s for s in range(len(t) - n + 1) if t[s:s+n] == viejo]
            if len(hits) != 1: sys.exit(f"{cid}: el bloque viejo aparece {len(hits)} veces como líneas completas")
            ops.setdefault(c["archivo"], []).append((hits[0], hits[0] + n, nuevo, cid))
    else:
        a = re.search(r"después de la línea (\d+)", enc)
        if not a: sys.exit(f"{cid}: sin operación reconocible: {enc[:100]}")
        ln = int(a.group(1)); nuevo = [x for blk in b for x in blk]
        if "blanco antes" in enc and nuevo[0].strip(): nuevo = [""] + nuevo
        ops.setdefault(c["archivo"], []).append((ln, ln, nuevo, cid))
for archivo, lst in ops.items():
    lst.sort(key=lambda o: (o[0], o[1]))
    for x, y in zip(lst, lst[1:]):
        if y[0] < x[1]: sys.exit(f"solapan {x[3]} y {y[3]} en {archivo}")
    ruta = raiz / archivo; t = ruta.read_text(encoding="utf-8").split("\n")
    for s, e, nuevo, cid in sorted(lst, key=lambda o: (o[0], o[1]), reverse=True):
        t[s:e] = nuevo
        print(f"{cid} {archivo} líneas {s+1}-{e} -> {len(nuevo)} líneas")
    if escribir: ruta.write_text("\n".join(t), encoding="utf-8")
print("cambios:", len(cambios), "archivos:", len(ops))
