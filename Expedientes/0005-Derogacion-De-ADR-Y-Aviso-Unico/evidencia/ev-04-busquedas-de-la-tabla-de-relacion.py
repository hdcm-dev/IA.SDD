# Método: corre las cuatro búsquedas de Rules-Arquitectura-Tecnica.md §3.7 sobre un registro de ADR en un solo archivo, entre las ADR en `Aceptado`
# Base: `IA.SDD` `9342b39` (13.24), §3.7; insumos, el registro del destino de origen en su estado previo a la corrección y el texto de la ADR nueva, en sólo lectura y fuera del repositorio
# Quién: presidente de mesa · Fecha-hora: 2026-12-11
# Uso: python3 -I ev-04-busquedas-de-la-tabla-de-relacion.py <registro.md> <adr-nueva.md> <arquitectura.md> <ids-que-cae> [<ids-referencia>]
#   <ids-que-cae>: las ADR que la nueva deroga o enmienda según la lectura por objeto, separadas por coma (p. ej. 33)
#   <ids-referencia>: opcional, las que la corrección real tocó, para medir cuáles encuentra cada búsqueda
# La salida lleva sólo identificadores de ADR y recuentos: ni títulos ni texto del registro, que es de un repositorio privado.
import re
import sys

ID = re.compile(r'\bADR-0*(\d+)\b')
CABEZA = re.compile(r'^(#{2,3}) ADR-0*(\d+)(?: a ADR-0*(\d+))? — ')
MOTIVO = re.compile(r'\b(?:CU|RN|NFR|NB)-[0-9A-Z]+\b')


def secciones(lineas):
    """id -> (texto propio, texto del grupo que lo contiene)."""
    out, actual, buf = {}, None, []
    grupo, rango, en_grupo = '', set(), False   # cabecera «## ADR-31 a ADR-36» y su texto previo a los ###
    for ln in lineas + ['# fin']:
        m = CABEZA.match(ln)
        if (m or ln.startswith('# ')) and actual is not None:
            out[actual] = ('\n'.join(buf), grupo if actual in rango else '')
            actual, buf = None, []
        if ln.startswith('# ') or (m and m.group(1) == '##'):
            grupo, rango, en_grupo = '', set(), False
        if m and m.group(3):
            rango = set(range(int(m.group(2)), int(m.group(3)) + 1))
            grupo, en_grupo = ln, True
            continue
        if m:
            actual, buf, en_grupo = int(m.group(2)), [ln], False
            continue
        if actual is not None:
            buf.append(ln)
        elif en_grupo:
            grupo += '\n' + ln
    return out


def indice(lineas):
    """Sólo la tabla de la sección «Tabla resumen»: otras tablas del archivo también tienen filas ADR-NN."""
    estados, cabecera, dentro = {}, '', False
    for ln in lineas:
        if ln.startswith('# '):
            dentro = 'tabla resumen' in ln.lower()
            continue
        if ln.startswith('## '):
            dentro = False          # los cuerpos de las ADR también cuelgan de esa sección
        if not dentro:
            continue
        if ln.startswith('| ID |'):
            cabecera = ln
        m = re.match(r'^\| ADR-0*(\d+) \|.*\| ([^|]+) \|\s*$', ln)
        if m and cabecera:
            estados[int(m.group(1))] = m.group(2).strip()
    return estados, cabecera


def estado_por_cuerpo(propio, grupo):
    for txt in (propio, grupo):
        m = re.search(r'\*\*Estado:\*\*\s*([^·\n]+)', txt)
        if m:
            return m.group(1).strip()
    return ''


def main():
    reg = open(sys.argv[1], encoding='utf-8').read().splitlines()
    nueva = open(sys.argv[2], encoding='utf-8').read()
    arq = open(sys.argv[3], encoding='utf-8').read()
    caen = [int(x) for x in sys.argv[4].split(',') if x]
    ref = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else []

    secs = secciones(reg)
    est_idx, cabecera = indice(reg)
    estado = {}
    for i, (propio, grupo) in secs.items():
        estado[i] = est_idx.get(i) or estado_por_cuerpo(propio, grupo)
    acept = sorted(i for i, e in estado.items() if e.lower().startswith('acept'))
    acept_idx = sorted(i for i, e in est_idx.items() if e.lower().startswith('acept'))
    fuera_idx = sorted(i for i in acept if i not in est_idx)

    print(f'Registro: {len(secs)} ADR con cuerpo; {len(est_idx)} en la tabla resumen')
    print(f'Aceptado por la tabla resumen: {len(acept_idx)}; por los cuerpos: {len(acept)}')
    print(f'Aceptado con cuerpo y sin fila en la tabla resumen: {fmt(fuera_idx)}')
    print(f'Entrada de la búsqueda 1 (de la lectura por objeto): {fmt(caen)}')
    print()

    hallado = {}

    # Búsqueda 1: el identificador de lo que cae, en las dos direcciones
    b1 = set()
    for x in caen:
        citan = {i for i in acept if i != x and x in {int(n) for n in ID.findall(secs[i][0])}}
        citadas = {int(n) for n in ID.findall(secs.get(x, ('', ''))[0])} - {x}
        citadas &= set(acept)
        print(f'B1 ADR-{x:02d}: la citan {fmt(citan)} · cita a {fmt(citadas)}')
        b1 |= citan | citadas
    hallado['B1'] = b1

    # Búsqueda 2: los CU, RN, NFR o NB que motivan a la nueva o a lo que cae
    motivos = set(MOTIVO.findall(nueva))
    for x in caen:
        motivos |= set(MOTIVO.findall(secs.get(x, ('', ''))[0]))
    b2 = {i for i in acept if i not in caen and motivos & set(MOTIVO.findall(secs[i][0]))}
    print(f'B2: motivos de la nueva y de lo que cae: {len(motivos)} identificadores · candidatas {fmt(b2)}')
    hallado['B2'] = b2

    # Búsqueda 3: la fila «ADRs que lo gobiernan» y la columna «ADR relacionada»
    filas = len(re.findall(r'ADRs? que lo gobiernan|ADR relacionada', arq, re.I))
    print(f'B3: menciones de «ADRs que lo gobiernan» o «ADR relacionada» en la arquitectura: {filas}'
          + (' · sin insumo' if filas == 0 else ''))
    hallado['B3'] = set()

    # Búsqueda 4: la misma Categoría en el índice
    tiene_cat = 'categor' in cabecera.lower()
    print(f'B4: columna Categoría en la tabla resumen: {"sí" if tiene_cat else "no · sin insumo"}')
    hallado['B4'] = set()

    if ref:
        print()
        print('Referencia (lo que la corrección real tocó): ' + fmt(ref))
        for r in ref:
            donde = [b for b, s in hallado.items() if r in s] + (['entrada de B1'] if r in caen else [])
            print(f'  ADR-{r:02d}: en la tabla resumen {"sí" if r in est_idx else "no"} · '
                  f'lo trae {", ".join(donde) if donde else "ninguna búsqueda"}')


def fmt(ids):
    ids = sorted(ids)
    return ', '.join(f'ADR-{i:02d}' for i in ids) if ids else 'ninguna'


main()
