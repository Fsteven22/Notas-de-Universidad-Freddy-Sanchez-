---
dg-publish: false
---

# 📐 FORMATO-MAESTRO — Contrato único de formato para todo el vault

> [!info] 📖 Fuente única de verdad
> **Contrato guía:** `FORMATO-SBD.md` (14 reglas, probado en 20 notas SBD con 0 hallazgos).
> **Nota guía:** `3er Semestre/Sistema de Bases de Datos/Unidad 1 - Modelos de Datos y ER/01 - Dato, información y modelos de datos.md` (372 líneas, 0 hallazgos, estructura canónica).
>
> Este contrato **no se usa directo**: cada materia tiene su `FORMATO-<MATERIA>.md` que **hereda** de este y declara qué módulos activa. El validador único `qa_formato_maestro.py` resuelve la herencia y audita.

---

## Arquitectura de herencia

```
FORMATO-MAESTRO.md (este archivo)
    │
    ├── M-TEORIA        → definiciones, tablas, analogías, ejercicios, metas, flashcards
    ├── M-CODIGO        → fences ```java/python/cpp```, snippets, imports, main()  [SOLO materias de código]
    ├── M-MATEMATICAS   → LaTeX $$...$$, matrices \begin{pmatrix}, vectores, fórmulas
    ├── M-MERMAID       → diagramas .mmd → .svg, naming uX-YY-NN-tipo, pipeline render
    ├── M-PYTHON-IMG    → capturas salida/terminal, naming, DPI, dónde viven
    ├── M-IDIOMAS       → glosas, vocabulario, flashcards bilingües
    ├── M-VOCABULARIO   → tablas vocabulario, flashcards SR, mindmaps, IPA
    ├── M-CIRCUITOS     → circuitikz, tablas verdad, simulaciones, Ley de Ohm
    ├── M-DATOS-VISUALES → árboles, grafos, animaciones paso a paso, Big-O
    ├── M-PROYECTOS     → C4, Scrum/Kanban, burndown, plantillas Agile
    ├── M-ETICA-PENSAMIENTO → falacias, decisión ética, habit trackers
    ├── M-DOCUMENTACION → ADR, OpenAPI, C4, README, plantillas docs
    │
    └── Perfiles: clase | guia | indice | examen | indice-unidad
```

**Contrato de materia** (`FORMATO-<MATERIA>.md`):
```markdown
extends: FORMATO-MAESTRO.md
modulos: [M-TEORIA, M-CODIGO, M-MERMAID]        # POO
modulos: [M-TEORIA, M-MATEMATICAS, M-MERMAID]   # Álgebra
modulos: [M-TEORIA, M-MERMAID]                  # CYSOC
modulos: [M-TEORIA, M-CODIGO, M-IDIOMAS]        # FundProg
modulos: [M-TEORIA, M-MERMAID, M-IDIOMAS]       # Inglés
perfil_default: clase
codigo_catedra: CCPG1005                         # obligatorio
flashcards_tag: poo                              # prefijo para #flashcards/poo-uN
```

---

## REGLAS TRANSVERSALES (R1–R24)

### R1 · Frontmatter
```yaml
---
dg-publish: true
tags: [<CODIGO_CATEDRA>, <moduloN>, <temas...>]
version: "2.0.0"                    # opcional (R24)
changelog: [...]                    # opcional (R24)
quality:                            # opcional (R23)
  read_time_min: 25
  difficulty: 3
  completeness: 0.95
  prerequisites: [...]
---
```
- `dg-publish: true` obligatorio (`qa_omitidas.py` lo detecta).
- `tags:` array con **código de cátedra** + slug módulo/unidad + temas libres.
- `version`, `changelog`, `quality` → **opcionales** (R23, R24).
- Sin frontmatter / sin `---` inicial → **H**.

**Especificidades por materia:**
| Materia | `codigo_catedra` | Ejemplo `tags:` |
|---|---|---|
| CYSOC | `CYSOC` | `[CYSOC, unidad1, historia, calculo, instrumentos]` |
| POO | `CCPG1044` | `[CCPG1044, unidad1, java, poo, introduccion]` |
| ÁLGEBRA | `MATG1049` | `[MATG1049, algebra-lineal, unidad1, sel]` |
| FundProg | `CCPG1001` | `[CCPG1001, modulo1, python, variables]` |
| Inglés | `IDIG1006` | `[IDIG1006, unit1, vocabulary, materials]` |

---

### R2 · Título H1 con emoji
`# 💾 Dato, Información y Modelos de Datos` — emoji visible + texto.
- Sin H1 → **H**. Sin emoji → **W**.

---

### R3 · Secciones H2 con emoji + separadas por `---`
**Perfiles de nota:**

| Perfil | Se aplica a | H2 requeridas |
|---|---|---|
| `clase` | `Unidad N - …/0X - …md`, `Módulo N - …/X.Y - …md` | Ver módulo **M-TEORIA** (8 H2 canónicas) |
| `guia` | `Unidad 0 - Guias y Ejercicios/Guías/…`, `Material de clase/…` | 0 (todo H2 con emoji) |
| `indice` | Raíz: `<Materia>.md`, `Índice de Contenido.md`, `Recursos Visuales.md`, `Bienvenida y Syllabus…` | 0 (todo H2 con emoji) |
| `examen` | `Unidad 0 - Guias y Ejercicios/Exámenes/…` | 0 (metadatos + 📎) |
| `indice-unidad` | `Unidad N - …/00 - Leeme Unidad 0.md` | 0 (taxonomía fija) |

**H2 canónicas (M-TEORIA activa):**
```markdown
## 🎯 Introducción
## 📋 Definiciones Formales
## 📝 Ejercicios Propuestos
## 🎯 Metas de Aprendizaje
## 📚 Referencias
## 🔁 Repaso SR (flashcards)
## 🔗 Conexiones
## 🔗 Seguir estudiando
```
- Secciones temáticas extra entre *Definiciones* y *Ejercicios*.
- Cada H2 abre con emoji → **W** si falta.
- Separador `---` entre H2 (línea sola, **sin `>`**).

**Especificidades por materia:**

| Materia | Perfil `clase` — H2 requeridas / Esqueleto |
|---|---|
| CYSOC | `Introducción` obligatoria + 7 temáticas = **8 H2 fijas** |
| POO | `Resumen Visual` (**1 obligatoria**); `Introducción` no exigida en 01 |
| ÁLGEBRA | **Sin esqueleto fijo**: cada nota elige secciones; solo emoji en H2 |
| FundProg | 8 H2 canónicas (igual SBD) |
| Inglés | 8 H2 canónicas + R15 mindmap/flowchart, R16 tablas vocab, R17 pronunciación |

---

### R4 · TODO el contenido dentro de callouts
**Regla base:** 0 líneas de prosa, tabla, lista, fórmula, embed, fence fuera de callouts.
- Prosa suelta top-level → **H**.
- Callout vacío → **H**.
- **Excepciones documentadas:**
  - 1 diagrama suelto en SBD L164 → **W**.
  - **ÁLGEBRA**: ~780 líneas prosa densa fuera de callouts por diseño del dueño → **W informativo** (`R4-prosa-top`). Lo que **sí es H** = embed suelto top-level.

> [!warning] ⚠️ **Adenda R4: Sin bloques de código en definiciones/matemáticas**
> - **Matrices, vectores, fórmulas, sistemas de ecuaciones** → **LaTeX `$$ $$`** (block) o `$...$` (inline). **NUNCA** fences ```` ``` ````.
> - **Definiciones matemáticas** (teoremas, propiedades, fórmulas) → **LaTeX en callout**, nunca en fence.
> - **Tablas de verdad, tablas Big-O, tablas de clasificación** → **Tabla markdown en callout** (R17), nunca en fence.
> - **Pseudocódigo/algoritmos** → **sí** en fence ```` ```python ``` ```` (solo si `M-CODIGO` activo).
> - **Código real** (Java, Python, SQL, etc.) → **sí** en fence (solo si `M-CODIGO` activo).

---

### R5 · Callout con título siempre
`> [!info] 💡 ¿Por Qué Modelar Antes de Guardar?` — tipo + emoji + texto.
- Tipos válidos: `note`, `tip`, `warning`, `info`, `success`, `question`, `example`, `quote`, `important`, `summary`, `danger`, `todo`.
- Sin título → **H**.

---

### R6 · Línea `>` en blanco tras header del callout
El callout arranca con una línea `>` sola.
- Excepción: callouts 📖 de deck/syllabus que arrancan con prosa directo.
- Falta blank `>` → **W**.

---

### R7 · Separadores internos dentro del callout
| Qué precede | Qué exige |
|---|---|
| Embed `> ![[...]]` | Línea `>` vacía antes (100% en nota guía) |
| Tabla `> \|...` | Línea `>` vacía antes |
| Párrafo nuevo | Línea `>` vacía entre medio |
| Items misma lista | Pegados (sin blank) |

**Colores parent/child callout (CSS):**
```css
/* .obsidian/snippets/callout-colors.css */
:root {
  --callout-bg: var(--background-secondary);
  --callout-nested-bg: color-mix(in srgb, var(--callout-bg) 85%, transparent);
}
/* Usar mismo `type` (note/tip/info) en parent y child para heredar color base */
```

---

### R8 · Callout anidado plegado (ejercicios / ejemplos)
```markdown
> [!example] 💪 Casos de Estudio
>
> > [!success]- ✅ Caso 1: Compatible Determinado
> >
> > $$ ... $$
> >
> > > [!success]- ✅ Caso 2: Incompatible
> > >
> > > $$ ... $$
```
- Prefijo `> >` en dos niveles.
- `> [!success]- ✅` = **colapsable** (Obsidian nativo, `-` + espacio).
- `> >` suelto fuera de anidado → **H**.

---

### R9 · Etiquetas en negrita (opcional)
`> **Ejemplos:**`, `> **Se lee así:**`, `> **Por qué importa:**`, `> **Ejemplo:**`, `> **Nota:**`.
- **Solo obligatoria donde haya cierre semántico real**: definición, ejemplo, lectura R14, tabla comparativa.
- En callouts de prosa narrativa pura, no obligatoria.

---

### R10 · Metas de Aprendizaje con checkboxes
Un callout por **nivel que la nota tenga** (la materia define sus niveles), contenido `- [ ]`.
```markdown
> [!note] 📋 Nivel Básico
>
> - [ ] Defino dato, información y modelo sin mirar.
```
- Solo dentro de sección `## 🎯 Metas de Aprendizaje`.
- La materia define sus niveles (SBD = Básico/Intermedio/Avanzado; FundProg = Módulo 1/2/3; Inglés = Unit 1/2/3; POO/Álgebra = no aplica).
- Checkbox mal formado → **W**.

---

### R11 · Flashcards SR dentro de sección Repaso
```markdown
#flashcards/<tag>-uN

> [!note] 🧠 Repasa con Spaced Repetition
> - **Hello**::/həˈloʊ/ — Hola (formal/neutral) — *Hello, how are you?* <!--SR:!2026-12-30,1,250-->
```
- Línea `#flashcards/<tag>-uN` **fuera** del callout (directiva plugin).
- Todas las `- Q::A` **dentro** del `> [!note] 🧠` (distribuir `>`).
- Flashcard suelta en cuerpo → rompe **R4**.
- Falta `- ` delante → **W**.
- Metadata SR: `<!--SR:!YYYY-MM-DD,intervalo_días,factor_facilidad-->`.

---

### R12 · Rutas de assets correctas y existentes
**Regla de oro:** `../Unidad 0 - Guias y Ejercicios/Diagramas/...` (un solo `../` por nivel).
- Todas las notas de una misma unidad a misma profundidad → **un solo `../`**.
- `../../` rompe resolución en Obsidian/Site.
- Archivo referenciado **debe existir** (`.svg` + `.mmd` al lado).
- **No se embeben PDF/PPTX/DOC/XLS de clase** (`R12-clase-embebida` → **H**). Se capturan como PNG en `Archivos/<Tema>/` y se citan con número de página.

---

### R13 · Tags al pie
`**Tags:** #TICG1018 #unidad1 #datos #modelos #bd` al final, en **raíz**, separado del último callout por `---` + línea en blanco (**sin `>`**).
- Tags pegados al último callout (sin `---` + blank) → **W** (`R13-tags-pegado`).
- Tags en frontmatter **y** al pie (ambos obligatorios).

---

### R14 · Todo lo visual se explica — **Híbrida**
> [!warning] 🚨 Un embed o bloque de deck **sin lectura propia** es una transcripción.

**Modo según tipo de visual:**

| Tipo de visual | Qué exige | Formato |
|---|---|---|
| **NUEVO / NO INTUITIVO** (modelo ER, arquitectura, flujo nuevo, diagrama conceptual) | 3 párrafos obligatorios | `**Se lee así:**` / `**Por qué importa:**` / `**Ejemplo:**` |
| **ESTÁNDAR / REPETIDO** (tabla comparativa, lista, caption simple, diagrama ya visto) | **Pie de imagen** (lista numerada) | `> ![[...]]` + `> **Pie de imagen:** 1=... 2=...` |
| **CALLOUT 📖 DE DECK** (láminas PDF del profe) | Al menos 1 etiqueta | `**Se lee así:**` *o* `**Por qué importa:**` |
| **FUENTES CONSULTADAS** 📖 | Nada | Excepción (bibliografía) |

**Etiquetas aceptadas:** `Se lee así` · `Por qué importa` · `Ejemplo(s)` · `Nota` · `Cómo se lee` · `Verificación` · `Analogía` · `Resumen` · `Para qué sirve` · `Qué notas` · `Pista` · `Resumen Visual` (POO) · `Caption`.

**Cómo se escribe una buena lectura (3 párrafos, solo NUEVO/NO INTUITIVO):**

| Etiqueta | Qué responde | Mínimo |
|---|---|---|
| `**Se lee así:**` | ¿Qué dice la imagen en su propia forma? | 2–4 frases |
| `**Por qué importa:**` | ¿Qué consecuencia tiene? ¿Qué error evita? | 1–3 frases |
| `**Ejemplo:**` | ¿Cómo se aplica a un caso propio ESPOL? | 1 frase con caso concreto |

**Criterio práctico:** Si al ver la imagen necesitas pensarla 10 seg → **NUEVO/NO INTUITIVO** (3 párrafos). Si es obvia al instante → **ESTÁNDAR** (Pie de imagen).

---

### R15 · Pie de imagen (antes "Caption") — **Obligatorio en ESTÁNDAR**
**Proceso exacto (capturas de deck):**
1. Profesor sube PDF/PPTX → vas a lámina concreta (p. 8).
2. Capturas **solo esa lámina** a **140 DPI** → PNG (1862×1027 px 16:9 / 1637×1158 px 4:3).
3. Guardas en `Archivos/<Tema>/` con naming: `<materia>-uX-YY-NN-slug.png`.
4. En la nota:
   ```markdown
   > ![[../Archivos/Historia/cysoc-u1-01-03-abaaco.png]]
   >
   > **Pie de imagen:** 1=SCK (clock)  2=MOSI (master out)  3=MISO (slave in)  4=CS (chip select)  5=Setup time $t_{su}$  6=Hold time $t_{h}$  7=Data valid window
   ```
5. Citas la fuente: `slides01, p. 8` / `Deck Ética, p. 14`.
6. Texto de la lámina extraído **por texto** del PDF (`extrae_texto_pdf.py`) o PPTX (`pptx_texto.py`). **No se leen las imágenes a ojo**.

**Regla de oro:** **Nunca** embeber el PDF. Nunca capturar toda la presentación. **Una lámina = un PNG = un Pie de imagen**.

**Formato Pie de imagen (obligatorio si PNG tiene overlay):**
```markdown
**Pie de imagen:** 1=SCK (clock)  2=MOSI (master out)  3=MISO (slave in)  4=CS (chip select)  5=Setup time $t_{su}$  6=Hold time $t_{h}$  7=Data valid window
```
- Lista numerada `1=... 2=... 3=...` (no texto corrido).
- Validador verifica: cada número tiene descripción no vacía.
- **Terminología unificada:** "Caption" → **"Pie de imagen"**.

**Especificidades por materia:**

| Materia | Carpeta `Archivos/` | Naming | Cita ejemplo |
|---|---|---|---|
| CYSOC | `Archivos/Historia/`, `Archivos/Internet/`, `Archivos/Propiedad-Intelectual/`, `Archivos/Privacidad/` | `cysoc-uX-YY-NN-slug.png` | `slides01, pp. 4-11` |
| POO | `Archivos/<tema>/` | `poo-<tema>-pNN.png` | `p. 8`; **R15 POO**: enlaces a PDF con alias legible obligatorio |
| ÁLGEBRA | `Archivos/` (vacía) | `algebra-uX-YY-NN-slug.png` | No aplica hoy (0 PNG) |
| Inglés | `Archivos/Inglés/` | `ingles-uX-YY-NN-slug.png` | `Unit 1, p. 4` |

---

### R16 · SVG = `.mmd` al lado (round-trip obligatorio)
- Cada SVG generado trae su fuente `.mmd` en misma carpeta (`Diagramas/`).
- **Re-renderizar** el `.mmd` con `mmdc_ligero.py` y comparar contra SVG original (texto visible + viewBox).
- Texto igual pero viewBox distinto → dirección/orden aristas mal detectado.
- Si falta `.mmd` → se reconstruye desde SVG (`svg2mmd.py`) y valida re-renderizando.
- **Nunca** se sobrescribe un `.mmd` que ya está en git.

**Pipeline:**
```bash
py -3.12 Herramientas/SVG-Pipeline/mmdc_ligero.py -i X.mmd -o X.svg -b white
$env:PUPPETEER_EXECUTABLE_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"
```

**Naming diagramas:** `uX-YY-NN-tipo.mmd` / `.svg`
- `uX` unidad · `YY` nota (01, 02…) · `NN` correlativo en la nota.
- `tipo` ∈ catálogo base + sufijos por materia.

**Catálogo sufijos base:**
| Sufijo | Qué es | Mermaid type |
|---|---|---|
| `-graph` | panorama / cadena pasos / comparación | `flowchart` |
| `-flow` | algoritmo / procedimiento con decisiones | `flowchart` |
| `-er` | esquema relacional | `erDiagram` |
| `-tree` | jerarquía | `flowchart TD` |
| `-seq` | secuencia temporal | `sequenceDiagram` |
| `-state` | máquina de estados | `stateDiagram-v2` |
| `-mind` | mapa mental | `mindmap` |
| `-class` | diagrama de clases | `classDiagram` |
| `-c4` | C4 model | `C4Context` / `C4Container` / `C4Component` / `C4Code` |
| `-circuit` | circuito eléctrico/lógico | `circuitikz` (vía SVG) |
| `-timing` | diagrama de temporización | `timingDiagram` |
| `-truth` | tabla de verdad | `flowchart` |
| `-fsm` | máquina de estados finitos | `stateDiagram-v2` |
| `-heap` / `-queue` / `-stack` / `-hash` | estructuras de datos | `graph` / `flowchart` |
| `-scrum` / `-kanban` / `-burndown` / `-storymap` / `-retro` | Agile | `flowchart` / `gantt` |
| `-ethics` / `-fallacy` / `-argument` / `-habit` / `-wellness` | Ética/Pensamiento | `mindmap` / `flowchart` / `graph` |
| `-readme` / `-adr` / `-api` / `-changelog` / `-deployment` | Documentación | `flowchart` / `sequenceDiagram` |

**Reglas mermaid que fallan sin avisar:**
- En `erDiagram`, etiquetas con `,` o `:` → comillas: `A ||--o{ B : "1:1"`.
- `<br/>` y emojis sí funcionan dentro de comillas.
- En `classDiagram`, herencia: `ClasePadre <|-- ClaseHija`.

---

### R17 · Tablas con cabecera semántica
**Qué valida:**
1. Primera fila = cabecera semántica (nombres descriptivos).
2. Segunda fila = separador con alineación explícita: `:---` (izq), `:---:` (centro), `---:` (der).
3. Mínimo 2 columnas, 2 filas de datos.

```markdown
| Operación | Mejor | Promedio | Peor | Espacio |
|:---|:---:|:---:|:---:|:---:|
| Búsqueda | $O(1)$ | $O(\log n)$ | $O(n)$ | $O(1)$ |
```

---

### R18 · Diagramas versionados — **Mermaid → Solo SVG en .md**
> [!warning] ⚠️ **Regla crítica: En .md SOLO embed SVG**
> - **En .md:** `> ![[../Archivos/Algebra/algebra-u1-01-01-clasificacion.svg]]`
> - **En .mmd:** Fuente con cabecera `%% ... %%` **FUERA** del bloque mermaid.
> - **Pipeline:** `mmdc_ligero.py` → `.svg` → commit ambos.
> - **En .md:** Solo embed SVG + **Pie de imagen** (lista numerada).

> [!warning] ⚠️ Fix mermaid: Cabecera `%% ... %%` va **FUERA** del bloque mermaid.

**Correcto (.mmd):**
```mermaid
%%
version: "1.2"
author: "juan.perez@espol.edu.ec"
date: "2026-12-30"
description: "Diagrama ER para sistema de matrícula"
tags: [er, matricula, u2]
%%
erDiagram
    ESTUDIANTE ||--o{ MATRICULA : "cursa"
```

**Error común ("No diagram type detected"):**
```mermaid
%% version: "1.2" ... %%   ← DENTRO del bloque = ERROR
erDiagram
    ...
```

**En .md (solo SVG + Pie de imagen):**
```markdown
> [!info] 📊 Diagrama — Clasificación S.E.L.
> > ![[../Archivos/Algebra/algebra-u1-01-01-clasificacion.svg]]
> >
> > **Pie de imagen:** 1=¿Tiene solución?  2=No → Incompatible  3=Sí → ¿r=r'=n?  4=Sí → Determinado  5=No → Indeterminado.
```

**Qué valida R18:**
- En .md: **solo embed SVG** (nunca mermaid crudo).
- En .mmd: cabecera `%% ... %%` **FUERA** del bloque mermaid.
- Campos obligatorios: `version` (semver), `author`, `date` (YYYY-MM-DD).

---

### R19 · Snippets con metadata
Solo si `M-CODIGO` activo.
```markdown
> [!example] 💻 Snippet — Inserción en BST (Python)
> ```python title="bst.py" line="10" highlight="4-7" lang="python"
> def insertar(raiz, clave):
>     if raiz is None:
>         return Nodo(clave)          # highlight
>     ...
> ```

**Campos:** `title`, `line`, `highlight`, `lang`. Validador verifica `title` no vacío; `highlight` parsea rangos `a-b` y números sueltos.

---

### R20 · Pie de imagen (unificado)
**Formato obligatorio si PNG tiene overlay:**
```markdown
**Pie de imagen:** 1=SCK (clock)  2=MOSI (master out)  3=MISO (slave in)  4=CS (chip select)  5=Setup time $t_{su}$  6=Hold time $t_{h}$  7=Data valid window
```
- Lista numerada `1=... 2=... 3=...` (no texto corrido).
- Validador verifica: cada número tiene descripción no vacía.
- **Terminología unificada:** "Caption" → **"Pie de imagen"**.

---

### R21 · Flashcards con metadata SR
Dentro del callout `🧠` (distribuir `>`):
```markdown
#flashcards/etica-u1

> [!note] 🧠 Repasa con Spaced Repetition
> - **Ad Hominem**::Atacar a la persona — *Ej: "Eres tonto..."* <!--SR:!2026-12-30,1,250-->
> - **Ley de Ohm**::$V = I \times R$ — $V$=Voltaje, $I$=Corriente, $R$=Resistencia <!--SR:!2026-12-30,3,270-->
```
- Formato metadata: `<!--SR:!YYYY-MM-DD,intervalo_días,factor_facilidad-->`.
- Validador verifica regex `^!\\d{4}-\\d{2}-\\d{2},\\d+,\\d+$`.
- Flashcards **dentro** del callout `🧠` (distribuir `>`).

---

### R22 · Enlaces internos tipados
```markdown
## 🔗 Conexiones
- [[07 - Rango de una Matriz|tipo:prerequisito|Rango de una Matriz — Criterio algebraico completo]]
- [[01 - Subespacios Vectoriales|tipo:ampliación|Subespacios Vectoriales — Dependencia lineal]]
```
**Tipos válidos:** `definición`, `ejemplo`, `ejercicio`, `referencia`, `prerequisito`, `ver_también`, `ampliación`.
- Validador verifica `tipo ∈ [prerequisito, ampliación, referencia, ejercicio, ver_también, definicion, ejemplo]`.
- Recomienda tipar en `## 🔗 Conexiones` y `## 🔗 Seguir estudiando`.

---

### R23 · Métricas de calidad por nota (opcional)
```yaml
quality:
  read_time_min: 15
  difficulty: 3
  completeness: 0.92
  prerequisites:
    - CCPG1044 (POO)
    - CCPG1046 (Electricidad)
```
- Severidad: **informativa** (no falla).

---

### R24 · Versionado de notas (opcional)
```yaml
version: "1.3.0"
changelog:
  - v: "1.3.0"
    date: "2026-12-30"
    changes: "Añadido diagrama C4 contenedor; actualizado ADR-003"
```
- Severidad: **informativa**.

---

## MÓDULOS DE CONTENIDO (se activan por `modulos: [...]`)

| Módulo | Qué activa | Materias típicas |
|---|---|---|
| `M-TEORIA` | Definiciones, analogías, ejercicios, metas, flashcards | Todas |
| `M-CODIGO` | Fences ```java/python/cpp```, snippets, imports, main() | **Solo POO, FundProg, DSW, Web** |
| `M-MATEMATICAS` | LaTeX `$$ $$`, matrices, vectores, fórmulas | Álgebra, Cálculo, Física, MatDis |
| `M-MERMAID` | Diagramas `.mmd` → `.svg`, naming, pipeline | SBD, POO, Álgebra, CYSOC, DSW, Física |
| `M-PYTHON-IMG` | Capturas terminal Python, naming, DPI | FundProg, DSW, Cálculo numérico |
| `M-IDIOMAS` | Glosas, vocabulario, flashcards bilingües | Inglés, Comunicación |
| `M-VOCABULARIO` | Tablas vocabulario, flashcards SR, mindmaps, IPA | Inglés MOOC, Técnico, Academic Writing, Comunicación |
| `M-CIRCUITOS` | Circuitikz, tablas verdad, simulaciones, Ley de Ohm | Electricidad, DSW (lógica digital), Algoritmos |
| `M-DATOS-VISUALES` | Árboles, grafos, animaciones paso a paso, Big-O | Estructuras Datos, Algoritmos, BD II, DSW, Gestión Proyectos |
| `M-PROYECTOS` | C4, Scrum/Kanban, burndown, plantillas Agile | Agile, DSW, Web, Comunicación Técnica |
| `M-ETICA-PENSAMIENTO` | Falacias, decisión ética, habit trackers | Ética, Pensamiento Crítico, Bienestar |
| `M-DOCUMENTACION` | ADR, OpenAPI, C4, README, plantillas docs | Comunicación Técnica, Academic Writing, Web, DSW |

---

## RECETA DE PRODUCCIÓN (orden canónico)
1. **Esqueleto** con H2 del perfil + `---` entre ellas (**sin `>`**).
2. **Callouts** con definiciones, analogías, ejemplos (R4, R5, R6, R9).
3. **Diagramas**: escribir `.mmd` → renderizar → embeber SVG → **Pie de imagen** (R14, R20).
4. **Capturas deck**: capturar página correcta → embeber PNG → **Pie de imagen** (R14, R20).
5. **Ejercicios** con solución plegada `> [!success]- ✅` (R8).
6. **Metas** con checkboxes (R10) + **Flashcards** dentro del callout `🧠` (R11, R21).
7. **`**Tags:**` al pie (**raíz, sin `>`**, separado por `---` + blank) (R13).
8. **Auditar** con `qa_formato_maestro.py --solo <nota> --modulos <MATERIA>` → **0 hallazgos**.

---

## CÓMO SE AUDITA
```bash
# Auditar una nota concreta
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --solo "2do Semestre/Programación orientada a objetos/Unidad 1 - Fundamentos de la POO/01 - Introducción al Paradigma Orientado a Objetos.md" --modulos POO

# Auditar materia completa
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --materia POO

# Calibrar contra nota guía SBD (debe dar 0 hallazgos)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --calibrar
```

**Severidades:** **H** (error duro: rompe lectura/sitio) y **W** (desviación formato).
- `--estricto` → falla también los W.
- `--estricto-pendientes` → falla los P (POO R14).
- `--fix-rutas` → repara embeds con profundidad incorrecta cuando la correcta existe.

**Complementarios (mismo directorio):**
- `scan_calidad.py` → embeds y callouts 📖 **sin lectura propia** (define trabajo R14).
- `scan_artefactos.py` → caracteres CJK, palabras en inglés, palabras pegadas al reescribir.

---

## ESTADO ACTUAL (30/12/2026)
> [!success] ✅ Base validada
> - Nota guía SBD 01: **0 hallazgos** (372 líneas, 268 embeds visuales + 37 callouts 📖 con lectura).
> - Validador núcleo estable.
> - 3 materias migradas a este patrón (POO, CYSOC, Álgebra 01) con **0 hallazgos**.
> - FundProg e Inglés I/II/III usan patrón heredado equivalente (validadores propios).
> - **Pendiente:** `qa_formato_maestro.py` unificado valide R1–R24 + 12 módulos.

---

¿Te parece bien esta versión final del MAESTRO? Si dices que sí, paso a crear `qa_formato_maestro.py` y regenerar Álgebra 01.