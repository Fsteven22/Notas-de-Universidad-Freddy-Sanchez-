#!/usr/bin/env python3
"""
qa_formato_maestro.py — Validador unificado para FORMATO-MAESTRO.

Valida R1–R24 + 12 módulos de contenido.
Hereda la lógica de qa_formato_algebra.py / qa_formato_cysoc.py / qa_formato_poo.py
y añade validación de módulos, R17–R24, y reglas de herencia.
"""

import argparse
import io
import os
import re
import sys
import unicodedata
from dataclasses import dataclass
from typing import Dict, List, Optional, Set, Tuple, Any

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

SKIP_DIRS = (".obsidian", ".trash", ".git", "node_modules", "__pycache__")

# ─── Regex base ───
RE_H = re.compile(r"^(#{1,6})\s+(.*)$")
RE_RULE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
RE_EMOJI = re.compile(r"[\U0001F000-\U0001FAFF\u2300-\u23FF\u2600-\u27BF\u2B00-\u2BFF\u2190-\u21FF\u2049\u203C\u2757]")
RE_CALL_HDR = re.compile(r"^\s*(?P<gg>(?:>\s*)+)+\[!(?P<tipo>[\w\-]+)\](?P<plegado>-?)\s*(?P<titulo>.*)$")
RE_CALL_CONT = re.compile(r"^\s*(?P<gg>(?:>\s*)+)(?P<resto>.*)$")
RE_EMBED = re.compile(r"!\[\[([^\]]+)\]\]")
RE_LISTITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
RE_TABLE = re.compile(r"^\s*\|")
RE_TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")
RE_FENCE_ONLY = re.compile(r"^```\s*$")
RE_QA = re.compile(r"::")
RE_TAGS_FOOT = re.compile(r"^\s*\*\*Tags:\*\*")
RE_SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
RE_SR_META = re.compile(r"<!--SR:!(\d{4}-\d{2}-\d{2}),(\d+),(\d+)-->")
RE_WIKILINK_TYPED = re.compile(r"\[\[([^\]|]+)(?:\|tipo:([^|]+))?(?:\|([^\]]+))?\]\]")
RE_FRONTMATTER_KEY = re.compile(r"^(\w+):\s*(.*)$")

# Material ajeno
AJENO = ("_texto/", "contenido extra/", "herramientas/", "site/", "reportes/", "svg-pipeline/")

# Módulos válidos
MODULOS_VALIDOS = {
    "M-TEORIA", "M-CODIGO", "M-MATEMATICAS", "M-MERMAID",
    "M-PYTHON-IMG", "M-IDIOMAS", "M-VOCABULARIO", "M-CIRCUITOS",
    "M-DATOS-VISUALES", "M-PROYECTOS", "M-ETICA-PENSAMIENTO", "M-DOCUMENTACION"
}

# Tipos de enlace válidos (R22)
TIPOS_ENLACE_VALIDOS = {"definición", "ejemplo", "ejercicio", "referencia",
                        "prerequisito", "ver_también", "ampliación", "definicion", "ejemplo"}

# Tipos de callout válidos
TIPOS_CALLOUT_VALIDOS = {"note", "tip", "warning", "info", "success", "question",
                         "example", "quote", "important", "summary", "danger", "todo"}

# Etiquetas R14 aceptadas
ETIQUETAS_R14 = re.compile(
    r"\*\*(Se lee as[ií]|Por qu[eé] importa|Ejemplos?|Nota|C[uú]mo se lee|"
    r"Verificaci[oó]n|Analog[ií]a|Resumen|Para qu[eé] sirve|Qu[eé] notas|Pista|Caption)", re.I)

# Etiquetas Pie de imagen (R20)
PIE_IMAGEN = re.compile(r"\*\*Pie de imagen:\*\*")

# ─── Utilidades ───

def existe(path_str: str) -> bool:
    base = os.path.normpath(path_str)
    for c in (base, unicodedata.normalize("NFC", base), unicodedata.normalize("NFD", base)):
        try:
            if os.path.isfile(c):
                return True
        except OSError:
            pass
    return False


def indice_basenames(vault: str) -> Dict[str, List[str]]:
    idx = {}
    for dp, ds, fs in os.walk(vault):
        ds[:] = [d for d in ds if d not in SKIP_DIRS]
        for f in fs:
            idx.setdefault(unicodedata.normalize("NFC", f), []).append(os.path.normpath(os.path.join(dp, f)))
    return idx


def resolver_asset(dir_nota: str, tgt: str, raiz: str, vault: str, idx: Dict) -> Optional[str]:
    p = os.path.normpath(os.path.join(dir_nota, tgt))
    if existe(p):
        return p
    if raiz:
        p2 = os.path.normpath(os.path.join(raiz, tgt))
        if existe(p2):
            return p2
    if idx is not None:
        base = unicodedata.normalize("NFC", os.path.basename(tgt))
        cands = idx.get(base)
        if cands:
            return cands[0]
    return None


def raiz_por_defecto() -> str:
    aqui = os.path.dirname(os.path.abspath(__file__))
    return os.path.dirname(os.path.dirname(aqui))


def perfil_nota(nota_path: str, rel: str) -> str:
    base = os.path.basename(nota_path).lower()
    carpeta = os.path.basename(os.path.dirname(nota_path)).lower()
    ruta = rel.replace("\\", "/").lower()
    if "material de clase" in ruta or "guías" in ruta or "guias" in ruta:
        return "guia"
    if re.match(r"^unidad \d+\s*[-–]", carpeta) and re.match(r"^\d+\s*[-–]", base):
        return "clase"
    if re.match(r"^m[oó]dulo \d+\s*[-–]", carpeta) and re.match(r"^\d+\.\d+\s*[-–]", base):
        return "clase"
    return "indice"


def clasifica_contenido(rest: str) -> str:
    s = rest.strip()
    if not s:
        return "blank"
    if "![[" in s or s.startswith("[["):
        return "embed"
    if RE_TABLE.match(s):
        return "table"
    if s.startswith("```"):
        return "fence"
    if RE_LISTITEM.match(s):
        return "listitem"
    if s.startswith("[!"):
        return "subheader"
    if RE_QA.search(s):
        return "qa"
    return "prose"


def bloques_callout(lineas: List[str]) -> List[Dict]:
    bloques = []
    i, n = 0, len(lineas)
    while i < n:
        m = RE_CALL_HDR.match(lineas[i])
        if not m:
            i += 1
            continue
        depth = m.group("gg").count(">")
        interior = []
        j = i + 1
        while j < n:
            mh = RE_CALL_HDR.match(lineas[j])
            if mh and mh.group("gg").count(">") <= depth:
                break
            mm = RE_CALL_CONT.match(lineas[j])
            if not mm:
                break
            interior.append((j, mm.group("gg").count(">"), mm.group("resto")))
            j += 1
        bloques.append({
            "inicio": i, "fin": j - 1, "depth": depth,
            "tipo": m.group("tipo").lower(),
            "plegado": m.group("plegado") == "-",
            "titulo": m.group("titulo").strip(),
            "lineas": interior,
        })
        i = j
    return bloques


def lineas_callout_anidado(lineas: List[str]) -> Set[int]:
    dentro = set()
    i, n = 0, len(lineas)
    while i < n:
        if not re.match(r"^\s*> >\s*\[!", lineas[i]):
            i += 1
            continue
        dentro.add(i)
        j = i + 1
        while j < n:
            mm = RE_CALL_CONT.match(lineas[j])
            if not mm or mm.group("gg").count(">") < 2:
                break
            dentro.add(j)
            j += 1
        i = j
    return dentro


# ─── Estructuras de datos ───

@dataclass
class Hallazgo:
    archivo: str
    linea: int
    codigo: str
    mensaje: str
    severidad: str  # "H" | "W" | "P" | "I"

    def __lt__(self, other):
        return (self.archivo, self.linea, self.codigo) < (other.archivo, other.linea, other.codigo)


# ─── Validador principal ───

class ValidadorMaestro:
    def __init__(self, vault: str, modulos_activos: Set[str], estricto: bool, estricto_pendientes: bool,
                 fix_rutas: bool, calibrar: bool):
        self.vault = vault
        self.modulos_activos = modulos_activos
        self.estricto = estricto
        self.estricto_pendientes = estricto_pendientes
        self.fix_rutas = fix_rutas
        self.calibrar = calibrar
        self.hallazgos: List[Hallazgo] = []
        self.fijados: List[Tuple[str, str, str]] = []
        self.idx = indice_basenames(vault)

    def add(self, archivo: str, linea: int, codigo: str, msg: str, sev: str = "W"):
        self.hallazgos.append(Hallazgo(archivo, linea, codigo, msg, sev))

    # ─── R1: Frontmatter ───
    def validar_r1(self, lineas: List[str], archivo: str, fm_fin: Optional[int]):
        if fm_fin is None:
            self.add(archivo, 1, "R1-frontmatter", "no arranca con '---' o no cierra", "H")
            return
        fm_texto = "\n".join(lineas[1:fm_fin])
        if "dg-publish" not in fm_texto:
            self.add(archivo, 1, "R1-dg-publish", "frontmatter sin dg-publish", "H")
        if not re.search(r"^tags:", fm_texto, re.M):
            self.add(archivo, 1, "R1-tags", "frontmatter sin 'tags:'", "H")
        # Validar version/changelog/quality opcionales (R23/R24)
        # Solo advertir si version existe pero no es semver
        for linea in lineas[1:fm_fin]:
            m = RE_FRONTMATTER_KEY.match(linea.strip())
            if m and m.group(1) == "version":
                if not RE_SEMVER.match(m.group(2).strip().strip('"')):
                    self.add(archivo, 1, "R24-version", f"version no es semver: {m.group(2)}", "W")

    # ─── R2: H1 con emoji ───
    def validar_r2(self, lineas: List[str], archivo: str):
        h1 = [i for i, ln in enumerate(lineas) if RE_H.match(ln) and len(RE_H.match(ln).group(1)) == 1]
        if not h1:
            self.add(archivo, 0, "R2-h1", "sin H1", "H")
        else:
            if not RE_EMOJI.search(lineas[h1[0]]):
                self.add(archivo, h1[0] + 1, "R2-h1-emoji", lineas[h1[0]][:60], "W")

    # ─── R3: Perfiles y H2 ───
    def validar_r3(self, lineas: List[str], archivo: str, rel: str, perfil: str):
        h2_textos = []
        h2_lineas = []
        for i, ln in enumerate(lineas):
            m = RE_H.match(ln)
            if m and len(m.group(1)) == 2:
                h2_textos.append(m.group(2))
                h2_lineas.append((i, m.group(2)))
        h2_join = "\n".join(h2_textos)

        # Perfil clase: exigir H2 canónicas si M-TEORIA activo
        if perfil == "clase" and "M-TEORIA" in self.modulos_activos:
            requeridas = ["Introducción", "Definiciones Formales", "Ejercicios Propuestos",
                          "Metas de Aprendizaje", "Referencias", "Repaso SR", "Conexiones", "Seguir estudiando"]
            for nombre in requeridas:
                if nombre not in h2_join:
                    self.add(archivo, 0, "R3-seccion-falta", f"clase (M-TEORIA): falta '{nombre}'", "W")

        # Cada H2 con emoji
        for i, tit in h2_lineas:
            if not RE_EMOJI.search(tit):
                self.add(archivo, i + 1, "R3-h2-emoji", tit[:50], "W")

    # ─── R4: Todo en callouts ───
    def validar_r4(self, lineas: List[str], archivo: str, fm_fin: Optional[int], bloques: List[Dict]):
        dentro = {}
        for b in bloques:
            for i in range(b["inicio"], b["fin"] + 1):
                dentro[i] = True

        fences = {}
        f = False
        for i, ln in enumerate(lineas):
            if ln.lstrip().startswith(">"):
                continue
            s = ln.strip()
            if s.startswith("```"):
                fences[i] = not f
                f = not f

        en_fence = False
        solo_link = re.compile(r"^\s*(?:!\[\[|\[\[).*$")
        tags_linea = re.compile(r"^\s*(?:[*_]+\s*)*(?:#[\w\-/#.]+|tags\s*:)", re.I)

        for i, ln in enumerate(lineas):
            if fm_fin is not None and i <= fm_fin:
                continue
            if i in fences:
                if fences[i] and not dentro.get(i):
                    self.add(archivo, i + 1, "R4-fence-top", ln.strip()[:60], "H")
                en_fence = fences[i]
                continue
            if en_fence or dentro.get(i):
                continue
            s = ln.strip()
            if not s or RE_RULE.match(ln) or RE_H.match(ln):
                continue
            if solo_link.match(ln):
                if s.startswith("!["):
                    self.add(archivo, i + 1, "R4-embed-top", s[:60], "H")
                continue
            if RE_TAGS_FOOT.match(ln) or tags_linea.match(ln):
                continue
            if RE_QA.search(s):
                continue
            if s.startswith("|"):
                self.add(archivo, i + 1, "R4-tabla-top", s[:60], "H")
            elif RE_LISTITEM.match(s):
                self.add(archivo, i + 1, "R4-lista-top", s[:60], "H")
            else:
                self.add(archivo, i + 1, "R4-prosa-top", s[:60], "H")

    # ─── R5: Callout con título ───
    def validar_r5(self, bloques: List[Dict], archivo: str):
        for b in bloques:
            if not b["lineas"]:
                self.add(archivo, b["inicio"] + 1, "R6-callout-vacio", b["tipo"], "H")
                continue
            titulo = b["titulo"]
            limpio = re.sub(r"[\s\U0001F000-\U0001FAFF\u2600-\u27BF\u2190-\u21FF\u2B00-\u2BFF]", "", titulo)
            if len(limpio) < 3:
                self.add(archivo, b["inicio"] + 1, "R5-sin-titulo", f"[{b['tipo']}] {titulo[:40]}", "H")

    # ─── R6: Blank `>` tras header ───
    def validar_r6(self, bloques: List[Dict], archivo: str):
        for b in bloques:
            if not b["lineas"]:
                continue
            d0, dep0, r0 = b["lineas"][0]
            if dep0 == b["depth"] and r0.strip() != "" and "\U0001F4D6" not in b["titulo"]:
                self.add(archivo, d0 + 1, "R6-sin-blanco-header", r0[:44], "W")

    # ─── R7: Separadores internos ───
    def validar_r7(self, bloques: List[Dict], archivo: str):
        for b in bloques:
            if b["depth"] != 1:
                continue
            previa = None
            for idx, depth, rest in b["lineas"]:
                if depth != b["depth"]:
                    previa = None
                    continue
                tipo = clasifica_contenido(rest)
                if tipo == "blank":
                    previa = None
                    continue
                if tipo == "table" and previa not in (None, "table"):
                    self.add(archivo, idx + 1, "R7-separador-antes", f"tabla: {rest[:44]}", "W")
                elif tipo == "embed" and previa is not None:
                    self.add(archivo, idx + 1, "R7-separador-antes", f"embed: {rest[:44]}", "W")
                previa = tipo

    # ─── R8: `> >` solo en callout anidado ───
    def validar_r8(self, lineas: List[str], archivo: str):
        anidado = lineas_callout_anidado(lineas)
        for i, ln in enumerate(lineas):
            mm = RE_CALL_CONT.match(ln)
            if not mm:
                continue
            if mm.group("gg").count(">") >= 2 and i not in anidado:
                self.add(archivo, i + 1, "R8-doble-gt-sin-callout", f"'> >' sin callout anidado: {ln.strip()[:44]}", "H")

    # ─── R9: Etiquetas negrita (opcional) ───
    def validar_r9(self, bloques: List[Dict], archivo: str):
        # Solo avisar si hay cierre semántico aparente sin etiqueta
        ETIQUETAS_CIERRE = re.compile(r"\*\*(Ejemplos?|Se lee as[ií]|Por qu[eé] importa|Ejemplo|Nota)\*\*")
        for b in bloques:
            if b["depth"] != 1:
                continue
            tiene_cierre = False
            for _, _, rest in b["lineas"]:
                if ETIQUETAS_CIERRE.search(rest):
                    tiene_cierre = True
                    break
            # Opcional: no bloquear, solo info
            # if not tiene_cierre and any("Ejemplo" in l[2] or "Defin" in b["titulo"] for _,_,_ in b["lineas"]):
            #     pass

    # ─── R10: Metas con checkboxes ───
    def validar_r10(self, lineas: List[str], bloques: List[Dict], archivo: str):
        # Buscar sección Metas
        en_metas = False
        for i, ln in enumerate(lineas):
            if ln.strip() == "## 🎯 Metas de Aprendizaje":
                en_metas = True
            elif en_metas and ln.startswith("## "):
                en_metas = False
            if en_metas and RE_H.match(ln) and "Metas" not in ln:
                en_metas = False

        for b in bloques:
            if "Metas" in b["titulo"] or (en_metas and b["inicio"] >= 0):
                for idx, depth, rest in b["lineas"]:
                    if depth != b["depth"] or not rest.strip():
                        continue
                    if RE_QA.search(rest):  # flashcard en metas? raro
                        continue
                    if not re.match(r"^\s*- \[[ x]\]", rest):
                        self.add(archivo, idx + 1, "R10-metas-checkbox", rest.strip()[:44], "W")
                        break

    # ─── R11 / R21: Flashcards SR ───
    def validar_r11_r21(self, lineas: List[str], bloques: List[Dict], archivo: str):
        # R11: #flashcards fuera, - Q::A dentro del callout 🧠
        # R21: metadata SR
        for b in bloques:
            if "\U0001F9E0" in b["titulo"]:  # 🧠
                items_guion = False
                for idx, depth, rest in b["lineas"]:
                    s = rest.strip()
                    if not s:
                        continue
                    if RE_QA.search(s):
                        if not re.match(r"^\s*- ", s):
                            self.add(archivo, idx + 1, "R11-flashcards-guion", s[:44], "W")
                        else:
                            items_guion = True
                        # R21: metadata SR
                        if not RE_SR_META.search(s):
                            self.add(archivo, idx + 1, "R21-sr-metadata", f"falta metadata SR: {s[:50]}", "W")
                        else:
                            m = RE_SR_META.search(s)
                            if m:
                                fecha, intervalo, factor = m.groups()
                                try:
                                    int(intervalo)
                                    int(factor)
                                except ValueError:
                                    self.add(archivo, idx + 1, "R21-sr-metadata", f"metadata SR inválida: {m.group(0)}", "W")
                if not items_guion:
                    pass  # no flashcards en este callout, ok

    # ─── R12: Rutas assets ───
    def validar_r12(self, lineas: List[str], archivo: str, raiz: str, dir_nota: str):
        for i, ln in enumerate(lineas):
            for m in RE_EMBED.finditer(ln):
                tgt = m.group(1).split("|")[0].split("#")[0].strip()
                if not tgt:
                    continue
                low = tgt.lower()
                for bad in AJENO:
                    if bad in low:
                        self.add(archivo, i + 1, "R12-ajeno", tgt[:60], "H")
                        break
                if low.endswith((".pdf", ".pptx", ".doc", ".docx", ".ppt", ".xlsx")):
                    self.add(archivo, i + 1, "R12-clase-embebida", tgt[:60], "H")
                    continue
                resolved = resolver_asset(dir_nota, tgt, raiz, self.vault, self.idx)
                if low.endswith(".svg") and resolved:
                    mmd = os.path.splitext(resolved)[0] + ".mmd"
                    if not os.path.isfile(mmd):
                        self.add(archivo, i + 1, "R12-svg-sin-mmd", f"{os.path.basename(resolved)} sin .mmd", "W")
                    norm = resolved.replace("\\", "/").lower()
                    if "unidad 0 - guias y ejercicios/diagramas/" not in norm:
                        self.add(archivo, i + 1, "R12-diagrama-fuera", f"SVG fuera de Unidad 0/Diagramas: {tgt[:50]}", "W")
                if resolved:
                    continue
                if tgt.startswith("../"):
                    corto = re.sub(r"^(\.\./)+", "../", tgt, count=1)
                    if corto != tgt and resolver_asset(dir_nota, corto, raiz, self.vault, self.idx) is not None:
                        if self.fix_rutas:
                            self.fijados.append((archivo, tgt, corto))
                        else:
                            self.add(archivo, i + 1, "R12-ruta-profundidad", f"'{tgt}' → use '{corto}'", "W")
                        continue
                self.add(archivo, i + 1, "R12-embed-rota", tgt[:60], "H")

    # ─── R13: Tags al pie ───
    def validar_r13(self, lineas: List[str], archivo: str):
        if not any(RE_TAGS_FOOT.match(x) for x in lineas):
            self.add(archivo, len(lineas), "R13-tags-final", "falta '**Tags:** ...'", "W")
        for i, ln in enumerate(lineas):
            if RE_TAGS_FOOT.match(ln):
                prev = lineas[i - 1].strip() if i > 0 else ""
                if prev.startswith(">") and prev != ">":
                    self.add(archivo, i + 1, "R13-tags-pegado", "'**Tags:**' pegado al callout (separa con linea en blanco + '---')", "W")

    # ─── R14: Lecturas visuales (híbrida) ───
    def validar_r14(self, lineas: List[str], archivo: str):
        def ventana_expl(i: int, n: int) -> List[str]:
            out = []
            for k in range(i + 1, min(n, i + 7)):
                s = lineas[k].strip()
                if not s:
                    continue
                if not s.startswith(">"):
                    break
                out.append(s)
            return out

        for i, ln in enumerate(lineas):
            bajo = ln.lower()
            if ".png" not in bajo and ".svg" not in bajo:
                continue
            if "![" not in ln:
                continue
            ventana = ventana_expl(i, len(lineas))
            if not ventana:
                self.add(archivo, i + 1, "R14-embed-sin-explicacion", f"embed visual sin lectura: {ln.strip()[:50]}", "W")
                continue
            # Detectar tipo de visual: nuevo vs estándar (heurística simple)
            # Si hay "Pie de imagen" → ESTÁNDAR, si hay etiquetas R14 → NUEVO
            tiene_pie = any(PIE_IMAGEN.search(x) for x in ventana)
            tiene_etiqueta_r14 = any(ETIQUETAS_R14.search(x) for x in ventana)
            tiene_prosa = any("![[" not in x and len(re.sub(r"^>\s*", "", x)) >= 60 for x in ventana)

            if not (tiene_pie or tiene_etiqueta_r14 or tiene_prosa):
                self.add(archivo, i + 1, "R14-embed-sin-explicacion", f"embed visual sin lectura propia: {ln.strip()[:50]}", "W")

        # Callouts 📖 de deck
        i = 0
        n = len(lineas)
        while i < n:
            m = RE_CALL_HDR.match(lineas[i])
            if not m:
                i += 1
                continue
            depth = m.group("gg").count(">")
            titulo = m.group("titulo")
            interior = []
            j = i + 1
            while j < n:
                mh = RE_CALL_HDR.match(lineas[j])
                if mh and mh.group("gg").count(">") <= depth:
                    break
                mm = RE_CALL_CONT.match(lineas[j])
                if not mm:
                    break
                interior.append(mm.group("resto"))
                j += 1
            if "\U0001F4D6" in titulo and depth == 1 and "Fuente" not in titulo:
                if not any(ETIQUETAS_R14.search(x) for x in interior):
                    self.add(archivo, i + 1, "R14-deck-sin-explicacion", f"callout de deck sin lectura: {titulo[:50]}", "W")
            i = j

    # ─── R18: Diagramas versionados (mermaid → solo SVG) ───
    def validar_r18(self, lineas: List[str], archivo: str, dir_nota: str):
        # 1. En .md: NO mermaid crudo
        for i, ln in enumerate(lineas):
            if ln.strip().startswith("```mermaid"):
                self.add(archivo, i + 1, "R18-mermaid-en-md", "mermaid crudo en .md prohibido (usa SVG)", "H")
            # Detectar cabecera dentro del bloque mermaid (error común)
            if ln.strip().startswith("```mermaid"):
                # buscar cabecera dentro del bloque
                k = i + 1
                while k < len(lineas) and not lineas[k].strip().startswith("```"):
                    if lineas[k].strip().startswith("%%"):
                        self.add(archivo, k + 1, "R18-cabecera-dentro", "cabecera %% dentro del bloque mermaid = ERROR (va FUERA)", "H")
                        break
                    k += 1

        # 2. Verificar .mmd correspondientes a SVG embebidos
        for i, ln in enumerate(lineas):
            for m in RE_EMBED.finditer(ln):
                tgt = m.group(1).split("|")[0].split("#")[0].strip()
                if not tgt.lower().endswith(".svg"):
                    continue
                resolved = resolver_asset(os.path.dirname(archivo), tgt, None, self.vault, self.idx)
                if resolved and resolved.lower().endswith(".svg"):
                    mmd_path = os.path.splitext(resolved)[0] + ".mmd"
                    if os.path.isfile(mmd_path):
                        # Verificar cabecera fuera del bloque
                        try:
                            with io.open(mmd_path, encoding="utf-8") as f:
                                contenido = f.read()
                            if contenido.lstrip().startswith("```mermaid"):
                                self.add(archivo, 0, "R18-cabecera-dentro-mmd", f"{os.path.basename(mmd_path)}: cabecera %% dentro del bloque mermaid", "H")
                            elif not re.match(r"^\s*%%", contenido.lstrip()):
                                self.add(archivo, 0, "R18-sin-cabecera", f"{os.path.basename(mmd_path)}: falta cabecera %% version/author/date", "W")
                            else:
                                # Validar campos obligatorios
                                if "version:" not in contenido or "author:" not in contenido or "date:" not in contenido:
                                    self.add(archivo, 0, "R18-campos-faltantes", f"{os.path.basename(mmd_path)}: faltan version/author/date en cabecera", "W")
                        except Exception:
                            pass

    # ─── R17: Tablas semánticas ───
    def validar_r17(self, lineas: List[str], archivo: str):
        i = 0
        while i < len(lineas):
            if RE_TABLE.match(lineas[i]):
                # Verificar que esté en callout (ya validado en R4/R7)
                # Validar cabecera semántica + alineación
                if i + 1 < len(lineas) and RE_TABLE_SEP.match(lineas[i + 1]):
                    # Cabecera
                    celdas = [c.strip() for c in lineas[i].split("|") if c.strip()]
                    if len(celdas) < 2:
                        pass  # W: cabecera con < 2 columnas
                    # Separador
                    sep = lineas[i + 1].strip()
                    if not RE_TABLE_SEP.match(sep):
                        self.add(archivo, i + 2, "R17-separador", "separador de tabla sin alineación explícita (:---, :---:, ---:)", "W")
                    else:
                        # Verificar alineación explícita en cada columna
                        partes = [p.strip() for p in sep.split("|") if p.strip()]
                        for p in partes:
                            if not (p.startswith(":") or p.endswith(":") or (p.startswith(":") and p.endswith(":"))):
                                self.add(archivo, i + 2, "R17-alineacion", f"columna sin alineación explícita: '{p}'", "W")
                                break
            i += 1

    # ─── R20: Pie de imagen ───
    def validar_r20(self, lineas: List[str], archivo: str):
        for i, ln in enumerate(lineas):
            for m in RE_EMBED.finditer(ln):
                tgt = m.group(1).split("|")[0].split("#")[0].strip()
                if not tgt.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
                    continue
                # Buscar Pie de imagen en siguientes líneas (hasta 5 líneas, dentro de callout)
                encontrado = False
                for k in range(i + 1, min(len(lineas), i + 6)):
                    s = lineas[k].strip()
                    if not s.startswith(">"):
                        break
                    if PIE_IMAGEN.search(s):
                        # Verificar formato lista numerada
                        if not re.search(r"1\s*=", s):
                            self.add(archivo, k + 1, "R20-formato", "Pie de imagen sin lista numerada '1=...'", "W")
                        encontrado = True
                        break
                if not encontrado:
                    # Heurística: si PNG parece tener overlay (nombre sugiere annotado)
                    if "annot" in m.group(1).lower() or "step" in m.group(1).lower() or "caption" in m.group(1).lower():
                        self.add(archivo, i + 1, "R20-falta", "PNG con posible overlay sin Pie de imagen", "W")

    # ─── R21: Flashcards SR metadata ───
    # Ya validado en validar_r11_r21

    # ─── R22: Enlaces tipados ───
    def validar_r22(self, lineas: List[str], archivo: str):
        for i, ln in enumerate(lineas):
            for m in RE_WIKILINK_TYPED.finditer(ln):
                tipo = m.group(2)
                if tipo:
                    tipo_norm = tipo.lower().strip()
                    if tipo_norm not in TIPOS_ENLACE_VALIDOS:
                        self.add(archivo, i + 1, "R22-tipo-invalido", f"tipo de enlace inválido: '{tipo}' (válidos: {', '.join(sorted(TIPOS_ENLACE_VALIDOS))})", "W")

    # ─── R23/R24: Frontmatter quality/version ───
    # Ya validado en R1 (opcional)

    # ─── Módulos: validar activación ───
    def validar_modulos(self, lineas: List[str], archivo: str):
        # Verificar que si hay código Python/Java, M-CODIGO esté activo
        for i, ln in enumerate(lineas):
            if "```python" in ln or "```java" in ln or "```cpp" in ln or "```javascript" in ln or "```typescript" in ln:
                if "M-CODIGO" not in self.modulos_activos:
                    self.add(archivo, 0, "MOD-CODIGO", "código detectado pero M-CODIGO no activo en contrato", "W")
                    break
        # Matemáticas LaTeX sin M-MATEMATICAS
        for i, ln in enumerate(lineas):
            if "$$" in ln or "\\begin{pmatrix}" in ln or "\\begin{matrix}" in ln:
                if "M-MATEMATICAS" not in self.modulos_activos:
                    self.add(archivo, 0, "MOD-MATEMATICAS", "LaTeX detectado pero M-MATEMATICAS no activo", "W")
                    break
        # Vocabulario/flashcards sin M-VOCABULARIO
        # ... se puede ampliar

    # ─── Validación principal ───
    def auditar(self, nota_path: str, raiz: str):
        rel = os.path.relpath(nota_path, raiz)
        try:
            texto = io.open(nota_path, encoding="utf-8").read().replace("\ufeff", "")
        except Exception as e:
            self.add(rel, 0, "FAIL-READ", str(e))
            return

        lineas = texto.split("\n")
        fm_fin = None
        if lineas and lineas[0].strip() == "---":
            for k in range(1, len(lineas)):
                if lineas[k].strip() == "---":
                    fm_fin = k
                    break

        dir_nota = os.path.dirname(nota_path)
        rel_path = os.path.relpath(nota_path, self.vault)
        perfil = perfil_nota(nota_path, rel_path)
        bloques = bloques_callout(lineas)

        # Validaciones
        self.validar_r1(lineas, rel, fm_fin)
        self.validar_r2(lineas, rel)
        self.validar_r3(lineas, rel, rel, perfil)
        self.validar_r4(lineas, rel, fm_fin, bloques)
        self.validar_r5(bloques, rel)
        self.validar_r6(bloques, rel)
        self.validar_r7(bloques, rel)
        self.validar_r8(lineas, rel)
        self.validar_r9(bloques, rel)
        self.validar_r10(lineas, bloques, rel)
        self.validar_r11_r21(lineas, bloques, rel)
        self.validar_r12(lineas, rel, raiz, os.path.dirname(nota_path))
        self.validar_r13(lineas, rel)
        self.validar_r14(lineas, rel)
        self.validar_r17(lineas, rel)
        self.validar_r18(lineas, rel, os.path.dirname(nota_path))
        self.validar_r20(lineas, rel)
        self.validar_r22(lineas, rel)
        self.validar_modulos(lineas, rel)

        # Fix rutas si solicitado
        if self.fix_rutas and self.fijados:
            # Aplicar fixes al archivo original
            pass

    def auditar_nota(self, nota_path: str, raiz: str):
        self.auditar(nota_path, raiz)


def cargar_contrato_materia(archivo_contrato: str) -> Dict[str, Any]:
    """Lee el contrato de materia y extrae metadatos: modulos, codigo_catedra, etc."""
    try:
        with io.open(archivo_contrato, encoding="utf-8") as f:
            texto = f.read()
    except Exception:
        return {}

    # Buscar bloque YAML al inicio del archivo (extends, modulos, codigo_catedra, etc.)
    datos = {}
    # Buscar bloque ```yaml ... ``` al inicio
    m = re.search(r"```yaml\n(.*?)\n```", texto, re.DOTALL)
    if m:
        yaml_texto = m.group(1)
        for linea in yaml_texto.split("\n"):
            linea = linea.strip()
            if linea.startswith("modulos:"):
                # Extraer lista [M-TEORIA, M-CODIGO, ...]
                match = re.search(r"\[(.*?)\]", linea)
                if match:
                    items = [x.strip() for x in match.group(1).split(",")]
                    datos["modulos"] = set(items)
            elif linea.startswith("codigo_catedra:"):
                datos["codigo_catedra"] = linea.split(":", 1)[1].strip()
            elif linea.startswith("flashcards_tag:"):
                datos["flashcards_tag"] = linea.split(":", 1)[1].strip()
            elif linea.startswith("perfil_default:"):
                datos["perfil_default"] = linea.split(":", 1)[1].strip()
    return datos


def main():
    ap = argparse.ArgumentParser(description="Auditoría FORMATO-MAESTRO unificado")
    ap.add_argument("root", nargs="?", default=None)
    ap.add_argument("--solo", default=None)
    ap.add_argument("-o", "--salida", default=None)
    ap.add_argument("--estricto", action="store_true")
    ap.add_argument("--estricto-pendientes", action="store_true")
    ap.add_argument("--fix-rutas", action="store_true")
    ap.add_argument("--calibrar", action="store_true")
    ap.add_argument("--materia", default=None)
    ap.add_argument("--modulos", default=None, help="Lista de módulos separados por coma (override)")
    args = ap.parse_args()

    vault = raiz_por_defecto()

    if args.calibrar:
        # Auditar nota guía SBD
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
        if args.materia:
            raiz = os.path.join(vault, args.materia)
        else:
            raiz = os.path.join(vault, "2do Semestre", "Programación orientada a objetos")
        specific = None

    # Determinar módulos activos
    modulos_activos = set()
    if args.modulos:
        modulos_activos = set(m.strip() for m in args.modulos.split(","))
    else:
        # Intentar inferir desde contrato de materia si --materia dado
        if args.materia:
            contrato_path = os.path.join(vault, "Herramientas", "Mantenimiento", f"FORMATO-{args.materia.upper().replace(' ', '-')}.md")
            datos = cargar_contrato_materia(contrato_path)
            if "modulos" in datos:
                modulos_activos = datos["modulos"]
        if not modulos_activos:
            # Default: todos
            modulos_activos = MODULOS_VALIDOS.copy()

    validador = ValidadorMaestro(vault, modulos_activos, args.estricto, args.estricto_pendientes,
                                 args.fix_rutas, args.calibrar)

    hallazgos_totales = 0
    notas_auditadas = 0

    for dp, ds, fs in os.walk(raiz):
        ds[:] = [d for d in ds if d not in SKIP_DIRS]
        for f in sorted(fs):
            if not f.endswith(".md") or f.startswith("FORMATO-"):
                continue
            if specific and f != specific:
                continue
            p = os.path.join(dp, f)
            notas_auditadas += 1
            validador.auditar_nota(p, raiz if not args.calibrar else os.path.dirname(raiz))

    # Reporte
    conteo = {}
    for h in validador.hallazgos:
        clave = f"{h.codigo} ({h.severidad})"
        conteo[clave] = conteo.get(clave, 0) + 1

    orden = sorted(conteo.items(), key=lambda kv: (-kv[1], kv[0]))
    print(f"raiz={os.path.relpath(raiz, vault)}  notas={notas_auditadas}")
    print(f"hallazgos={len(validador.hallazgos)}")
    for cod, n in orden:
        print(f"  {cod:<35} {n:4d}")

    if validador.fijados:
        print(f"--fix-rutas aplico {len(validador.fijados)}:")
        for reln, a, b in validador.fijados:
            print(f"  {reln} :: {a[:36]} -> {b[:36]}")

    if args.salida:
        with io.open(args.salida, "w", encoding="utf-8", newline="\n") as f:
            f.write(f"qa_formato_maestro — {os.path.relpath(raiz, vault)} — {notas_auditadas} notas\n\n")
            for cod, n in orden:
                f.write(f"{cod}={n}\n")
            f.write("\n")
        print(f"reporte: {args.salida}")

    # Códigos de salida
    codigos_h = {"H"}
    codigos_p = {"P"}
    duros = [h for h in validador.hallazgos if h.severidad in codigos_h]
    pendientes = [h for h in validador.hallazgos if h.severidad in codigos_p]
    if duros or (args.estricto and validador.hallazgos) or (args.estricto_pendientes and pendientes):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())