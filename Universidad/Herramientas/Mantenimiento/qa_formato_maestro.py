#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
qa_formato_maestro.py — Validador unificado para FORMATO-MAESTRO v4 (R1–R33 + 12 módulos).

Uso rápido:
  py -3.12 qa_formato_maestro.py --solo "<nota o carpeta>" [--modulos M-TEORIA,...]
  py -3.12 qa_formato_maestro.py --materia ALGEBRA
  py -3.12 qa_formato_maestro.py --solo "<nota>" --detalle

Códigos de salida: 0 sin hallazgos duros (H); 1 si hay H; con --estricto falla cualquier W.
"""

import argparse
import io
import os
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Set, Tuple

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
RE_WIKILINK = re.compile(r"(?<!!)\[\[([^\]]+)\]\]")
RE_MDLINK = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")
RE_BARE_URL = re.compile(r"(?<![(\[<])https?://[^\s)]+")
RE_LISTITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
RE_TABLE = re.compile(r"^\s*\|")
RE_TABLE_SEP = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")
RE_QA = re.compile(r"::")
RE_TAGS_FOOT = re.compile(r"^\s*\*\*Tags:\*\*")
RE_SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
RE_SR_META = re.compile(r"<!--SR:!(\d{4}-\d{2}-\d{2}),(\d+),(\d+)-->")
RE_WIKILINK_TYPED = re.compile(r"\[\[([^\]|]+)(?:\|tipo:([^|]+))?(?:\|([^\]]+))?\]\]")
RE_FRONTMATTER_KEY = re.compile(r"^(\w+):\s*(.*)$")
RE_FLASHCARDS_DIR = re.compile(r"^\s*#flashcards/[\w\-]+")
RE_ASSET_NOMBRE = re.compile(r"^[a-z0-9]+-u\d+-\d{2}-\d{2}-[a-z0-9-]+\.svg$")
RE_HTML_TAG = re.compile(
    r"</?(svg|img|div|span|table|thead|tbody|tr|td|th|iframe|script|style|a|p|br|b|i|ul|ol|li|details|summary|kbd|mark|section|article|header|footer)\b[^>]*>",
    re.I,
)
RE_HTML_PELIGROSO = re.compile(r"<\s*(svg|img|iframe|script|style)\b", re.I)
RE_PLACEHOLDER = re.compile(r"\b(?:TODO|FIXME|TBD|XXX)\b")
RE_LOREM = re.compile(r"lorem\s+ipsum", re.I)
RE_MOJIBAKE = ("Ã¡", "Ã©", "Ã", "Ã³", "Ãº", "Ã±", "Â", "â€", "ðŸ")
RE_FENCE_OPEN = re.compile(r"^\s*(?:>\s*)*```([A-Za-z0-9_+#.-]+)(.*)$")
RE_CALLOUT_TOP = re.compile(r"^\s*>\s*\[!")

CODE_LANGS = {
    "java", "python", "py", "cpp", "c++", "c", "csharp", "cs", "kotlin",
    "javascript", "js", "typescript", "ts", "sql", "go", "rust", "php",
    "ruby", "swift", "bash", "sh", "shell", "yaml", "yml", "json",
}

AJENO = ("_texto/", "contenido extra/", "herramientas/", "site/", "reportes/", "svg-pipeline/")

MODULOS_VALIDOS = {
    "M-TEORIA", "M-CODIGO", "M-MATEMATICAS", "M-MERMAID",
    "M-PYTHON-IMG", "M-IDIOMAS", "M-VOCABULARIO", "M-CIRCUITOS",
    "M-DATOS-VISUALES", "M-PROYECTOS", "M-ETICA-PENSAMIENTO", "M-DOCUMENTACION",
}

TIPOS_ENLACE_VALIDOS = {
    "definición", "definicion", "ejemplo", "ejercicio", "referencia", "prerequisito",
    "ver_también", "ver_tambien", "ampliación", "ampliacion",
}

TIPOS_CALLOUT_VALIDOS = {
    "note", "tip", "warning", "info", "success", "question", "example",
    "quote", "important", "summary", "danger", "todo",
}

ETIQUETAS_R14 = re.compile(
    r"\*\*(Se lee as[ií]|Por qu[eé] importa|Ejemplos?|Nota|C[uú]mo se lee|"
    r"Verificaci[oó]n|Analog[ií]a|Resumen|Para qu[eé] sirve|Qu[eé] notas|Pista|Caption)", re.I)
PIE_IMAGEN = re.compile(r"\*\*Pie de imagen:\*\*")

# ─── Utilidades ───

def sin_callout(linea: str) -> str:
    """Devuelve la línea sin los prefijos de blockquote de callout ('> ')."""
    return re.sub(r"^\s*(?:>\s*)+", "", linea)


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
    idx: Dict[str, List[str]] = {}
    for dp, ds, fs in os.walk(vault):
        ds[:] = [d for d in ds if d not in SKIP_DIRS]
        for f in fs:
            idx.setdefault(unicodedata.normalize("NFC", f), []).append(os.path.normpath(os.path.join(dp, f)))
    return idx


def resolver_asset(dir_nota: str, tgt: str, raiz: Optional[str], vault: str, idx: Dict) -> Optional[str]:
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


def resolver_wikilink(dir_nota: str, target: str, idx: Dict) -> bool:
    t = target.strip().split("#")[0].strip().replace("\\", "/")
    if not t:
        return True
    cands = [t]
    if not os.path.splitext(t)[1]:
        cands.append(t + ".md")
    for cand in cands:
        if existe(os.path.normpath(os.path.join(dir_nota, cand))):
            return True
        base = unicodedata.normalize("NFC", os.path.basename(cand))
        if idx.get(base):
            return True
    return False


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
    if "examenes" in ruta or "exámenes" in ruta:
        return "examen"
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
        depth = len(re.findall(r">", m.group("gg")))
        interior = []
        j = i + 1
        while j < n:
            mh = RE_CALL_HDR.match(lineas[j])
            if mh and len(re.findall(r">", mh.group("gg"))) <= depth:
                break
            mm = RE_CALL_CONT.match(lineas[j])
            if not mm:
                break
            interior.append((j, len(re.findall(r">", mm.group("gg"))), mm.group("resto")))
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
    dentro: Set[int] = set()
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


def es_asset_matematico(svg_path: str) -> bool:
    py = os.path.splitext(svg_path)[0] + ".py"
    if not os.path.isfile(py):
        return False
    try:
        with io.open(py, encoding="utf-8", errors="replace") as f:
            txt = f.read()
    except Exception:
        return False
    m = re.search(r"^#\s*tipo:\s*(.+)$", txt, re.M)
    return bool(m and m.group(1).strip().lower() == "funcion-matematica")


def metadatos_py(py_path: str) -> Dict[str, str]:
    datos: Dict[str, str] = {}
    try:
        with io.open(py_path, encoding="utf-8", errors="replace") as f:
            txt = f.read()
    except Exception:
        return datos
    for linea in txt.splitlines():
        m = re.match(r"^#\s*([A-Za-z_]+):\s*(.+?)\s*$", linea)
        if m:
            datos.setdefault(m.group(1).lower(), m.group(2).strip())
    return datos


def svg_sano(svg_path: str) -> Tuple[bool, Optional[ET.Element], Optional[str]]:
    try:
        with io.open(svg_path, encoding="utf-8", errors="replace") as f:
            texto = f.read()
    except Exception as e:
        return False, None, f"no se pudo leer: {e}"
    if len(texto.encode("utf-8", errors="ignore")) < 500:
        return False, None, "SVG demasiado pequeño o vacío"
    try:
        root = ET.fromstring(texto)
    except ET.ParseError as e:
        return False, None, f"XML inválido: {e}"
    # Texto visible (excluye <style>/<script>)
    visible = []
    for el in root.iter():
        tag = el.tag.split("}")[-1].lower()
        if tag in ("style", "script"):
            continue
        if el.text and el.text.strip():
            visible.append(el.text.strip())
        if el.tail and el.tail.strip() and tag in ("text", "tspan", "p", "div", "span"):
            visible.append(el.tail.strip())
    if not visible:
        return False, root, "sin texto visible"
    return True, root, texto


def es_svg_mermaid(root: Optional[ET.Element]) -> bool:
    if root is None:
        return False
    if root.get("id") == "my-svg":
        return True
    if root.get("aria-roledescription"):
        return True
    return False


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
    def __init__(self, vault: str, modulos_activos: Set[str], estricto: bool,
                 estricto_pendientes: bool, fix_rutas: bool, calibrar: bool,
                 perfil_override: Optional[str] = None):
        self.vault = vault
        self.modulos_activos = modulos_activos
        self.estricto = estricto
        self.estricto_pendientes = estricto_pendientes
        self.fix_rutas = fix_rutas
        self.calibrar = calibrar
        self.perfil_override = perfil_override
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
            if len(h1) > 1:
                self.add(archivo, h1[1] + 1, "R29-multi-h1", "más de un H1", "H")

    # ─── R3: Perfiles y H2 ───
    def validar_r3(self, lineas: List[str], archivo: str, perfil: str):
        h2_lineas: List[Tuple[int, str]] = []
        for i, ln in enumerate(lineas):
            m = RE_H.match(ln)
            if m and len(m.group(1)) == 2:
                h2_lineas.append((i, m.group(2)))
        h2_join = "\n".join(t for _, t in h2_lineas)

        if perfil == "clase" and "M-TEORIA" in self.modulos_activos:
            requeridas = ["Introducción", "Definiciones Formales", "Ejercicios Propuestos",
                          "Metas de Aprendizaje", "Referencias", "Repaso SR", "Conexiones", "Seguir estudiando"]
            for nombre in requeridas:
                if nombre not in h2_join:
                    self.add(archivo, 0, "R3-seccion-falta", f"clase (M-TEORIA): falta '{nombre}'", "W")

        for i, tit in h2_lineas:
            if not RE_EMOJI.search(tit):
                self.add(archivo, i + 1, "R3-h2-emoji", tit[:50], "W")

        # Separador --- entre H2 consecutivas
        for (i1, _), (i2, _) in zip(h2_lineas, h2_lineas[1:]):
            if not any(RE_RULE.match(lineas[k]) for k in range(i1 + 1, i2)):
                self.add(archivo, i2 + 1, "R3-sin-separador", "H2 sin '---' respecto de la anterior", "W")

    # ─── R4: Todo en callouts ───
    def validar_r4(self, lineas: List[str], archivo: str, fm_fin: Optional[int], bloques: List[Dict]):
        dentro: Set[int] = set()
        for b in bloques:
            for i in range(b["inicio"], b["fin"] + 1):
                dentro.add(i)

        en_fence = False
        solo_link = re.compile(r"^\s*(?:!\[\[|\[\[).*$")
        tags_linea = re.compile(r"^\s*(?:[*_]+\s*)*(?:#[\w\-/#.]+|tags\s*:)", re.I)

        for i, ln in enumerate(lineas):
            if fm_fin is not None and i <= fm_fin:
                continue
            if i in dentro:
                # muy dentro seguimos el estado de fences para no confundir
                continue
            if ln.lstrip().startswith("```"):
                if not en_fence:
                    self.add(archivo, i + 1, "R4-fence-top", ln.strip()[:60], "H")
                en_fence = not en_fence
                continue
            if en_fence:
                continue
            s = ln.strip()
            if not s or RE_RULE.match(ln) or RE_H.match(ln) or RE_FLASHCARDS_DIR.match(ln):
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
            if b["tipo"] not in TIPOS_CALLOUT_VALIDOS:
                self.add(archivo, b["inicio"] + 1, "R5-tipo-invalido", f"[{b['tipo']}]", "W")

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

    # ─── R7b: callouts top-level pegados en el mismo blockquote ───
    def validar_callouts_pegados(self, lineas: List[str], archivo: str):
        i, n = 0, len(lineas)
        while i < n:
            if not lineas[i].lstrip().startswith(">"):
                i += 1
                continue
            inicio = i
            while i < n and lineas[i].lstrip().startswith(">"):
                i += 1
            headers = [k for k in range(inicio, i) if RE_CALLOUT_TOP.match(lineas[k])]
            for k in headers[1:]:
                self.add(archivo, k + 1, "R7-callout-pegado",
                         "dos callouts top-level en el mismo blockquote: separa con una línea en blanco real (sin '>')",
                         "W")

    # ─── R8: `> >` solo en callout anidado ───
    def validar_r8(self, lineas: List[str], archivo: str):
        anidado = lineas_callout_anidado(lineas)
        for i, ln in enumerate(lineas):
            mm = RE_CALL_CONT.match(ln)
            if not mm:
                continue
            if mm.group("gg").count(">") >= 2 and i not in anidado:
                self.add(archivo, i + 1, "R8-doble-gt-sin-callout", f"'> >' sin callout anidado: {ln.strip()[:44]}", "H")

    # ─── R10: Metas con checkboxes ───
    def validar_r10(self, lineas: List[str], bloques: List[Dict], archivo: str):
        inicio_metas = None
        fin_metas = None
        for i, ln in enumerate(lineas):
            if ln.strip().startswith("## ") and "Metas de Aprendizaje" in ln:
                inicio_metas = i
                for k in range(i + 1, len(lineas)):
                    if RE_H.match(lineas[k]) and len(RE_H.match(lineas[k]).group(1)) <= 2:
                        fin_metas = k
                        break
                if fin_metas is None:
                    fin_metas = len(lineas)
                break
        for b in bloques:
            en_metas = inicio_metas is not None and inicio_metas < b["inicio"] < (fin_metas or len(lineas))
            if not en_metas and "Metas de Aprendizaje" not in b["titulo"]:
                continue
            for idx, depth, rest in b["lineas"]:
                if depth != b["depth"] or not rest.strip():
                    continue
                if RE_QA.search(rest):
                    continue
                if not re.match(r"^\s*- \[[ x]\]", rest):
                    self.add(archivo, idx + 1, "R10-metas-checkbox", rest.strip()[:44], "W")
                    break

    # ─── R11 / R21: Flashcards SR ───
    def validar_r11_r21(self, lineas: List[str], bloques: List[Dict], archivo: str):
        directiva = any(RE_FLASHCARDS_DIR.match(ln) for i, ln in enumerate(lineas)
                        if not any(b["inicio"] <= i <= b["fin"] for b in bloques))
        for b in bloques:
            if "\U0001F9E0" not in b["titulo"]:
                continue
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
                    m = RE_SR_META.search(s)
                    if not m:
                        self.add(archivo, idx + 1, "R21-sr-metadata", f"falta metadata SR: {s[:50]}", "W")
                    else:
                        fecha, intervalo, factor = m.groups()
                        if not (re.match(r"^\d{4}-\d{2}-\d{2}$", fecha) and intervalo.isdigit() and factor.isdigit()):
                            self.add(archivo, idx + 1, "R21-sr-metadata", f"metadata SR inválida: {m.group(0)}", "W")
            if items_guion and not directiva:
                self.add(archivo, b["inicio"] + 1, "R11-sin-directiva", "faltan directiva #flashcards/<tag> fuera del callout", "W")

    # ─── R12: Rutas assets ───
    def validar_r12(self, lineas: List[str], archivo: str, raiz: Optional[str], dir_nota: str):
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
                    norm = resolved.replace("\\", "/").lower()
                    if "/unidad 0 - guias y ejercicios/diagramas/" not in norm and "/diagramas/" not in norm:
                        self.add(archivo, i + 1, "R12-diagrama-fuera", f"SVG fuera de Diagramas: {tgt[:50]}", "W")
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
            for k in range(i + 1, min(n, i + 8)):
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
            tiene_pie = any(PIE_IMAGEN.search(x) for x in ventana)
            tiene_etiqueta_r14 = any(ETIQUETAS_R14.search(x) for x in ventana)
            tiene_prosa = any("![[" not in x and len(re.sub(r"^>\s*", "", x)) >= 60 for x in ventana)
            if not (tiene_pie or tiene_etiqueta_r14 or tiene_prosa):
                self.add(archivo, i + 1, "R14-embed-sin-explicacion", f"embed visual sin lectura propia: {ln.strip()[:50]}", "W")

        i = 0
        n = len(lineas)
        while i < n:
            m = RE_CALL_HDR.match(lineas[i])
            if not m:
                i += 1
                continue
            depth = len(re.findall(r">", m.group("gg")))
            titulo = m.group("titulo")
            interior = []
            j = i + 1
            while j < n:
                mh = RE_CALL_HDR.match(lineas[j])
                if mh and len(re.findall(r">", mh.group("gg"))) <= depth:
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

    # ─── R15: capturas de clase (heurística de cita de página) ───
    def validar_r15(self, lineas: List[str], archivo: str):
        for i, ln in enumerate(lineas):
            if "![[" in ln and ".png" in ln.lower():
                bloque = "\n".join(lineas[i: min(len(lineas), i + 10)])
                if not re.search(r"\b(?:p\.?|pp\.?)\s*\d+|\bslides?\w*\s*,?\s*p", bloque, re.I):
                    # solo avisar si parece captura de deck
                    if any(k in ln.lower() for k in ("slide", "deck", "lamina", "lámina")):
                        self.add(archivo, i + 1, "R15-sin-cita-pagina", ln.strip()[:60], "W")

    # ─── R18: Diagramas versionados (mermaid -> solo SVG) ───
    def validar_r18(self, lineas: List[str], archivo: str):
        for i, ln in enumerate(lineas):
            if ln.strip().startswith("```mermaid"):
                self.add(archivo, i + 1, "R18-mermaid-en-md", "mermaid crudo en .md prohibido (usa SVG)", "H")

    # ─── R17: Tablas semánticas ───
    def validar_r17(self, lineas: List[str], archivo: str):
        limpias = [sin_callout(ln) for ln in lineas]
        en_fence = False
        i, n = 0, len(lineas)
        while i < n:
            s = limpias[i]
            if s.lstrip().startswith("```"):
                en_fence = not en_fence
                i += 1
                continue
            if en_fence:
                i += 1
                continue
            if RE_TABLE.match(s) and not RE_TABLE_SEP.match(s):
                if i + 1 < n and RE_TABLE_SEP.match(limpias[i + 1]):
                    celdas = [c.strip() for c in s.split("|") if c.strip()]
                    if len(celdas) < 2:
                        self.add(archivo, i + 1, "R17-columnas", "tabla con menos de 2 columnas", "W")
                    sep = limpias[i + 1].strip()
                    partes = [p.strip() for p in sep.split("|") if p.strip()]
                    for p in partes:
                        if not (p.startswith(":") or p.endswith(":")):
                            self.add(archivo, i + 2, "R17-alineacion", f"columna sin alineación explícita: '{p}'", "W")
                            break
                    # filas de datos (hasta la próxima línea que no sea fila de tabla)
                    j = i + 2
                    filas = 0
                    while j < n and RE_TABLE.match(limpias[j]) and not RE_TABLE_SEP.match(limpias[j]):
                        filas += 1
                        j += 1
                    if filas < 1:
                        self.add(archivo, i + 1, "R17-filas", "tabla sin filas de datos", "W")
                    i = j
                    continue
                elif i + 1 < n and "|" in limpias[i + 1]:
                    self.add(archivo, i + 2, "R17-separador", "separador de tabla inválido o sin alineación", "W")
                    i += 2
                    continue
            i += 1

    # ─── R19: Snippets con metadata (M-CODIGO) ───
    def validar_r19(self, lineas: List[str], archivo: str):
        norm_lang = {"py": "python", "js": "javascript", "ts": "typescript",
                     "c++": "cpp", "cs": "csharp", "sh": "bash", "shell": "bash",
                     "yml": "yaml"}
        for i, ln in enumerate(lineas):
            m = RE_FENCE_OPEN.match(ln)
            if not m:
                continue
            lang = m.group(1).lower()
            if lang not in CODE_LANGS:
                continue
            attrs_txt = m.group(2)
            attrs = {}
            for am in re.finditer(r"""([A-Za-z_][\w-]*)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s]+))""", attrs_txt):
                attrs[am.group(1).lower()] = (am.group(2) or am.group(3) or am.group(4) or "").strip()
            if not attrs.get("title"):
                self.add(archivo, i + 1, "R19-snippet-sin-title",
                         f"fence '{lang}' sin title=\"...\" (R19)", "W")
            if "lang" in attrs:
                la = norm_lang.get(attrs["lang"].lower(), attrs["lang"].lower())
                lf = norm_lang.get(lang, lang)
                if la != lf:
                    self.add(archivo, i + 1, "R19-lang-incoherente",
                             f"fence '{lang}' con lang='{attrs['lang']}'", "W")

    # ─── R20: Pie de imagen ───
    def validar_r20(self, lineas: List[str], archivo: str):
        for i, ln in enumerate(lineas):
            for m in RE_EMBED.finditer(ln):
                tgt = m.group(1).split("|")[0].split("#")[0].strip()
                if not tgt.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".svg")):
                    continue
                # Buscar Pie de imagen en las líneas siguientes dentro del callout
                pie_idx = None
                for k in range(i + 1, min(len(lineas), i + 12)):
                    s = lineas[k].strip()
                    if not s.startswith(">"):
                        break
                    if PIE_IMAGEN.search(s):
                        pie_idx = k
                        break
                if pie_idx is not None:
                    # Verificar lista numerada 1. o 1= en las siguientes líneas
                    formato_ok = False
                    for k in range(pie_idx, min(len(lineas), pie_idx + 9)):
                        s = lineas[k].strip()
                        if not s.startswith(">"):
                            break
                        if re.search(r"(^|[>!\s])1\s*(?:\.|:|=)", re.sub(r"^\s*>\s?", "", s)):
                            formato_ok = True
                            break
                    if not formato_ok:
                        self.add(archivo, pie_idx + 1, "R20-formato", "Pie de imagen sin lista numerada (1. ... / 1=...)", "W")
                else:
                    if tgt.lower().rsplit(".", 1)[-1] in ("png", "jpg", "jpeg", "webp"):
                        # R14: un callout 📖 de deck se satisface con al menos una etiqueta de lectura.
                        titulo_callout = ""
                        for k in range(i, max(-1, i - 60), -1):
                            if not lineas[k].lstrip().startswith(">"):
                                break
                            mh = RE_CALL_HDR.match(lineas[k])
                            if mh:
                                titulo_callout = mh.group("titulo")
                                break
                        es_deck = ("\U0001F4D6" in titulo_callout or
                                   any(w in titulo_callout.lower() for w in ("deck", "lámina", "lamina", "diapositiva", "slide")))
                        if es_deck:
                            ventana = "\n".join(lineas[i + 1: min(len(lineas), i + 12)])
                            if not ETIQUETAS_R14.search(ventana):
                                self.add(archivo, i + 1, "R20-falta",
                                         "captura de deck sin etiqueta de lectura (R14/R20)", "W")
                        else:
                            self.add(archivo, i + 1, "R20-falta",
                                     "captura PNG sin **Pie de imagen:** (R20: lista numerada inmediata)", "W")

    # ─── R22: Enlaces tipados ───
    def validar_r22(self, lineas: List[str], archivo: str):
        for i, ln in enumerate(lineas):
            for m in RE_WIKILINK_TYPED.finditer(ln):
                tipo = m.group(2)
                if tipo:
                    tipo_norm = tipo.lower().strip()
                    if tipo_norm not in TIPOS_ENLACE_VALIDOS:
                        self.add(archivo, i + 1, "R22-tipo-invalido",
                                 f"tipo de enlace inválido: '{tipo}' (válidos: {', '.join(sorted(TIPOS_ENLACE_VALIDOS))})", "W")
        # En Conexiones y Seguir estudiando, todo wikilink debe ir tipado.
        en_seccion = False
        for i, ln in enumerate(lineas):
            if ln.startswith("## "):
                t = ln[3:].strip().lower()
                en_seccion = ("conexiones" in t) or ("seguir estudiando" in t)
                continue
            if not en_seccion:
                continue
            for m in RE_WIKILINK.finditer(ln):
                crudo = m.group(1)
                if re.search(r"\|tipo:", crudo):
                    continue
                self.add(archivo, i + 1, "R22-sin-tipo",
                         f"enlace sin tipo en Conexiones/Seguir estudiando: [[{crudo[:40]}]]", "W")

    # ─── R25–R28: assets SVG (procedencia, excepción matemática, naming, robustez) ───
    def validar_assets(self, lineas: List[str], archivo: str, dir_nota: str, raiz: Optional[str]):
        vistos: Set[str] = set()
        for i, ln in enumerate(lineas):
            for m in RE_EMBED.finditer(ln):
                tgt = m.group(1).split("|")[0].split("#")[0].strip()
                if not tgt.lower().endswith(".svg"):
                    continue
                resolved = resolver_asset(dir_nota, tgt, raiz, self.vault, self.idx)
                if not resolved:
                    continue  # R12 ya reporta embed roto
                norm = os.path.normcase(os.path.abspath(resolved))
                if norm in vistos:
                    continue
                vistos.add(norm)
                self._validar_svg_asset(resolved, archivo, i + 1)

    def _validar_svg_asset(self, svg_path: str, archivo: str, linea: int):
        base = os.path.splitext(svg_path)[0]
        mmd_path = base + ".mmd"
        py_path = base + ".py"
        svg_name = os.path.basename(svg_path)
        ok_svg, root_svg, texto_svg = svg_sano(svg_path)
        if not ok_svg:
            self.add(archivo, linea, "R28-svg-invalido", f"{svg_name}: {texto_svg}", "H")

        # R27 naming
        if not RE_ASSET_NOMBRE.match(svg_name):
            self.add(archivo, linea, "R27-naming", f"{svg_name}: fuera del patrón <materia>-uX-YY-NN-tipo.svg", "W")
        else:
            m_nom = re.match(r"^[a-z0-9]+-u(\d+)-(\d{2})-(\d{2})-", svg_name)
            mu = re.search(r"Unidad (\d+)", archivo)
            mn = re.search(r"^(\d+) - ", os.path.basename(archivo))
            if m_nom and mu and mn:
                if int(m_nom.group(1)) != int(mu.group(1)) or int(m_nom.group(2)) != int(mn.group(1)):
                    self.add(archivo, linea, "R27-naming-nota",
                             f"{svg_name}: u{m_nom.group(1)}-{m_nom.group(2)} no coincide con Unidad {mu.group(1)} / nota {mn.group(1)}",
                             "W")

        if os.path.isfile(mmd_path):
            # R18/R25: cabecera per-line %% y campos
            try:
                with io.open(mmd_path, encoding="utf-8", errors="replace") as f:
                    mmd_txt = f.read()
            except Exception:
                mmd_txt = ""
            lineas_mmd = [l.rstrip() for l in mmd_txt.splitlines()]
            no_vacias = [l for l in lineas_mmd if l.strip()]
            if not no_vacias:
                self.add(archivo, linea, "R25-mmd-vacio", f"{os.path.basename(mmd_path)}: archivo vacío", "H")
            else:
                primera = no_vacias[0].strip()
                if primera == "%%":
                    self.add(archivo, linea, "R18-cabecera-bloque",
                             f"{os.path.basename(mmd_path)}: cabecera en bloque '%% ... %%' (debe ser '%% campo: valor' por línea)", "H")
                if any(l.strip().startswith("```") for l in lineas_mmd):
                    self.add(archivo, linea, "R18-fence-en-mmd", f"{os.path.basename(mmd_path)}: fence markdown dentro de .mmd", "H")
                # Cabecera: líneas iniciales que empiezan por %% antes de la primera línea de diagrama
                header_lines = []
                for l in no_vacias:
                    if l.strip().startswith("%%"):
                        header_lines.append(l.strip())
                    else:
                        break
                header = "\n".join(header_lines)
                campos = {}
                for l in header_lines:
                    mc = re.match(r"^%%\s*([A-Za-z_]+)\s*:\s*(.*)$", l)
                    if mc:
                        campos[mc.group(1).lower()] = mc.group(2).strip().strip('"').strip("'")
                faltan = [k for k in ("version", "author", "date", "description", "generator") if k not in campos]
                if faltan:
                    self.add(archivo, linea, "R18-campos-faltantes",
                             f"{os.path.basename(mmd_path)}: faltan campos {', '.join(faltan)}", "W")
                if campos.get("generator") and campos["generator"] != "mmdc_ligero.py":
                    self.add(archivo, linea, "R25-generador",
                             f"{os.path.basename(mmd_path)}: generator='{campos['generator']}' (se espera mmdc_ligero.py)", "W")
                if "version" in campos and not RE_SEMVER.match(campos.get("version", "")):
                    self.add(archivo, linea, "R18-version", f"{os.path.basename(mmd_path)}: version no semver", "W")
                if "date" in campos and not re.match(r"^\d{4}-\d{2}-\d{2}$", campos.get("date", "")):
                    self.add(archivo, linea, "R18-date", f"{os.path.basename(mmd_path)}: date no YYYY-MM-DD", "W")

            # R25 firma Mermaid en el SVG
            if ok_svg and root_svg is not None and not es_svg_mermaid(root_svg):
                self.add(archivo, linea, "R25-svg-no-mermaid",
                         f"{svg_name}: sin firma de Mermaid (¿dibujado a mano o script ad hoc?)", "H")
            # R28 frescura
            try:
                if os.path.getmtime(svg_path) + 1.0 < os.path.getmtime(mmd_path):
                    self.add(archivo, linea, "R28-svg-obsoleto", f"{svg_name}: más antiguo que su .mmd", "W")
            except OSError:
                pass
        elif os.path.isfile(py_path):
            # R26 excepción matemática
            meta = metadatos_py(py_path)
            tipo = (meta.get("tipo") or "").lower()
            if tipo != "funcion-matematica":
                self.add(archivo, linea, "R26-tipo-invalido",
                         f"{os.path.basename(py_path)}: tipo='{meta.get('tipo', '')}' (solo se permite funcion-matematica)", "H")
            requeridos = ("asset", "tipo", "generador", "render", "descripcion")
            faltan = [k for k in requeridos if not meta.get(k)]
            if faltan:
                self.add(archivo, linea, "R26-py-sin-metadata",
                         f"{os.path.basename(py_path)}: faltan metadatos {', '.join(faltan)}", "H")
            if "matplotlib" not in (meta.get("generador") or "").lower():
                self.add(archivo, linea, "R26-generador", f"{os.path.basename(py_path)}: generador debe ser matplotlib", "W")
            if ok_svg and "matplotlib" not in (texto_svg or "").lower():
                self.add(archivo, linea, "R26-svg-sin-firma", f"{svg_name}: sin firma de matplotlib", "W")
            if ok_svg and root_svg is not None and es_svg_mermaid(root_svg):
                self.add(archivo, linea, "R26-svg-mermaid", f"{svg_name}: SVG Mermaid no puede declararse gráfica de función", "H")
            try:
                if os.path.getmtime(svg_path) + 1.0 < os.path.getmtime(py_path):
                    self.add(archivo, linea, "R28-svg-obsoleto", f"{svg_name}: más antiguo que su .py", "W")
            except OSError:
                pass
        else:
            self.add(archivo, linea, "R25-svg-sin-fuente",
                     f"{svg_name}: SVG sin fuente .mmd ni .py (R25/R26: prohibido SVG a mano)", "H")

    # ─── R29: jerarquía de encabezados ───
    def validar_r29(self, lineas: List[str], archivo: str):
        prev = None
        en_fence = False
        for i, ln in enumerate(lineas):
            if ln.lstrip().startswith("```"):
                en_fence = not en_fence
                continue
            if en_fence:
                continue
            m = RE_H.match(ln)
            if not m:
                continue
            nivel = len(m.group(1))
            if nivel >= 5:
                self.add(archivo, i + 1, "R29-h5-h6", f"H{nivel}: {m.group(2)[:40]}", "W")
            if prev is not None and nivel > prev + 1:
                self.add(archivo, i + 1, "R29-salto-encabezado", f"H{prev} → H{nivel}: {m.group(2)[:40]}", "W")
            prev = nivel

    # ─── R30: codificación y texto sano ───
    def validar_r30(self, raw: bytes, texto: str, lineas: List[str], archivo: str):
        if raw.startswith(b"\xef\xbb\xbf"):
            self.add(archivo, 1, "R30-bom", "archivo con BOM UTF-8 (debe ser UTF-8 sin BOM)", "H")
        if "\ufffd" in texto:
            self.add(archivo, 1, "R30-reemplazo", "contiene U+FFFD (carácter de reemplazo)", "H")
        for moji in RE_MOJIBAKE:
            if moji in texto:
                self.add(archivo, 1, "R30-mojibake", f"posible mojibake detectado: '{moji}'", "H")
                break
        en_fence = False
        for i, ln in enumerate(lineas):
            if ln.lstrip().startswith("```"):
                en_fence = not en_fence
                continue
            if en_fence:
                continue
            if RE_PLACEHOLDER.search(ln) or RE_LOREM.search(ln):
                self.add(archivo, i + 1, "R30-placeholder", f"marcador provisional: {ln.strip()[:50]}", "W")

    # ─── R31: HTML/SVG inline ───
    def validar_r31(self, lineas: List[str], archivo: str):
        en_fence = False
        for i, ln in enumerate(lineas):
            if ln.lstrip().startswith("```"):
                en_fence = not en_fence
                continue
            if en_fence:
                continue
            # quitar comentarios HTML (SR)
            s = re.sub(r"<!--.*?-->", "", ln)
            for m in RE_HTML_TAG.finditer(s):
                sev = "H" if RE_HTML_PELIGROSO.search(m.group(0)) else "W"
                self.add(archivo, i + 1, "R31-html-inline", f"HTML inline: {m.group(0)[:40]}", sev)
                break

    # ─── R32: módulos ───
    def validar_modulos(self, lineas: List[str], archivo: str, dir_nota: str, raiz: Optional[str]):
        for i, ln in enumerate(lineas):
            limpia = sin_callout(ln)
            if limpia.lstrip().startswith("```") and any(
                    k in limpia.lower() for k in ("python", "java", "cpp", "c++", "javascript", "typescript", "sql")):
                if "M-CODIGO" not in self.modulos_activos:
                    self.add(archivo, 0, "MOD-CODIGO", "código detectado pero M-CODIGO no activo en contrato", "W")
                    break
        for i, ln in enumerate(lineas):
            if "$$" in ln or "\\begin{pmatrix}" in ln or "\\begin{matrix}" in ln or "\\begin{cases}" in ln:
                if "M-MATEMATICAS" not in self.modulos_activos:
                    self.add(archivo, 0, "MOD-MATEMATICAS", "LaTeX detectado pero M-MATEMATICAS no activo", "W")
                    break
        # SVG Mermaid / math plot sin módulo
        for i, ln in enumerate(lineas):
            for m in RE_EMBED.finditer(ln):
                tgt = m.group(1).split("|")[0].split("#")[0].strip()
                if not tgt.lower().endswith(".svg"):
                    continue
                resolved = resolver_asset(dir_nota, tgt, raiz, self.vault, self.idx)
                if not resolved:
                    continue
                base = os.path.splitext(resolved)[0]
                if os.path.isfile(base + ".mmd") and "M-MERMAID" not in self.modulos_activos:
                    self.add(archivo, 0, "MOD-MERMAID", "diagrama .mmd detectado pero M-MERMAID no activo", "W")
                    break
                if os.path.isfile(base + ".py") and es_asset_matematico(resolved):
                    if "M-PYTHON-IMG" not in self.modulos_activos and "M-MATEMATICAS" not in self.modulos_activos:
                        self.add(archivo, 0, "MOD-PYTHON-IMG", "gráfica matplotlib sin M-PYTHON-IMG/M-MATEMATICAS activo", "W")
                        break

    # ─── R33: enlaces internos y externos ───
    def validar_r33(self, lineas: List[str], archivo: str, dir_nota: str):
        en_fence = False
        for i, ln in enumerate(lineas):
            if ln.lstrip().startswith("```"):
                en_fence = not en_fence
                continue
            if en_fence:
                continue
            for m in RE_WIKILINK.finditer(ln):
                crudo = m.group(1)
                if "|" in crudo:
                    partes = crudo.split("|")
                    target = partes[0]
                else:
                    target = crudo
                if not target.strip() or target.strip().startswith("#"):
                    continue
                if not resolver_wikilink(dir_nota, target, self.idx):
                    self.add(archivo, i + 1, "R33-wikilink-roto", f"wikilink sin destino: [[{crudo[:50]}]]", "W")
            for m in RE_MDLINK.finditer(ln):
                texto, url = m.group(1).strip(), m.group(2).strip()
                if re.match(r"^(https?://|mailto:|#)", url, re.I):
                    if not texto:
                        self.add(archivo, i + 1, "R33-link-vacio", f"enlace sin texto: {url[:50]}", "W")
                    continue
                destino = url.split("#")[0]
                if destino and not existe(os.path.normpath(os.path.join(dir_nota, destino))):
                    self.add(archivo, i + 1, "R33-link-roto", f"enlace local roto: {url[:50]}", "W")
            if RE_BARE_URL.search(ln):
                # ignorar si está dentro de un enlace markdown ya procesado
                sin_links = RE_MDLINK.sub("", ln)
                if RE_BARE_URL.search(sin_links):
                    self.add(archivo, i + 1, "R33-url-desnuda", f"URL sin formato Markdown: {sin_links.strip()[:50]}", "W")

    # ─── Validación principal ───
    def auditar(self, nota_path: str, raiz: Optional[str]):
        rel = os.path.relpath(nota_path, self.vault).replace("\\", "/")
        try:
            with open(nota_path, "rb") as f:
                raw = f.read()
        except Exception as e:
            self.add(rel, 0, "FAIL-READ", str(e), "H")
            return
        try:
            texto = raw.decode("utf-8")
        except UnicodeDecodeError as e:
            self.add(rel, 0, "R30-utf8", f"no es UTF-8 válido: {e}", "H")
            return
        texto = texto.replace("\ufeff", "")
        lineas = texto.split("\n")

        fm_fin = None
        if lineas and lineas[0].strip() == "---":
            for k in range(1, len(lineas)):
                if lineas[k].strip() == "---":
                    fm_fin = k
                    break

        dir_nota = os.path.dirname(nota_path)
        rel_path = os.path.relpath(nota_path, self.vault)
        perfil = self.perfil_override or perfil_nota(nota_path, rel_path)
        bloques = bloques_callout(lineas)

        self.validar_r1(lineas, rel, fm_fin)
        self.validar_r2(lineas, rel)
        self.validar_r3(lineas, rel, perfil)
        self.validar_r4(lineas, rel, fm_fin, bloques)
        self.validar_r5(bloques, rel)
        self.validar_r6(bloques, rel)
        self.validar_r7(bloques, rel)
        self.validar_callouts_pegados(lineas, rel)
        self.validar_r8(lineas, rel)
        self.validar_r10(lineas, bloques, rel)
        self.validar_r11_r21(lineas, bloques, rel)
        self.validar_r12(lineas, rel, raiz, dir_nota)
        self.validar_r13(lineas, rel)
        self.validar_r14(lineas, rel)
        self.validar_r15(lineas, rel)
        self.validar_r17(lineas, rel)
        self.validar_r18(lineas, rel)
        self.validar_r19(lineas, rel)
        self.validar_r20(lineas, rel)
        self.validar_r22(lineas, rel)
        self.validar_assets(lineas, rel, dir_nota, raiz)
        self.validar_r29(lineas, rel)
        self.validar_r30(raw, texto, lineas, rel)
        self.validar_r31(lineas, rel)
        self.validar_modulos(lineas, rel, dir_nota, raiz)
        self.validar_r33(lineas, rel, dir_nota)

    def auditar_nota(self, nota_path: str, raiz: Optional[str]):
        self.auditar(nota_path, raiz)


def cargar_contrato_materia(archivo_contrato: str) -> Dict[str, Any]:
    """Lee el contrato de materia y extrae metadatos: modulos, codigo_catedra, etc."""
    try:
        with io.open(archivo_contrato, encoding="utf-8") as f:
            texto = f.read()
    except Exception:
        return {}
    datos: Dict[str, Any] = {}
    m = re.search(r"```yaml\n(.*?)\n```", texto, re.DOTALL)
    if m:
        for linea in m.group(1).split("\n"):
            linea = linea.strip()
            if linea.startswith("modulos:"):
                match = re.search(r"\[(.*?)\]", linea)
                if match:
                    items = [x.strip() for x in match.group(1).split(",") if x.strip()]
                    datos["modulos"] = set(items)
            elif linea.startswith("codigo_catedra:"):
                datos["codigo_catedra"] = linea.split(":", 1)[1].strip()
            elif linea.startswith("flashcards_tag:"):
                datos["flashcards_tag"] = linea.split(":", 1)[1].strip()
            elif linea.startswith("perfil_default:"):
                datos["perfil_default"] = linea.split(":", 1)[1].strip()
    return datos


MATERIAS = {
    "ALGEBRA": ("2do Semestre/Algebra Lineal", "FORMATO-ALGEBRA.md"),
    "POO": ("2do Semestre/Programación orientada a objetos", "FORMATO-POO.md"),
    "CYSOC": ("2do Semestre/Computación y Sociedad", "FORMATO-CYSOC.md"),
    "SBD": ("3er Semestre/Sistema de Bases de Datos", "FORMATO-SBD.md"),
    "FESD": ("3er Semestre/Fundamentos de Electricidad y Sistemas Digitales", "FORMATO-FESD.md"),
    "CIRCUITOS": ("3er Semestre/Fundamentos de Electricidad y Sistemas Digitales", "FORMATO-FESD.md"),
    "DISENO": ("3er Semestre/Diseño de Software", "FORMATO-DISENO.md"),
    "DSW": ("3er Semestre/Diseño de Software", "FORMATO-DISENO.md"),
    "MATDISC": ("3er Semestre/Matemáticas Discretas", "FORMATO-MATDISC.md"),
    "MATDIS": ("3er Semestre/Matemáticas Discretas", "FORMATO-MATDISC.md"),
    "CALCULO1": ("1er Semestre/Cálculo de una Variable", "FORMATO-CALCULO1.md"),
    "FISICA": ("1er Semestre/Física Mecánica", "FORMATO-FISICA.md"),
    "INGLES1": ("1er Semestre/Ingles I (B1-B2)", "FORMATO-INGLES1.md"),
    "INGLES2": ("2do Semestre/Ingles II (C1-C2)", "FORMATO-INGLES2.md"),
    "INGLES3": ("3er Semestre/Ingles III", "FORMATO-INGLES3.md"),
    "CALCULOVECTORIAL": ("2do Semestre/Cálculo Vectorial", "FORMATO-CALCULOVECTORIAL.md"),
    "CALCVEC": ("2do Semestre/Cálculo Vectorial", "FORMATO-CALCULOVECTORIAL.md"),
}


def main():
    ap = argparse.ArgumentParser(description="Auditoría FORMATO-MAESTRO v4 unificada (R1–R33)")
    ap.add_argument("root", nargs="?", default=None, help="Carpeta o archivo a auditar")
    ap.add_argument("--solo", default=None, help="Nota o carpeta relativa al vault (o absoluta)")
    ap.add_argument("-o", "--salida", default=None)
    ap.add_argument("--estricto", action="store_true")
    ap.add_argument("--estricto-pendientes", action="store_true")
    ap.add_argument("--fix-rutas", action="store_true")
    ap.add_argument("--calibrar", action="store_true")
    ap.add_argument("--materia", default=None, help="Clave de materia (ALGEBRA, POO, CYSOC, SBD, ...)")
    ap.add_argument("--modulos", default=None, help="Lista de módulos separados por coma (override)")
    ap.add_argument("--perfil", default=None, help="Forzar perfil de nota: clase|guia|indice|examen|indice-unidad")
    ap.add_argument("--detalle", action="store_true", help="Listar cada hallazgo")
    args = ap.parse_args()

    vault = raiz_por_defecto()
    solo_archivo: Optional[str] = None
    contrato_path: Optional[str] = None
    raiz = vault

    if args.calibrar:
        raiz = os.path.join(vault, "3er Semestre", "Sistema de Bases de Datos",
                            "Unidad 1 - Modelos de Datos y ER")
        solo_archivo = os.path.join(raiz, "01 - Dato, información y modelos de datos.md")
    elif args.solo:
        cand = args.solo if os.path.isabs(args.solo) else os.path.join(vault, args.solo)
        if os.path.isfile(cand):
            solo_archivo = cand
            raiz = os.path.dirname(cand)
        elif os.path.isdir(cand):
            raiz = cand
        else:
            # buscar por nombre de archivo en el vault
            base = os.path.basename(args.solo)
            encontrados = []
            for dp, ds, fs in os.walk(vault):
                ds[:] = [d for d in ds if d not in SKIP_DIRS]
                if base in fs:
                    encontrados.append(os.path.join(dp, base))
            if len(encontrados) == 1:
                solo_archivo = encontrados[0]
                raiz = os.path.dirname(solo_archivo)
            else:
                print(f"[ERROR] no se encontró --solo: {args.solo}", file=sys.stderr)
                return 2
    elif args.materia:
        clave = args.materia.upper().replace(" ", "").replace("-", "")
        if clave in MATERIAS:
            rel_dir, contrato = MATERIAS[clave]
            raiz = os.path.join(vault, rel_dir)
            contrato_path = os.path.join(vault, "Universidad", "Herramientas", "Mantenimiento", contrato)
        else:
            # intentar como ruta relativa al vault
            cand = args.materia if os.path.isabs(args.materia) else os.path.join(vault, args.materia)
            if os.path.isdir(cand):
                raiz = cand
            else:
                print(f"[ERROR] materia desconocida: {args.materia}", file=sys.stderr)
                return 2
    elif args.root:
        cand = args.root if os.path.isabs(args.root) else os.path.join(vault, args.root)
        if os.path.isfile(cand):
            solo_archivo = cand
            raiz = os.path.dirname(cand)
        else:
            raiz = cand
    else:
        raiz = os.path.join(vault, "2do Semestre", "Programación orientada a objetos")

    # Determinar módulos activos
    modulos_activos: Set[str] = set()
    if args.modulos:
        modulos_activos = set(m.strip() for m in args.modulos.split(",") if m.strip())
    elif contrato_path and os.path.isfile(contrato_path):
        datos = cargar_contrato_materia(contrato_path)
        if "modulos" in datos:
            modulos_activos = set(datos["modulos"])
    if not modulos_activos:
        modulos_activos = set(MODULOS_VALIDOS)

    validador = ValidadorMaestro(vault, modulos_activos, args.estricto, args.estricto_pendientes,
                                 args.fix_rutas, args.calibrar, perfil_override=args.perfil)

    notas_auditadas = 0
    archivos_a_auditar: List[str] = []
    if solo_archivo:
        archivos_a_auditar = [solo_archivo]
    else:
        for dp, ds, fs in os.walk(raiz):
            ds[:] = [d for d in ds if d not in SKIP_DIRS]
            for f in sorted(fs):
                if not f.endswith(".md") or f.startswith("FORMATO-"):
                    continue
                archivos_a_auditar.append(os.path.join(dp, f))

    for p in archivos_a_auditar:
        notas_auditadas += 1
        validador.auditar_nota(p, raiz)

    conteo: Dict[str, int] = {}
    for h in validador.hallazgos:
        clave = f"{h.codigo} ({h.severidad})"
        conteo[clave] = conteo.get(clave, 0) + 1

    orden = sorted(conteo.items(), key=lambda kv: (-kv[1], kv[0]))
    print(f"raiz={os.path.relpath(raiz, vault)}  notas={notas_auditadas}  hallazgos={len(validador.hallazgos)}")
    for cod, n in orden:
        print(f"  {cod:<38} {n:4d}")

    if args.detalle:
        print("\nDETALLE:")
        for h in sorted(validador.hallazgos):
            print(f"  {h.archivo}:{h.linea} [{h.severidad}] {h.codigo}: {h.mensaje}")

    if validador.fijados:
        print(f"--fix-rutas aplicó {len(validador.fijados)}:")
        for reln, a, b in validador.fijados:
            print(f"  {reln} :: {a[:36]} -> {b[:36]}")

    if args.salida:
        with io.open(args.salida, "w", encoding="utf-8", newline="\n") as f:
            f.write(f"qa_formato_maestro v4 — {os.path.relpath(raiz, vault)} — {notas_auditadas} notas\n\n")
            for cod, n in orden:
                f.write(f"{cod}={n}\n")
            f.write("\nDETALLE:\n")
            for h in sorted(validador.hallazgos):
                f.write(f"{h.archivo}:{h.linea} [{h.severidad}] {h.codigo}: {h.mensaje}\n")
        print(f"reporte: {args.salida}")

    duros = [h for h in validador.hallazgos if h.severidad in ("H",)]
    pendientes = [h for h in validador.hallazgos if h.severidad in ("P",)]
    if duros or (args.estricto and validador.hallazgos) or (args.estricto_pendientes and pendientes):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
