#!/usr/bin/env python3
"""qa_formato_ingles3.py — auditoría del contrato FORMATO-INGLES3.

Verifica que una nota de Inglés III siga el formato que la nota de referencia
de SBD ya comparte: frontmatter con IDIG1008 + tags, H1/H2 con emoji, todo el
contenido dentro de callouts, vocabulario en tablas dentro de callouts, SVG con
lectura propia (R14) y ejercicios con solución plegada (R8).

El contrato escrito vive en
`Herramientas/Mantenimiento/FORMATO-INGLES3.md` (reglas R1..R17).

Hereda el núcleo de `qa_formato_algebra.py` (que a su vez hereda de SBD):
no reimplementa R1..R14, las ejecuta. Sólo añade R15 (diagramas de vocabulario
en `mindmap`, procesos en `flowchart`), R16 (exámenes enlazados con alias) y
R17 (pronunciación legible).

Diferencia con Inglés II: R15 sólo mira los diagramas **embebidos en la nota** y
comprueba que el sufijo del archivo (`-graph` / `-mind`) coincida con el tipo
del `.mmd` fuente. Así no marca los `-graph` legítimos de toda la carpeta.

Severidades: H (error duro) y W (desviación de formato).
  R1  frontmatter con dg-publish + tags                    W
  R2  H1 con emoji                                         W
  R3  seccion 'Introduccion' obligatoria (clase)            W
      + emoji en todo H2                                    W
  R4  TODO el contenido dentro de callouts                 H
  R5  callout con titulo                                   H
  R6  linea en blanco '>' tras el header (excepcion 📖)    W
  R7  separador '>' en blanco ante embeds/tablas/parrafos  W
  R8  el prefijo '> >' solo cuelga de un callout anidado    H
  R9  ejemplos con etiqueta en negrita                     W
  R10 metas de aprendizaje con checkboxes '- [ ]'          W
  R11 flashcards con guion '- ' en la seccion SR           W
  R12 embeds que resuelven: ruta local, ruta a materia     H
      + SVG con fuente .mmd al lado                        W
  R13 '**Tags:**' al final                                 W
      + '**Tags:**' pegado al ultimo callout               W
  R14 todo lo visual se explica, no se transcribe             W
      + embeds (.png de deck / .svg de diagrama) con lectura   W
      + callouts 📖 de deck con etiqueta de lectura            W
  R15 sufijo -graph/-mind coincide con el tipo del .mmd      W
  R16 examenes enlazados con alias (no embebidos)          H
  R17 pronunciacion legible (no simbolos sueltos)            W

Uso:
  py -3.12 qa_formato_ingles3.py [--solo "3er Semestre/Ingles III"] [-o reporte.txt]
  py -3.12 qa_formato_ingles3.py --calibrar   (audita la nota de referencia de SBD)
"""

import argparse
import io
import os
import re
import sys
import unicodedata

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

# Heredamos el nucleo de Algebra (que hereda de SBD)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qa_formato_algebra import (  # noqa: E402
    SKIP_DIRS, RE_H, RE_EMOJI, RE_CALL_HDR, RE_CALL_CONT, RE_EMBED,
    RE_LISTITEM, RE_TABLE, RE_TABLE_SEP, RE_TAGS_FOOT, AJENO,
    existe, indice_basenames, resolver_asset, perfil_nota,
    clasifica, bloques_callout, auditar as auditar_base,
    raiz_por_defecto,
)

RE_H1 = re.compile(r"^(#{1})\s+(.*)$")

# Sufijo del diagrama: -graph (flowchart de proceso) / -mind (mindmap de vocabulario)
RE_SUFIJO_DIAG = re.compile(r"-(graph|mind)\.svg$", re.I)

# Simbolo fonetico IPA: /.../ con simbolos como ʊ, ʃ, tʃ, dʒ, θ, ð, ŋ, æ, ə, ɪ
RE_FONETICO = re.compile(r"/[^\s/]{2,}/")


def _tipo_mmd(contenido):
    """'mindmap', 'flowchart' o '?' según el contenido del .mmd fuente."""
    c = contenido.lower()
    if "mindmap" in c:
        return "mindmap"
    if "flowchart" in c or re.search(r"^\s*graph\s", c, re.M):
        return "flowchart"
    return "?"


def auditar(nota_path, raiz, hallazgos, basenames_idx=None, vault=None):
    """Audita una nota: nucleo base + R15 (graph/mind), R16 (examenes), R17 (pronunciacion)."""
    # Nucleo heredado (R1..R14)
    auditar_base(nota_path, raiz, hallazgos, basenames_idx=basenames_idx, vault=vault)

    rel = os.path.relpath(nota_path, raiz)
    try:
        texto = io.open(nota_path, encoding="utf-8").read().replace("\ufeff", "")
    except Exception:
        return
    lineas = texto.split("\n")
    dir_nota = os.path.dirname(nota_path)

    # Solo aplicar reglas específicas de Inglés (R15, R16, R17) a notas de Inglés
    es_ingles = "ingles" in rel.lower() or "inglés" in rel.lower()

    # ---------- R15: sufijo -graph/-mind coincide con el tipo del .mmd
    # Solo revisa los diagramas que la nota realmente embebe (no toda la carpeta).
    if es_ingles:
        for i, ln in enumerate(lineas):
            for m in RE_EMBED.finditer(ln):
                tgt = m.group(1).split("|")[0].split("#")[0].strip()
                if not tgt.lower().endswith(".svg"):
                    continue
                mm = RE_SUFIJO_DIAG.search(os.path.basename(tgt))
                if not mm:
                    continue
                resolved = resolver_asset(dir_nota, tgt, raiz, vault, basenames_idx)
                if not resolved:
                    continue  # R12 ya reporta el embed roto
                mmd = os.path.splitext(resolved)[0] + ".mmd"
                if not os.path.isfile(mmd):
                    continue  # R12-svg-sin-mmd ya lo reporta
                try:
                    cont = io.open(mmd, encoding="utf-8").read()
                except Exception:
                    continue
                tipo = _tipo_mmd(cont)
                sufijo = mm.group(1).lower()
                if sufijo == "mind" and tipo == "flowchart":
                    hallazgos.append((rel, i + 1, "R15-mind-es-flowchart", os.path.basename(tgt)[:60]))
                elif sufijo == "graph" and tipo == "mindmap":
                    hallazgos.append((rel, i + 1, "R15-graph-es-mindmap", os.path.basename(tgt)[:60]))

    # ---------- R16: examenes enlazados, no embebidos
    if es_ingles:
        for i, ln in enumerate(lineas):
            for m in RE_EMBED.finditer(ln):
                tgt = m.group(1).split("|")[0].split("#")[0].strip()
                low = tgt.lower()
                if low.endswith((".pdf", ".pptx", ".doc", ".docx", ".ppt", ".xlsx")):
                    hallazgos.append((rel, i + 1, "R16-examen-embebido", tgt[:60]))

    # ---------- R17: pronunciacion legible
    if es_ingles:
        for i, ln in enumerate(lineas):
            for m in RE_FONETICO.finditer(ln):
                fonetico = m.group(0)
                # Buscar si hay aproximación en español en las siguientes 3 líneas
                contexto = " ".join(lineas[max(0, i - 1):min(len(lineas), i + 4)])
                if not re.search(r"\(\s*[áéíóúñÑa-zA-Z\s]{3,}\s*\)", contexto):
                    hallazgos.append((rel, i + 1, "R17-pronunciacion-suelta", fonetico[:60]))


def main():
    ap = argparse.ArgumentParser(description="Audit el contrato FORMATO-INGLES3")
    ap.add_argument("root", nargs="?", default=None)
    ap.add_argument("--solo", default=None)
    ap.add_argument("-o", "--salida", default=None)
    ap.add_argument("--estricto", action="store_true")
    ap.add_argument("--fix-rutas", action="store_true")
    ap.add_argument("--calibrar", action="store_true")
    args = ap.parse_args()

    vault = raiz_por_defecto()
    if args.calibrar:
        # La referencia del contrato es la de SBD (la misma que Algebra y Calculo 1).
        raiz = os.path.join(vault, "3er Semestre", "Sistema de Bases de Datos",
                            "Unidad 1 - Modelos de Datos y ER")
        specific = "01 - Dato, información y modelos de datos.md"
    elif args.solo:
        raiz = args.solo if os.path.isabs(args.solo) else os.path.join(vault, args.solo)
        specific = None
    elif args.root:
        raiz = args.root
        specific = None
    else:
        raiz = os.path.join(vault, "3er Semestre", "Ingles III")
        specific = None

    idx = indice_basenames(vault)

    hallazgos = []
    notas = 0
    if os.path.isfile(raiz):
        # --solo apuntando a un archivo: auditar sólo esa nota
        f = os.path.basename(raiz)
        if f.endswith(".md") and f != "FORMATO-INGLES3.md":
            notas = 1
            auditar(raiz, os.path.dirname(raiz), hallazgos, basenames_idx=idx, vault=vault)
    else:
        for dp, ds, fs in os.walk(raiz):
            ds[:] = [d for d in ds if d not in SKIP_DIRS]
            for f in sorted(fs):
                if not f.endswith(".md"):
                    continue
                if f == "FORMATO-INGLES3.md":
                    continue
                if specific and f != specific:
                    continue
                p = os.path.join(dp, f)
                notas += 1
                auditar(p, raiz, hallazgos, basenames_idx=idx, vault=vault)

    # Codigos duros (H): los del nucleo base + los propios
    CODIGOS_H = {
        "FAIL-READ",
        "R5-sin-titulo", "R6-callout-vacio",
        "R8-doble-gt-sin-callout",
        "R12-embed-rota", "R12-ajeno", "R12-ruta-profundidad",
        "R12-svg-sin-mmd",
        "R16-examen-embebido",
    }

    conteo = {}
    por_nota = {}
    for reln, lin, cod, txt in hallazgos:
        conteo[cod] = conteo.get(cod, 0) + 1
        por_nota.setdefault(reln, []).append((lin, cod, txt))

    orden = sorted(conteo.items(), key=lambda kv: (-kv[1], kv[0]))
    print("raiz=%s  notas=%d" % (os.path.relpath(raiz, vault), notas))
    print("hallazgos=%d" % sum(conteo.values()))
    for cod, n in orden:
        print("  %-26s %4d  %s" % (cod, n, "H" if cod in CODIGOS_H else "W"))

    filas = ["qa_formato_ingles3 - %s - %d notas" % (os.path.relpath(raiz, vault), notas), ""]
    for cod, n in orden:
        filas.append("%s=%d%s" % (cod, n, " (H)" if cod in CODIGOS_H else ""))
    filas.append("")
    for reln in sorted(por_nota):
        filas.append("=== %s (%d)" % (reln, len(por_nota[reln])))
        for lin, cod, txt in por_nota[reln]:
            filas.append("  %5d  %-24s %s" % (lin, cod, txt[:110]))
    if args.salida:
        io.open(args.salida, "w", encoding="utf-8", newline="\n").write("\n".join(filas) + "\n")
        print("reporte: %s" % args.salida)

    duros = [c for _, _, c, _ in hallazgos if c in CODIGOS_H]
    if duros or (args.estricto and hallazgos):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())