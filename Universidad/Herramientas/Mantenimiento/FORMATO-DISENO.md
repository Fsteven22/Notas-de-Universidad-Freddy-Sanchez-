---
dg-publish: false
---

# 📐 FORMATO-DISENO — Contrato de materia de Diseño de Software

> [!info] 📖 Contrato que hereda del maestro y lo moldea
> **Versión:** 2.0.0 (2027-01-01) · **Hereda de:** `FORMATO-MAESTRO.md` 4.0.0 (R1–R33, 12 módulos, 5 perfiles).
> **Código de cátedra:** CCPG1042 · **Perfil por defecto:** `clase` · **Módulos activos:** `M-TEORIA`, `M-CODIGO`, `M-MERMAID`.
> **Validador canónico:** `qa_formato_maestro.py --materia DISENO` (alias `--materia DSW`).
>
> Este archivo **no repite** las reglas R1–R33: las hereda del maestro y declara solo lo que Diseño de Software moldea para su propio contenido (**D1–D9**). Si una regla local y el maestro parecen chocar, manda el maestro. Este contrato vive en `Universidad/Herramientas/Mantenimiento/`, no dentro de la carpeta de la materia.

```yaml
extends: FORMATO-MAESTRO.md
modulos: [M-TEORIA, M-CODIGO, M-MERMAID]
perfil_default: clase
codigo_catedra: CCPG1042
flashcards_tag: diseno
```

## 1 · Qué hereda Diseño del maestro

| Bloque | Reglas heredadas | Qué significa en Diseño de Software |
|---|---|---|
| Frontmatter y título | R1, R2, R23, R24 | `dg-publish: true`, `tags` con `CCPG1042` + unidad + temas, un solo H1 con emoji; `version`, `changelog` y `quality` opcionales (se recomiendan, D8) |
| Secciones y jerarquía | R3, R29 | H2 con emoji y `---` en raíz; H1 → H2 → H3 sin saltos ni H5/H6; las 8 canónicas de M-TEORIA y el esqueleto local de D1 |
| Callouts | R4–R9 | Todo el cuerpo dentro de callouts; título obligatorio; línea `>` en blanco tras el header; separadores internos; anidado plegable `> > [!success]-`; etiquetas en negrita |
| Metas y repaso | R10, R11, R21 | Metas con checkboxes `- [ ]`; directiva `#flashcards/...` en raíz; tarjetas dentro del callout `🧠` con metadata SR obligatoria |
| Assets y rutas | R12, R15, R16 | Un solo `../Unidad 0 - Guias y Ejercicios/…`; sin PDF/PPTX embebidos; SVG solo en `Diagramas/`; capturas PNG de láminas; nada de `_texto/`, `Contenido Extra/` ni `Herramientas/` |
| Lectura visual | R14, R20 | Lectura híbrida: 3 etiquetas para visual no intuitivo, Pie de imagen numerado para estándar, al menos 1 etiqueta en callouts 📖 de deck; excepción para "Fuentes Consultadas" |
| Tablas | R17 | Cabecera semántica, separador con alineación explícita (`:---`, `:---:`, `---:`), mínimo 2 columnas y 1 fila de datos, dentro de callout |
| Diagramas | R18, R25–R28 | Solo SVG embebido (nunca mermaid crudo); `.mmd` con cabecera `%%` línea por campo; generado con `mmdc_ligero.py`, nunca a mano; `.mmd` y `.svg` hermanos; verificados con `verifica_mmd.py`; SVG no obsoleto |
| Código | R19, R32 | Activo por `M-CODIGO`: fences Java o pseudocódigo con `title` obligatorio y `lang` coherente; `line` y `highlight` opcionales |
| Enlaces | R22, R33 | Enlaces tipados en `Conexiones` y `Seguir estudiando`; todo wikilink resuelto; enlaces externos en Markdown, sin URLs desnudas |
| Texto sano | R30, R31 | UTF-8 sin BOM, sin mojibake ni placeholders; sin HTML ni SVG inline (salvo `<!--SR:...-->`) |
| Cierre | R13 | `**Tags:**` al pie en raíz, separado del último callout por `---` y línea en blanco |

## 2 · Molduras locales de Diseño (D1–D9)

### D1 · Esqueleto canónico de la materia (moldea R3)

Las 17 notas de clase comparten las 12 secciones históricas de la materia; el molde completo de Diseño v2 añade las canónicas del maestro `Definiciones Formales` y `Conexiones`, y fija este orden:

```markdown
## 🎯 Introducción
## 📐 Definiciones Formales: <tema>
## <secciones temáticas: 🧵 … >
## 🗺️ <pregunta> — Diagrama de Decisión
## ⚠️ Problemas Comunes y Soluciones
## 🎯 Mejores Prácticas
## 📝 Ejercicios Propuestos
## 📋 Resumen Ejecutivo
## ✅ Metas de Aprendizaje
## 📊 Resumen Visual
## 🚀 Próximos Pasos
## 🔁 Repaso SR (flashcards)
## 🔗 Conexiones
## 🔗 Seguir estudiando
## 📚 Referencias
```

- **14 secciones fijas + las temáticas variables** que hagan falta (una o varias). La **nota 01** es el primer ejemplar completo del molde; las otras 16 notas aún no tienen `Definiciones Formales` ni `Conexiones` y su adopción forma parte del backlog (32 hallazgos `R3-seccion-falta`).
- `Definiciones Formales` va **justo después** de `Introducción`. Las temáticas van entre `Definiciones Formales` y el `Diagrama de Decisión`.
- El `Diagrama de Decisión` puede titularse con pregunta propia (`## 🗺️ ¿Cuánto Diseño Necesito? — Diagrama de Decisión`), pero conserva el bloque `Diagrama de Decisión` en el título.
- `Próximos Pasos` va antes de `Repaso SR`; `Conexiones` va antes de `Seguir estudiando`; `Referencias` **cierra la nota** (después de `Seguir estudiando`).
- Cada H2 lleva emoji visible y se separa de la siguiente H2 con `---` en raíz.
- `qa_formato_maestro.py` exige las 8 canónicas del maestro y los separadores. El esqueleto completo de D1 es el molde editorial de la materia: `qa_formato_diseno.py` (apoyo histórico) aún verifica las 12 secciones del esqueleto previo y está pendiente de alinearse a las 14 fijas.

### D2 · Perfiles que usa la materia (moldea R3)

| Perfil | Dónde aplica en Diseño de Software | H2 requeridas |
|---|---|---|
| `clase` | Las 17 notas `Unidad N - …/0X - …md` | Las 14 fijas de D1 + temáticas |
| `guia` | `Unidad 0 - Guias y Ejercicios/Material de clase/…` y guías | 0; todo H2 que exista lleva emoji |
| `indice` | Notas raíz (`Diseño de Software.md`, `Índice de Contenido.md`, `Recursos Visuales.md`, `Bienvenida y Syllabus….md`) | 0; todo H2 que exista lleva emoji |

`examen` e `indice-unidad` son perfiles del maestro disponibles si la materia los necesita, pero Diseño aún no tiene notas de examen ni lector de unidad.

### D3 · Módulos activos y lo que implican (moldea R32)

- **Activos:** `M-TEORIA` (definiciones, tablas, ejercicios, metas, flashcards), `M-CODIGO` (snippets Java y pseudocódigo) y `M-MERMAID` (diagramas `.mmd` → `.svg`).
- **Inactivos:** `M-MATEMATICAS`, `M-PYTHON-IMG`, `M-DATOS-VISUALES`, `M-PROYECTOS`, `M-DOCUMENTACION`, `M-CIRCUITOS`, `M-IDIOMAS`, `M-VOCABULARIO`, `M-ETICA-PENSAMIENTO`.
- Los ejemplos de código son **Java** (lenguaje de la cátedra) o pseudocódigo; cada fence cumple R19:

```markdown
> ```java title="Sistema.java" lang="java"
> public class Sistema { … }
> ```
```

- No se embeben gráficas de funciones con matplotlib (R26) salvo que se active `M-PYTHON-IMG`; los diagramas van por Mermaid (D5).
- Las definiciones, principios y comparaciones van en **prosa y tablas Markdown** dentro de callouts, no en fences de código.

### D4 · Lecturas visuales: Pie de imagen + etiquetas + fuente (moldea R14, R15 y R20)

Todo visual embebido en una nota de Diseño (SVG o PNG) se lee dentro del mismo callout, inmediatamente después del embed:

1. **Pie de imagen numerado** (R20): lista `1. **Capa o elemento:** qué es` con tantos ítems como elementos clave tenga la lámina o el diagrama. Es obligatorio en todos los visuales de las notas nuevas y en los que se revisen.
2. **Etiquetas de lectura** (R14):
   - Visual **nuevo o no intuitivo** (diagrama de decisión, arquitectura, modelo, mapa mental): además del Pie de imagen, los 3 párrafos `**Se lee así:**`, `**Por qué importa:**` y `**Ejemplo:**`.
   - Captura de **deck** dentro de un callout de captura/🖼️ o 📖: `**Se lee así:**` + `**Fuente:**`. El Pie de imagen acompaña siempre que se revise la nota (así está en la nota 01).
   - Callout 📖 de deck: al menos una etiqueta de lectura; excepción bibliográfica para "Fuentes Consultadas".
3. **Fuente con página** (R15): cada PNG de deck cita `**Fuente:** deck 01b, p. 5` (o `pp. 4-13`). Nunca se embebe el PDF.

**Naming de capturas (excepción local a R15/R27):** las capturas PNG conservan `dsw-<deck>-p<NN>[-<slug>].png` (p. ej. `dsw-01b-p5.png`) porque hay **32 capturas compartidas** por varias notas; renombrarlas a `uX-YY-NN` obligaría a duplicar archivos. Los **diagramas** sí usan naming canónico (D5).

### D5 · Naming y catálogo de diagramas de la materia (moldea R27 y R28)

Patrón canónico para diagramas:

```text
dsw-uX-YY-NN-<tipo>.mmd
dsw-uX-YY-NN-<tipo>.svg
```

- `dsw` = Diseño de Software · `uX` = unidad · `YY` = **número de nota** (`01`, `02`, …) · `NN` = correlativo del diagrama según su orden de aparición en la nota (`01`, `02`, …).
- `YY` debe coincidir con el número de la nota y `uX` con la unidad; el validador reporta `R27-naming-nota` si no coinciden.
- Todos los diagramas de las 17 notas de clase ya están renombrados a este patrón (62 pares `.mmd`/`.svg`).

| Sufijo | Qué es | Mermaid |
|---|---|---|
| `-graph` | panorama, cadena de pasos o comparación | `flowchart` |
| `-flow` | algoritmo o procedimiento con decisiones | `flowchart` |
| `-class` | diagrama de clases UML | `classDiagram` |
| `-use` | diagrama de casos de uso | `flowchart` |
| `-seq` | diagrama de secuencia | `sequenceDiagram` |
| `-mind` | mapa mental o resumen visual | `mindmap` |

- La fuente `.mmd` lleva la cabecera obligatoria R18 (`version`, `author`, `date`, `description`, `generator`) con una línea `%%` por campo.
- Render y verificación: `mmdc_ligero.py` → `verifica_mmd.py` (R25, R28).
- El mapa del syllabus de la portada se regularizó como `dsw-u0-00-01-graph` (unidad 0, sin nota de clase asociada); sus referencias viven en `Bienvenida y Syllabus Diseño de Software.md` y `Índice de Contenido.md`.

### D6 · Flashcards SR de la materia (moldea R11 y R21)

```markdown
## 🔁 Repaso SR (flashcards)

#flashcards/diseno-uN

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Pregunta?::Respuesta. <!--SR:!2027-02-15,1,250-->
```

- Directiva local: `#flashcards/diseno-uN` (`u1`…`u5`), fuera del callout.
- Cada tarjeta: `- Pregunta::Respuesta` dentro del callout `🧠` y con metadata SR `<!--SR:!YYYY-MM-DD,intervalo,facilidad-->`.
- Volumen sugerido: 8–12 tarjetas por nota de clase (la nota 01 tiene 11).

### D7 · Ejercicios y metas por nivel (moldea R8 y R10)

- **Ejercicios:** tres callouts `> [!example] 📋 Nivel 1 — Básico`, `Nivel 2 — Intermedio` y `Nivel 3 — Avanzado`; cada ejercicio con su solución en callout anidado plegable `> > [!success]- ✅ Solución`.
- **Metas:** tres callouts `> [!note] 🎯 Nivel Básico`, `Nivel Intermedio` y `Nivel Avanzado`; cada meta es un checkbox `- [ ]` redactado en primera persona (`Distingo…`, `Explico…`).

### D8 · Frontmatter de calidad y versionado (moldea R23 y R24)

Aunque el maestro los declara opcionales, en Diseño se recomienda adoptarlos al revisar una nota:

```yaml
version: "1.2.0"
changelog:
  - v: "1.2.0"
    date: "2027-01-01"
    changes: "Qué cambió en esta versión."
quality:
  read_time_min: 18
  difficulty: 2
  completeness: 1.00
  prerequisites:
    - Programación orientada a objetos básica
```

- `version` SemVer; `changelog` con `v`, `date` y `changes`; `quality` con `read_time_min` (minutos), `difficulty` (1–5), `completeness` (0.00–1.00) y `prerequisites` (lista).
- La nota 01 es la referencia de este bloque (v1.2.0).

### D9 · Referencias y enlaces (moldea R22 y R33)

- `## 📚 Referencias` es la última sección del cuerpo y va en callout `> [!quote] 📖 Fuentes`.
- Todos los wikilinks de `Conexiones` y `Seguir estudiando` llevan tipo: `[[destino|tipo:referencia|Alias]]`.
- `Conexiones` enlaza notas relacionadas de la materia (prerrequisitos, ampliaciones, casos de ejemplo); `Seguir estudiando` agrupa mapa de contenido, nota siguiente/anterior y syllabus.
- Tipos válidos (R22): `definición`, `ejemplo`, `ejercicio`, `referencia`, `prerequisito`, `ver_también`, `ampliación` (y sus variantes sin tilde).

## 3 · Trazabilidad de las molduras

| Moldura | Regla del maestro que moldea | Verificación |
|---|---|---|
| D1 | R3 | `R3-seccion-falta`, `R3-sin-separador`, `R3-h2-emoji` + `qa_formato_diseno.py` |
| D2 | R3 | `perfil_nota` en `qa_formato_maestro.py` |
| D3 | R19, R32 | `R19-snippet-sin-title`, `R19-lang-incoherente`, `MOD-CODIGO` |
| D4 | R14, R15, R20 | `R14-embed-sin-explicacion`, `R14-deck-sin-explicacion`, `R20-formato`, `R20-falta`, `R15-sin-cita-pagina` |
| D5 | R27, R28 | `R27-naming`, `R27-naming-nota`, `R18-campos-faltantes`, `R28-svg-obsoleto` |
| D6 | R11, R21 | `R11-sin-directiva`, `R21-sr-metadata` |
| D7 | R8, R10 | `bloques_callout`, revision de checkboxes |
| D8 | R23, R24 | informativo (sin hallazgo) |
| D9 | R22, R33 | `R22-sin-tipo`, `R22-tipo-invalido`, `R33-wikilink-roto` |

## 4 · Receta de producción para una nota de Diseño

1. **Esqueleto** de D1 con `---` entre H2 (R2, R3).
2. **Callouts** con título y línea `>` en blanco; contenido dentro de callouts (R4–R9).
3. **Definiciones y temáticas**: prosa y tablas con alineación explícita (R17); ejemplos en fence Java con `title` (R19).
4. **Diagramas**: `.mmd` con cabecera `%%` → `mmdc_ligero.py` → `verifica_mmd.py` → embed SVG + Pie de imagen + etiquetas de lectura (R14, R18, R20, R25–R28, D5).
5. **Capturas**: PNG a 140 DPI en `Archivos/<Tema>/` → embed + `**Fuente:** deck …, p. N` + `**Se lee así:**` + Pie de imagen (R15, R20, D4).
6. **Ejercicios y metas** por nivel (R8, R10, D7).
7. **Repaso SR**: directiva `#flashcards/diseno-uN` + callout `🧠` con metadata (R11, R21, D6).
8. **Cierre**: `Conexiones` y `Seguir estudiando` tipados (R22), `Referencias` al final, `**Tags:**` al pie (R13, D9).
9. **Frontmatter** con `version`, `changelog` y `quality` (D8).
10. **Auditar** hasta 0 hallazgos con `qa_formato_maestro.py` y confirmar UTF-8 sin BOM (R30).

## 5 · Cómo se audita

```bash
# Nota 01 (referencia de la materia): debe dar 0 hallazgos incluso con --estricto
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" \
  --solo "Universidad/3er Semestre/Diseño de Software/Unidad 1 - Introducción al diseño/01 - Naturaleza del software y el diseño.md" \
  --detalle --estricto

# Materia completa (carga este contrato: módulos, perfil y código de cátedra)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --materia DISENO --detalle

# Auditoría de esqueleto local de Diseño (apoyo histórico)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_diseno.py" --solo "3er Semestre/Diseño de Software"
```

- **Validador canónico:** `qa_formato_maestro.py` (R1–R33 + molduras que tienen verificación automática).
- `qa_formato_diseno.py` es el validador histórico de la materia: comprueba el esqueleto previo de 12 secciones, rutas y lecturas básicas; no sustituye al maestro ni verifica todavía las 14 secciones fijas de D1.
- Severidades: **H** (rompe lectura/publicación), **W** (desviación de formato), **I** (informativa). `--estricto` hace fallar también los W.

## 6 · Estado actual (2027-01-01)

> [!success] ✅ Nota 01 como molde
> La nota 01 (`01 - Naturaleza del software y el diseño.md`) está al día con este contrato: **0 hallazgos** con `qa_formato_maestro.py --estricto`. Incluye frontmatter de calidad y versionado, 9 tablas alineadas, Pie de imagen numerado en sus 7 visuales, etiquetas de lectura en los 7, fuente con página en sus 2 capturas, metadata en sus 2 fences Java, enlaces tipados, 11 tarjetas SR y diagramas renombrados a `dsw-u1-01-*`.

> [!warning] ⏳ Deuda de las demás notas de Diseño
> La auditoría de la materia (24 `.md`) reporta **435 hallazgos** heredados de la etapa anterior al maestro v4, tras aplicar el pase mecánico a las 17 notas de clase y a las notas raíz (callouts contiguos separados, tablas con alineación explícita y `---` entre H2). Quedan: metadata SR (92), capturas sin Pie de imagen (79), cabeceras `.mmd` pendientes (59), enlaces sin tipo (59), SVG obsoletos (56), fences sin `title` (49), secciones canónicas faltantes (32), un par de tablas de una columna sin arreglo mecánico (4), placeholders (3) y el naming del mapa del syllabus (2). Se cierra por bloques: assets → lecturas → metadatos → esqueleto.

## Nota de ubicación

Este contrato **no** vive en `3er Semestre/Diseño de Software/`: es una herramienta de auditoría y el sitio no la publica. Vive en `Universidad/Herramientas/Mantenimiento/`, junto a `FORMATO-MAESTRO.md`, `qa_formato_maestro.py` y su hermano histórico `qa_formato_diseno.py`.
