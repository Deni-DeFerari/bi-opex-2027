"""Regenera las copias de lectura de «01. Modelo» desde el modelo semántico (TMDL).

Uso, desde la carpeta del proyecto: python "04. Formato/gen_copias_modelo.py"
La fuente de verdad es «BI OPEX 2027.SemanticModel»; esta carpeta nunca se edita a mano.
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEF = RAIZ / "BI OPEX 2027.SemanticModel" / "definition"
OUT = RAIZ / "01. Modelo"
CAB = ("// Copia de lectura. La fuente de verdad es la carpeta 'BI OPEX 2027.SemanticModel':\n"
       "// si se edita algo, se edita allá (archivo por archivo) o en Power BI Desktop.\n\n")


def leer(p):
    return p.read_bytes().decode("utf-8-sig").replace("\r\n", "\n")


def escribir(nombre, texto):
    (OUT / nombre).write_bytes((CAB + texto.rstrip("\n") + "\n").replace("\n", "\r\n").encode("utf-8"))


def sin_sangria(lineas):
    utiles = [l for l in lineas if l.strip()]
    n = min((len(l) - len(l.lstrip("\t")) for l in utiles), default=0)
    return "\n".join(l[n:].rstrip() if l.strip() else "" for l in lineas).strip("\n")


def titulo(t):
    return f"//═══ {t} " + "═" * max(3, 78 - len(t)) + "\n"


def particion(texto, tabla):
    """(tipo, expresión) de la partición de una tabla."""
    m = re.search(rf"^\tpartition '?{re.escape(tabla)}'? = (\w+)\n(.*?)(?=^\t\S|\Z)", texto, re.M | re.S)
    cuerpo = m[2].split("\t\tsource =", 1)[1]
    una, _, resto = cuerpo.partition("\n")
    return m[1], una.strip() if una.strip() else sin_sangria(resto.split("\n"))


def medidas(texto):
    lineas, out, desc, i = texto.split("\n"), [], [], 0
    while i < len(lineas):
        l = lineas[i]
        if l.startswith("\t/// "):
            desc.append(l[5:]); i += 1; continue
        m = re.match(r"^\tmeasure (?:'((?:[^']|'')+)'|(\S+)) =(.*)$", l)
        if not m:
            if l.strip():
                desc = []
            i += 1; continue
        expr, props = [m[3].strip()] if m[3].strip() else [], {}
        i += 1
        cuerpo = []
        while i < len(lineas) and not re.match(r"^\t\S", lineas[i]):
            p = re.match(r"^\t\t(\w+)(?::| =) ?(.*)$", lineas[i])
            if p:
                props[p[1]] = p[2]
            else:
                cuerpo.append(lineas[i])
            i += 1
        if any(c.strip() for c in cuerpo):
            expr.append(sin_sangria(cuerpo))
        out.append(((m[1] or m[2]).replace("''", "'"), "\n".join(expr), props, desc))
        desc = []
    return out


tablas = re.findall(r"^ref table '?([^'\n]+)'?$", leer(DEF / "model.tmdl"), re.M)
tx = {t: leer(DEF / "tables" / f"{t}.tmdl") for t in tablas}

escribir("01_M_Presupuesto_OPEX.pq", particion(tx["Presupuesto_OPEX"], "Presupuesto_OPEX")[1])
escribir("01b_M_Maestro_CeCo.pq", particion(tx["Maestro_CeCo"], "Maestro_CeCo")[1])
escribir("04_DAX_control_calidad.dax",
         "Control_Calidad_OPEX =\n" + particion(tx["Control_Calidad_OPEX"], "Control_Calidad_OPEX")[1])

aux = ""
for t in tablas:
    tipo, expr = particion(tx[t], t)
    if tipo == "calculated" and t != "Control_Calidad_OPEX":
        aux += titulo(f"TABLA CALCULADA · {t}") + f"{t} =\n{expr}\n\n"
for t in tablas:
    for a, b, expr in re.findall(r"^\tcolumn (?:'([^']+)'|(\S+)) = (.+)$", tx[t], re.M):
        aux += titulo(f"COLUMNA CALCULADA en {t}") + f"{a or b} = {expr}\n\n"
aux += "// Relaciones (todas muchos a uno, filtro simple):\n"
for a, b in re.findall(r"fromColumn: (\S+)\n\ttoColumn: (\S+)", leer(DEF / "relationships.tmdl")):
    f = lambda c: "{}[{}]".format(*c.split(".", 1))
    aux += f"//   {f(a)} → {f(b)}\n"
escribir("02_DAX_tablas_auxiliares.dax", aux)

lista = medidas(tx["_Medidas"])
carpetas = sorted({m[2].get("displayFolder", "") for m in lista}, key=lambda c: int(re.match(r"\d+", c)[0]) if re.match(r"\d+", c) else 0)
texto = ""
for c in carpetas:
    texto += titulo(c) + "\n"
    for nombre, expr, props, desc in (m for m in lista if m[2].get("displayFolder", "") == c):
        texto += "".join(f"// {d}\n" for d in desc) + f"{nombre} =\n{expr}\n"
        pie = [f"{k}: {props[k]}" for k in ("formatString", "formatStringDefinition", "displayFolder") if props.get(k)]
        texto += f"// {'  ·  '.join(pie)}\n\n"
escribir("03_DAX_medidas.dax", texto)
print(f"{len(lista)} medidas, {aux.count('TABLA CALCULADA')} tablas calculadas")
