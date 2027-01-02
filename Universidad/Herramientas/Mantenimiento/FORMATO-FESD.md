---
dg-publish: false
---

# ⚡ FORMATO-FESD — Contrato de materia de Fundamentos de Electricidad y Sistemas Digitales

> [!info] 📖 Contrato que hereda del maestro y lo moldea
> **Versión:** 2.0.0 (2027-01-01) · **Hereda de:** `FORMATO-MAESTRO.md` 4.0.0 (R1–R33, 12 módulos, 5 perfiles).
> **Código de cátedra:** EYAG1037 · **Perfil por defecto:** `clase` · **Módulos activos:** `M-TEORIA`, `M-MATEMATICAS`, `M-MERMAID`, `M-CIRCUITOS`, `M-CODIGO`.
> **Validador canónico:** `qa_formato_maestro.py --materia FESD` (alias `--materia CIRCUITOS`).
>
> Este archivo **no repite** las reglas R1–R33: las hereda del maestro y declara solo lo que FESD moldea para su propio contenido (**F1–F10**). Si una regla local y el maestro parecen chocar, manda el maestro. Vive en `Universidad/Herramientas/Mantenimiento/`, no dentro de la carpeta de la materia.

```yaml
extends: FORMATO-MAESTRO.md
modulos: [M-TEORIA, M-MATEMATICAS, M-MERMAID, M-CIRCUITOS, M-CODIGO]
perfil_default: clase
codigo_catedra: EYAG1037
flashcards_tag: fesd
```

## 1 · Qué hereda FESD del maestro

| Bloque | Reglas heredadas | Qué significa en FESD |
|---|---|---|
| Frontmatter y título | R1, R2, R23, R24 | `dg-publish: true`, `tags` con `EYAG1037` + unidad + temas, un solo H1 con emoji; `version`, `changelog` y `quality` opcionales (recomendados, F8) |
| Secciones y jerarquía | R3, R29 | H2 con emoji y `---` en raíz; H1 → H2 → H3 sin saltos; las 8 canónicas del maestro y el molde local de F1 |
| Callouts | R4–R9 | Todo el cuerpo dentro de callouts; título obligatorio; línea `>` en blanco tras el header; separadores internos; anidado plegable `> > [!success]-`; etiquetas en negrita |
| Metas y repaso | R10, R11, R21 | Metas con checkboxes `- [ ]`; directiva `#flashcards/fesd-uN` en raíz; tarjetas dentro del callout `🧠` con metadata SR obligatoria |
| Assets y rutas | R12, R15, R16 | Un solo `../` por nivel hasta `Unidad 0 - Guias y Ejercicios/…`; sin PDF/PPTX embebidos; SVG solo en `Diagramas/`; capturas PNG de páginas; nada de `_texto/`, `Contenido Extra/` ni `Herramientas/` |
| Lectura visual | R14, R20 | Lectura híbrida: Pie de imagen numerado en capturas PNG; etiquetas `**Se lee así:**`, `**Por qué importa:**`, `**Ejemplo:**` en diagramas y visuales no intuitivos; al menos una etiqueta en capturas de deck |
| Tablas | R17 | Cabecera semántica, separador con alineación explícita (`:---`, `:---:`, `---:`), mínimo 2 columnas y 1 fila de datos, dentro de callout |
| Diagramas | R18, R25–R28 | Solo SVG embebido (nunca mermaid crudo); `.mmd` con cabecera `%%` línea por campo; generado con `mmdc_ligero.py`, nunca a mano; `.mmd` y `.svg` hermanos; verificados con `verifica_mmd.py`; SVG no obsoleto |
| Código y matemáticas | R19, R26, R32 | `M-CODIGO` activo para Arduino/C++ y pseudocódigo con `title` obligatorio; `M-MATEMATICAS` activo para LaTeX `$$ $$` y fórmulas de circuitos; sin gráficas matplotlib |
| Enlaces | R22, R33 | Enlaces tipados en `Conexiones` y `Seguir estudiando`; todo wikilink resuelto; enlaces externos en Markdown, sin URLs desnudas |
| Texto sano | R30, R31 | UTF-8 sin BOM, sin mojibake ni placeholders; sin HTML ni SVG inline (salvo `<!--SR:...-->`) |
| Cierre | R13 | `**Tags:**` al pie en raíz, separado del último callout por `---` y línea en blanco |

## 2 · Molduras locales de FESD (F1–F10)

### F1 · Esqueleto canónico de la materia (moldea R3)

Las **21 notas de clase** de `Teórico/Unidad N - …/…` comparten el esqueleto histórico de la materia; el molde completo de FESD v2 añade las canónicas del maestro `Definiciones Formales`, `Ejercicios Propuestos` y `Repaso SR`, y fija este orden:

```markdown
## 🎯 Introducción
## 📐 Definiciones Formales: <tema>
## <secciones temáticas: ⚡ … >
## 📝 Ejercicios Propuestos
## 📊 Resumen Visual
## ✅ Metas de Aprendizaje
## 🔁 Repaso SR (flashcards)
## 🔗 Conexiones
## 🔗 Seguir estudiando
## 📚 Referencias
```

- **10 secciones fijas + las temáticas variables** que hagan falta (una o varias).
- `Definiciones Formales` va **justo después** de `Introducción`; las temáticas van entre `Definiciones Formales` y `Ejercicios Propuestos`.
- `Repaso SR` va después de `Metas de Aprendizaje`; `Conexiones` y `Seguir estudiando` cierran el cuerpo; `Referencias` **cierra la nota**.
- Cada H2 lleva emoji visible y se separa de la siguiente H2 con `---` en raíz.
- La sección de ejercicios se titula exactamente `Ejercicios Propuestos`; las variantes históricas `Ejercicios Prácticos` / `Ejercicio Práctico` se renombran o se complementan hasta cumplir el nombre canónico.

### F2 · Perfiles que usa la materia (moldea R3)

| Perfil | Dónde aplica en FESD | H2 requeridas |
|---|---|---|
| `clase` | Las 21 notas `Teórico/Unidad N - …/NN - ….md` | Las 10 fijas de F1 + temáticas |
| `guia` | `Teórico/Unidad 1 - …/Ejercicios Recopilados - EYAG1037.md` | 0 obligatorias del maestro; conserva su esqueleto editorial de ejercicios, resumen y metas |
| `practica` | Las 6 `Practico/Practicas del Laboratorio/Práctica N — ….md` | Secciones históricas Seguridad · Materiales · Notas personales · Informe · Guía oficial · Metas de Aprendizaje (el maestro las clasifica como `indice` por ruta y no exige H2) |
| `referencia` | `Practico/Fundamentos del Laboratorio/Equipos del Laboratorio - FESD.md` | 0; todo H2 que exista lleva emoji |
| `indice` | Notas raíz (`Fundamentos de Electricidad y Sistemas Digitales.md`, `Índice de Contenido.md`, `Recursos Visuales.md`, `Bienvenida y Syllabus….md`) | 0; todo H2 que exista lleva emoji |

- `qa_formato_maestro.py` clasifica `clase` solo para las 21 notas teóricas numeradas; el resto se valida como `indice` o `guia`.
- `qa_formato_fesd.py` es el validador histórico de la materia: comprueba perfiles editoriales de práctica y referencia con el estándar previo; no sustituye al maestro.

### F3 · Módulos activos y lo que implican (moldea R32)

- **Activos:** `M-TEORIA` (definiciones, tablas, ejercicios, metas, flashcards), `M-MATEMATICAS` (fórmulas de circuitos en LaTeX `$$ $$` o `$…$`), `M-MERMAID` (diagramas `.mmd` → `.svg`), `M-CIRCUITOS` (circuitos, leyes de Ohm/Kirchhoff, tablas de verdad y simbología eléctrica) y `M-CODIGO` (Arduino/C++ y pseudocódigo).
- **Inactivos:** `M-PYTHON-IMG`, `M-DATOS-VISUALES`, `M-PROYECTOS`, `M-DOCUMENTACION`, `M-IDIOMAS`, `M-VOCABULARIO`, `M-ETICA-PENSAMIENTO`.
- Las definiciones, leyes y comparaciones van en **prosa y tablas Markdown** dentro de callouts, no en fences de código.
- Los snippets de Arduino/C++ llevan fence con `title` y `lang` coherentes (R19); las fórmulas eléctricas van en LaTeX, no como código.

### F4 · Lecturas visuales: Pie de imagen + etiquetas + fuente (moldea R14, R15 y R20)

Todo visual embebido en una nota de FESD (SVG o PNG) se lee dentro del mismo callout, inmediatamente después del embed:

1. **Pie de imagen numerado** (R20): lista `1. **Elemento o capa:** qué es` con tantos ítems como elementos clave tenga la figura o la captura. Es obligatorio en toda captura PNG.
2. **Etiquetas de lectura** (R14):
   - Visual **nuevo o no intuitivo** (diagrama de circuito, esquema, curva característica, mapa conceptual): los 3 párrafos `**Se lee así:**`, `**Por qué importa:**` y `**Ejemplo:**`.
   - Captura de **deck o PDF** dentro de callout de captura/🖼️ o 📖: `**Se lee así:**` + `**Fuente:**`. El Pie de imagen acompaña siempre que se revise la nota.
   - Callout 📖 de deck: al menos una etiqueta de lectura; excepción bibliográfica para "Fuentes Consultadas".
3. **Fuente con página** (R15): cada PNG de página cita `**Fuente:** SESIÓN 3, p. 12` o `Guía Práctica 1, pp. 2-4`. Nunca se embebe el PDF.

**Naming de capturas (excepción local a R15/R27):** las capturas PNG conservan el patrón histórico `fesd-<deck>-pNN[-<slug>].png` o el nombre descriptivo de la figura (`ChatGPT Image….png`, figuras de guía) porque existen archivos compartidos por varias notas; renombrarlas a `uX-YY-NN` obligaría a duplicar archivos. Los **diagramas SVG sí usan naming canónico** (F5).

### F5 · Naming y catálogo de diagramas de la materia (moldea R27 y R28)

Patrón canónico para diagramas:

```text
fesd-uX-YY-NN-<tipo>.mmd
fesd-uX-YY-NN-<tipo>.svg
```

- `fesd` = Fundamentos de Electricidad y Sistemas Digitales · `uX` = unidad · `YY` = **número de nota** (`01`, `02`, …) · `NN` = correlativo del diagrama según su orden de aparición en la nota (`01`, `02`, …).
- `YY` debe coincidir con el número de la nota y `uX` con la unidad; el validador reporta `R27-naming-nota` si no coinciden.
- Los diagramas de notas raíz o material general usan `fesd-u0-00-NN-<tipo>`; los de prácticas usan `fesd-u0-0N-NN-<tipo>` con `N` = número de práctica.
- La fuente `.mmd` lleva la cabecera obligatoria R18 (`version`, `author`, `date`, `description`, `generator`) con una línea `%%` por campo.
- Render y verificación: `mmdc_ligero.py` → `verifica_mmd.py` (R25, R28).

| Sufijo | Qué es | Mermaid |
|---|---|---|
| `-graph` | panorama, cadena de pasos o comparación | `flowchart` |
| `-flow` | algoritmo, procedimiento o decisión | `flowchart` |
| `-tree` | jerarquía o clasificación | `flowchart TD` |
| `-seq` | secuencia temporal | `sequenceDiagram` |
| `-state` | máquina de estados o transición de estados | `stateDiagram-v2` |
| `-mind` | mapa mental o resumen visual | `flowchart` / `mindmap` |
| `-truth` | tabla de verdad o lógica combinacional | `flowchart` |
| `-circuit` | esquema de circuito o red eléctrica | `flowchart` |

### F6 · Flashcards SR de la materia (moldea R11 y R21)

```markdown
## 🔁 Repaso SR (flashcards)

#flashcards/fesd-uN

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Pregunta?::Respuesta. <!--SR:!2027-02-15,1,250-->
```

- Directiva local: `#flashcards/fesd-uN` (`u1`…`u4`), fuera del callout.
- Cada tarjeta: `- Pregunta::Respuesta` dentro del callout `🧠` y con metadata SR `<!--SR:!YYYY-MM-DD,intervalo,facilidad-->`.
- Volumen sugerido: 6–10 tarjetas por nota de clase, centradas en leyes, unidades, fórmulas y criterios de análisis.

### F7 · Ejercicios y metas por nivel (moldea R8 y R10)

- **Ejercicios:** los `Ejercicios Propuestos` de cada nota agrupan problemas por nivel (`Nivel 1 — Básico`, `Nivel 2 — Intermedio`, `Nivel 3 — Avanzado` cuando aplique); cada ejercicio con su solución en callout anidado plegable `> > [!success]- ✅ Solución`.
- **Metas:** tres callouts `> [!note] 🎯 Nivel Básico`, `Nivel Intermedio` y `Nivel Avanzado` en `Metas de Aprendizaje`; cada meta es un checkbox `- [ ]` redactado en primera persona (`Explico…`, `Calculo…`, `Resuelvo…`).
- Los cuestionarios de sección (`📋 Nivel 1…`) no son Metas de Aprendizaje y no piden checkbox.

### F8 · Frontmatter de calidad y versionado (moldea R23 y R24)

Aunque el maestro los declara opcionales, en FESD se recomienda adoptarlos al revisar una nota:

```yaml
version: "1.2.0"
changelog:
  - v: "1.2.0"
    date: "2027-01-01"
    changes: "Qué cambió en esta versión."
quality:
  read_time_min: 18
  difficulty: 3
  completeness: 1.00
  prerequisites:
    - Álgebra y trigonometría básica
```

- `version` SemVer; `changelog` con `v`, `date` y `changes`; `quality` con `read_time_min` (minutos), `difficulty` (1–5), `completeness` (0.00–1.00) y `prerequisites` (lista).

### F9 · Referencias y enlaces (moldea R22 y R33)

- `## 📚 Referencias` es la última sección del cuerpo y va en callout `> [!quote] 📖 Fuentes`.
- Todos los wikilinks de `Conexiones` y `Seguir estudiando` llevan tipo: `[[destino|tipo:referencia|Alias]]`.
- `Conexiones` enlaza notas relacionadas de la materia (prerrequisitos, ampliaciones, casos de ejemplo); `Seguir estudiando` agrupa mapa de contenido, nota siguiente/anterior y syllabus.
- Tipos válidos (R22): `definición`, `ejemplo`, `ejercicio`, `referencia`, `prerequisito`, `ver_también`, `ampliación` (y sus variantes sin tilde).
- El material de clase (PDF de prácticas, guías, diapositivas) se **enlaza** con alias legible y emoji 📎 (R15); no se embebe.

### F10 · Prácticas de laboratorio y referencias de equipos

- Las 6 prácticas conservan su estructura histórica: `Seguridad`, `Materiales`, `Notas personales`, `Informe`, `Guía oficial`, `Metas de Aprendizaje`, más `Introducción` y procedimiento libre.
- `Equipos del Laboratorio - FESD.md` es nota de referencia de equipos y no exige H2 fijos, pero todo H2 que exista lleva emoji.
- Las prácticas enlazan la guía oficial en PDF con alias 📎 y pueden citar figuras del laboratorio; las figuras y capturas siguen F4 (Pie de imagen + etiquetas + fuente).

## 3 · Trazabilidad de las molduras

| Moldura | Regla del maestro que moldea | Verificación |
|---|---|---|
| F1 | R3 | `R3-seccion-falta`, `R3-sin-separador`, `R3-h2-emoji` |
| F2 | R3 | `perfil_nota` en `qa_formato_maestro.py` + `qa_formato_fesd.py` histórico |
| F3 | R19, R26, R32 | `R19-snippet-sin-title`, `R19-lang-incoherente`, `MOD-*` |
| F4 | R14, R15, R20 | `R14-embed-sin-explicacion`, `R14-deck-sin-explicacion`, `R20-falta`, `R20-formato` |
| F5 | R27, R28 | `R27-naming`, `R27-naming-nota`, `R18-campos-faltantes`, `R28-svg-obsoleto` |
| F6 | R11, R21 | `R11-sin-directiva`, `R21-sr-metadata` |
| F7 | R8, R10 | `R8-doble-gt-sin-callout`, revisión de checkboxes en Metas |
| F8 | R23, R24 | informativo (sin hallazgo) |
| F9 | R22, R33 | `R22-sin-tipo`, `R22-tipo-invalido`, `R33-wikilink-roto` |
| F10 | R3, R12, R15 | `qa_formato_fesd.py` histórico + R12/R33 del maestro |

## 4 · Receta de producción para una nota de FESD

1. **Esqueleto** de F1 con `---` entre H2 (R2, R3).
2. **Callouts** con título y línea `>` en blanco; contenido dentro de callouts (R4–R9).
3. **Definiciones y temáticas**: prosa, fórmulas LaTeX y tablas con alineación explícita (R17, F3).
4. **Diagramas**: `.mmd` con cabecera `%%` → `mmdc_ligero.py` → `verifica_mmd.py` → embed SVG + Pie de imagen + etiquetas de lectura (R14, R18, R20, R25–R28, F5).
5. **Capturas**: PNG a 140 DPI en `Archivos/<Tema>/` → embed + `**Fuente:** … p. N` + `**Se lee así:**` + Pie de imagen (R15, R20, F4).
6. **Ejercicios y metas** por nivel (R8, R10, F7).
7. **Repaso SR**: directiva `#flashcards/fesd-uN` + callout `🧠` con metadata (R11, R21, F6).
8. **Cierre**: `Conexiones` y `Seguir estudiando` tipados (R22), `Referencias` al final, `**Tags:**` al pie (R13, F9).
9. **Frontmatter** con `version`, `changelog` y `quality` (F8).
10. **Auditar** hasta 0 hallazgos con `qa_formato_maestro.py` y confirmar UTF-8 sin BOM (R30).

## 5 · Cómo se audita

```bash
# Nota 01 (referencia de la materia): debe dar 0 hallazgos incluso con --estricto
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" \
  --solo "Universidad/3er Semestre/Fundamentos de Electricidad y Sistemas Digitales/Teórico/Unidad 1 - Electricidad y Circuitos/01 - Conceptos Fundamentales de la Electricidad.md" \
  --detalle --estricto

# Materia completa (carga este contrato: módulos, perfil y código de cátedra)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --materia FESD --detalle

# Auditoría de esqueleto local histórico (apoyo de prácticas y perfiles propios)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_fesd.py"
```

- **Validador canónico:** `qa_formato_maestro.py` (R1–R33 + molduras que tienen verificación automática).
- `qa_formato_fesd.py` es el validador histórico de la materia: comprueba el estándar previo de 16 reglas heredadas de SBD y sigue en 0 hallazgos; no sustituye al maestro.
- Severidades: **H** (rompe lectura/publicación), **W** (desviación de formato), **I** (informativa). `--estricto` hace fallar también los W.

## 6 · Estado actual (2027-01-01)

> [!info] 🧭 Punto de partida de la migración a maestro v4
> La auditoría canónica de la materia (33 `.md`) reporta **1142 hallazgos**: **H = 313**, **W = 829**. El histograma principal es R8 `> >` suelto (313), R17 alineación (208), R22 enlaces sin tipo (180), R18 campos `.mmd` (112), R27 naming (112), R20 Pie de imagen (82), R3 secciones canónicas (61), R28 SVG obsoleto (27), R3 separadores (21), R33 enlaces rotos (11), R10 checkboxes (5), R7 callouts pegados (5), R5 tipo de callout inválido (4) y R19 fence sin `title` (1).

> [!warning] ⏳ Deuda heredada de la etapa anterior al maestro v4
> `qa_formato_fesd.py` (histórico) permanece en **0 hallazgos** en las 33 notas. La migración al maestro v4 se cierra por bloques: contrato → pase mecánico (R8, R17, R3 separadores, callouts contiguos) → assets (R18, R25–R28, naming) → lecturas y pies (R14, R20) → metadatos SR y enlaces tipados (R21, R22) → esqueleto canónico de las 21 notas de clase (F1: Definiciones, Ejercicios Propuestos, Repaso SR) → nota 01 como molde → validación final a 0.

## Nota de ubicación

Este contrato **no** vive en `3er Semestre/Fundamentos de Electricidad y Sistemas Digitales/`: es una herramienta de auditoría y el sitio no publica la carpeta `Mantenimiento/`. Vive en `Universidad/Herramientas/Mantenimiento/`, junto a `FORMATO-MAESTRO.md`, `qa_formato_maestro.py` y su hermano histórico `qa_formato_fesd.py`.
