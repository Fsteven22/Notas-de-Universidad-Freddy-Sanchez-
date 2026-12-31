---
dg-publish: false
---

# 📐 FORMATO-MAESTRO — Contrato universal de formato para todo el vault

> [!info] 📖 Fuente única de verdad
> **Versión:** 4.0.0 (2027-02-15) · **33 reglas (R1–R33)** · **12 módulos** · **5 perfiles**.
> **Contrato guía histórico:** `FORMATO-SBD.md` (adaptado al esquema de herencia).
> **Nota guía histórica:** `3er Semestre/Sistema de Bases de Datos/Unidad 1 - Modelos de Datos y ER/01 - Dato, información y modelos de datos.md`.
> **Nota de ejemplo completa:** `Universidad/Herramientas/Mantenimiento/Ejemplo-Maestro/Unidad 1 - Ejemplo Maestro/01 - Sistemas de Ecuaciones Lineales 2x2.md` (0 hallazgos con el validador).
>
> Este contrato **no se aplica directo**: cada materia tiene su `FORMATO-<MATERIA>.md`, que **hereda** de este y declara qué módulos activa. El validador único `qa_formato_maestro.py` resuelve la herencia y audita nota por nota.

---

## Arquitectura de herencia

```text
FORMATO-MAESTRO.md (este archivo, R1–R33)
    │
    ├── M-TEORIA             → definiciones, tablas, analogías, ejercicios, metas, flashcards
    ├── M-CODIGO             → fences java/python/cpp, snippets, imports, main()
    ├── M-MATEMATICAS        → LaTeX $$...$$, matrices, vectores, fórmulas
    ├── M-MERMAID            → diagramas .mmd → .svg, naming, pipeline mmdc_ligero.py
    ├── M-PYTHON-IMG         → gráficas de funciones (matplotlib) y capturas de terminal
    ├── M-IDIOMAS            → glosas, vocabulario, flashcards bilingües
    ├── M-VOCABULARIO        → tablas de vocabulario, flashcards SR, mindmaps, IPA
    ├── M-CIRCUITOS          → circuitos, tablas de verdad, simulaciones, Ley de Ohm
    ├── M-DATOS-VISUALES     → árboles, grafos, animaciones paso a paso, Big-O
    ├── M-PROYECTOS          → C4, Scrum/Kanban, burndown, plantillas Agile
    ├── M-ETICA-PENSAMIENTO  → falacias, decisión ética, habit trackers
    ├── M-DOCUMENTACION      → ADR, OpenAPI, C4, README, plantillas de documentación
    │
    └── Perfiles: clase | guia | indice | examen | indice-unidad
```

**Contrato de materia** (`FORMATO-<MATERIA>.md`) — bloque YAML de herencia:

```yaml
extends: FORMATO-MAESTRO.md
modulos: [M-TEORIA, M-CODIGO, M-MERMAID]
perfil_default: clase
codigo_catedra: CCPG1044
flashcards_tag: poo
```

---

## REGLAS TRANSVERSALES (R1–R33)

### R1 · Frontmatter
Toda nota de materia abre con frontmatter YAML delimitado por `---`.

```yaml
---
dg-publish: true
tags: [<CODIGO_CATEDRA>, <moduloN>, <temas...>]
version: "1.0.0"                    # opcional (R24)
changelog: [...]                    # opcional (R24)
quality:                            # opcional (R23)
  read_time_min: 15
  difficulty: 2
  completeness: 1.00
  prerequisites: [...]
---
```

- `dg-publish: true` obligatorio; `tags:` obligatorio con **código de cátedra** + slug de módulo/unidad + temas.
- `version`, `changelog` y `quality` son opcionales; si aparecen, deben cumplir R23/R24.
- Sin frontmatter o sin `---` inicial → **H**.

### R2 · Título H1 con emoji
`# 📐 Sistemas de Ecuaciones Lineales 2×2` — un solo H1, con emoji visible y texto.
- Sin H1 o con más de un H1 → **H**. H1 sin emoji → **W**.

### R3 · Secciones H2 con emoji + separador `---`
| Perfil | Se aplica a | H2 requeridas |
|---|---|---|
| `clase` | `Unidad N - …/0X - …md`, `Módulo N - …/X.Y - …md` | Las 8 canónicas de M-TEORIA (o las que declare la materia) |
| `guia` | `Unidad 0 - Guias y Ejercicios/Guías/…`, `Material de clase/…` | 0; todo H2 con emoji |
| `indice` | Raíz de materia: `<Materia>.md`, `Índice de Contenido.md`, `Recursos Visuales.md`, `Bienvenida y Syllabus…` | 0; todo H2 con emoji |
| `examen` | `Unidad 0 - Guias y Ejercicios/Exámenes/…` | 0; metadatos + enlaces 📎 |
| `indice-unidad` | `Unidad N - …/00 - Leeme Unidad 0.md` | 0; taxonomía fija de la materia |

**H2 canónicas (M-TEORIA activa, perfil `clase`):**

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

- Secciones temáticas extra van entre *Definiciones Formales* y *Ejercicios Propuestos*.
- Cada H2 lleva emoji visible y se separa de la siguiente H2 con `---` en raíz (sin `>`).
- H2 sin emoji o falta **W**; falta de `---` entre H2 **W**.

### R4 · Todo el contenido dentro de callouts
**Regla base:** en el cuerpo de la nota, solo pueden quedar en raíz: frontmatter, H1/H2/H3, separadores `---`, la directiva `#flashcards/<tag>` y la línea final `**Tags:**`. Todo lo demás (prosa, listas, tablas, fórmulas, código, embeds) va **dentro de callouts**.

- Prosa, lista, tabla, fórmula o fence en raíz → **H**.
- Embed suelto en raíz → **H**.
- Callout vacío → **H**.

> [!warning] ⚠️ **Adenda R4: Sin bloques de código en definiciones ni matemáticas**
> - Matrices, vectores, fórmulas, sistemas de ecuaciones → **LaTeX `$$...$$`** (bloque) o `$...$` (inline), nunca fences ```` ``` ````.
> - Definiciones matemáticas (teoremas, propiedades, fórmulas) → **LaTeX dentro de callout**, nunca en fence.
> - Tablas de verdad, tablas Big-O, tablas de clasificación → **tabla Markdown dentro de callout** (R17), nunca en fence.
> - Código real (Java, Python, SQL, etc.) y pseudocódigo → **solo en fence** y **solo si `M-CODIGO` está activo** (R19, R32).

### R5 · Callout con título siempre
`> [!info] 💡 ¿Por qué estudiar un sistema 2×2?` — tipo + emoji + texto descriptivo.
- Tipos válidos: `note`, `tip`, `warning`, `info`, `success`, `question`, `example`, `quote`, `important`, `summary`, `danger`, `todo`.
- Sin título (o título de menos de 3 caracteres tras quitar emojis) → **H**.

### R6 · Línea `>` en blanco tras el header del callout
El header del callout se sigue de una línea `>` sola (en su mismo nivel de anidación).
- Ejemplo: `> [!note] Título`, luego `>` vacío, luego contenido.
- Excepción: callouts 📖 de deck/syllabus que arrancan con prosa directa.
- Falta la línea `>` en blanco → **W**.

### R7 · Separadores internos y anidamiento del callout
| Qué aparece | Qué exige |
|---|---|
| Embed `> ![[...]]` | Línea `>` vacía antes |
| Tabla `> \|...` | Línea `>` vacía antes |
| Párrafo nuevo | Línea `>` vacía entre párrafos |
| Ítems de la misma lista | Pegados (sin línea vacía) |

- Los callouts anidados usan `> >` (y `> > >` al tercer nivel), con su propio header `[!tipo]` (R8).
- Línea `>` en blanco faltante antes de tabla/embed → **W**.
- Colores parent/child: usar el mismo `type` en padre e hijo para heredar la paleta base definida en `.obsidian/snippets/callout-colors.css`.

### R8 · Callout anidado plegable (ejercicios / ejemplos)
```markdown
> [!example] 💪 Ejercicios resueltos
>
> > [!success]- ✅ Caso 1: Compatible determinado
> >
> > Contenido del caso 1.
```

- Prefijo `> >` en dos niveles con su propio `[!success]-`.
- `-` pegado al tipo = plegado inicial (colapsable); `+` o nada = abierto.
- `> >` suelto fuera de un callout anidado → **H**.

### R9 · Etiquetas en negrita en cierres semánticos (opcional)
Etiquetas como `**Ejemplos:**`, `**Se lee así:**`, `**Por qué importa:**`, `**Nota:**`, `**Verificación:**`, `**Analogía:**`.
- Obligatoria donde hay cierre semántico real: definición, ejemplo, lectura de un visual nuevo, tabla comparativa.
- En prosa narrativa pura no es obligatoria.

### R10 · Metas de Aprendizaje con checkboxes
Dentro de `## 🎯 Metas de Aprendizaje`, un callout por nivel y cada ítem con checkbox `- [ ]`.

```markdown
> [!note] 📋 Nivel Básico
>
> - [ ] Defino sistema de ecuaciones lineales 2×2 sin mirar la nota.
```

- Los niveles los define la materia (Básico/Intermedio/Avanzado, Módulo 1/2/3, Unit 1/2/3; si la materia no define niveles, un solo callout).
- Contenido de metas sin `- [ ]` → **W**.

### R11 · Flashcards SR dentro de la sección Repaso
La directiva `#flashcards/<tag>-uN` va en raíz, **fuera** del callout, dentro de `## 🔁 Repaso SR (flashcards)`. Las tarjetas van dentro del callout `🧠`.

```markdown
## 🔁 Repaso SR (flashcards)

#flashcards/algebra-u1

> [!note] 🧠 Repasa con Spaced Repetition
>
> - **Sistema incompatible**::No tiene solución; rectas paralelas. <!--SR:!2027-02-15,1,250-->
```

- Directiva `#flashcards/...` ausente cuando hay tarjetas → **W**.
- Tarjeta `- Pregunta::Respuesta` sin `- ` delante → **W**.
- Tarjeta fuera del callout `🧠` → rompe R4 (**H**).

### R12 · Rutas de assets correctas y existentes
**Regla de oro:** un `../` por cada nivel de profundidad entre la nota y la raíz de la materia.

| Nota | Prefijo |
|---|---|
| `<Materia>/Índice de Contenido.md` (0 niveles) | `Unidad 0 - Guias y Ejercicios/…` |
| `<Materia>/Unidad 1 - Tema/01 - …md` (1 nivel) | `../Unidad 0 - Guias y Ejercicios/…` |
| `<Materia>/Unidad 1 - Tema/I - Subtema/01 - …md` (2 niveles) | `../../Unidad 0 - Guias y Ejercicios/…` |

- El asset referenciado (`.svg`, `.png`, `.mmd`) **debe existir** y la ruta debe resolver desde la nota.
- Los assets de diagramas viven en `Unidad 0 - Guias y Ejercicios/Diagramas/` (o `Diagramas/` de la materia).
- **No se embeben PDF/PPTX/DOC/XLS de clase** (`R12-clase-embebida` → **H**); se citan por página (R15) o se capturan como PNG.
- Ruta con profundidad incorrecta → **W** si la ruta corta existe; embed roto → **H**.

### R13 · Tags al pie
`**Tags:** #MATG1049 #algebra-lineal #unidad1 #sel` al final de la nota, en **raíz**, separado del último callout por `---` + línea en blanco, **sin `>`**.
- Faltan los tags al pie → **W**.
- `**Tags:**` pegado a la última línea del callout → **W** (`R13-tags-pegado`).
- Los tags existen **en frontmatter y al pie** (ambos obligatorios).

### R14 · Todo lo visual se explica — lectura híbrida
> [!warning] 🚨 Un embed o bloque de deck **sin lectura propia** es una transcripción.

| Tipo de visual | Qué exige | Formato |
|---|---|---|
| **NUEVO / NO INTUITIVO** (modelo ER, arquitectura, flujo nuevo, diagrama conceptual) | Lectura en 3 párrafos: `**Se lee así:**`, `**Por qué importa:**`, `**Ejemplo:**` | 3 etiquetas en negrita |
| **ESTÁNDAR / REPETIDO** (tabla comparativa, lista, diagrama ya visto) | **Pie de imagen** | Lista numerada (R20) |
| **CALLOUT 📖 DE DECK** (láminas del profesor) | Al menos 1 etiqueta de lectura | `**Se lee así:**` o `**Por qué importa:**` |
| **FUENTES CONSULTADAS** 📖 | Nada | Excepción bibliográfica |

**Criterio práctico:** si al ver la imagen necesitas pensarla 10 s → NUEVO/NO INTUITIVO (3 párrafos). Si es obvia al instante → ESTÁNDAR (Pie de imagen).
- Visual sin ninguna lectura → **W**.

### R15 · Captura y cita de material de clase (PDF/PPTX → PNG)
Proceso exacto para material de clase:
1. Abrir el PDF/PPTX del profesor en la lámina concreta.
2. Capturar **solo esa lámina** a **140 DPI** (16:9 ≈ 1862×1027 px; 4:3 ≈ 1637×1158 px).
3. Guardar en `Unidad 0 - Guias y Ejercicios/Archivos/<Tema>/` con naming `<materia>-uX-YY-NN-slug.png`.
4. Embeber el PNG dentro de un callout y añadir **Pie de imagen** (R20).
5. Citar la fuente con página: `slides01, p. 8` / `Deck Ética, p. 14`.
6. Extraer el texto de la lámina con herramienta (`extrae_texto_pdf.py`, `pptx_texto.py`); no transcribir a ojo.
- **Nunca** embeber el PDF/PPTX. **Una lámina = un PNG = un Pie de imagen.**
- Captura de clase sin cita de página → **W**.

### R16 · SVG ↔ `.mmd` al lado (fuente homologada)
- Cada SVG de diagrama tiene su fuente `.mmd` hermana en la misma carpeta (`X.svg` ↔ `X.mmd`).
- La fuente `.mmd` es la que se edita; el `.svg` es un artefacto generado y reproducible.
- El `.mmd` se versiona en git junto con el `.svg`; nunca se sobrescribe una fuente existente sin justificar el cambio.
- SVG de diagrama sin `.mmd` → **H** si no es gráfica de funciones (R26). El round-trip se verifica con `verifica_mmd.py` (R28).

### R17 · Tablas con cabecera semántica
1. Primera fila = cabecera semántica (nombres descriptivos, no vacíos).
2. Segunda fila = separador con alineación explícita por columna: `:---` (izquierda), `:---:` (centro), `---:` (derecha).
3. Mínimo 2 columnas y 2 filas de datos; la tabla vive dentro de un callout (R4).

```markdown
| Operación | Mejor | Promedio | Peor | Espacio |
|:---|:---:|:---:|:---:|:---:|
| Búsqueda | $O(1)$ | $O(\log n)$ | $O(n)$ | $O(1)$ |
```

- Separador sin alineación explícita o tabla fuera de callout → **W/H** según R4/R17.

### R18 · Diagramas versionados — solo SVG en `.md`
> [!warning] ⚠️ **Regla crítica**
> - En `.md`: **solo embed SVG** (nunca un bloque ```` ```mermaid ```` en la nota).
> - En `.mmd`: la cabecera de metadatos va arriba, **una línea `%%` por campo**, fuera de cualquier bloque o fence.
> - Pipeline: `.mmd` → `mmdc_ligero.py` → `.svg`; se versionan ambos.
> - En `.md`: embed SVG + lectura/Pie de imagen (R14, R20).

**Correcto (`.mmd`):**

```text
%% version: "1.0.0"
%% author: "steven.sanchez@espol.edu.ec"
%% date: "2027-02-15"
%% description: "Clasificación de sistemas 2×2"
%% generator: "mmdc_ligero.py"
%% tags: [flowchart, algebra-lineal, u1]
flowchart TD
    A["Sistema 2×2"] --> B{"¿Tiene solución?"}
```

**Error común:** un bloque `%% ... %%` con líneas `version:` sin prefijo `%%` rompe el parser (`UnknownDiagramError: No diagram type detected`). Cada línea de metadatos debe empezar con `%%`.

**Cabecera obligatoria del `.mmd`:** `version` (semver), `author`, `date` (YYYY-MM-DD), `description`, `generator` (`mmdc_ligero.py`).
- `.md` con mermaid crudo → **H**. Cabecera dentro de fence o con bloques sin `%%` por línea → **H/W**.

### R19 · Snippets con metadata (solo `M-CODIGO`)
Los bloques de código solo existen en materias con `M-CODIGO` activo. Cada snippet lleva fence con metadata:

```markdown
> [!example] 💻 Snippet — Inserción en BST (Python)
>
> ```python title="bst.py" line="10" highlight="4-7" lang="python"
> def insertar(raiz, clave):
>     ...
> ```
```

- Campos: `title` (obligatorio, no vacío), `line` (opcional), `highlight` (rangos `a-b` o números sueltos), `lang` (coherente con el fence).
- Fence de código en materia sin `M-CODIGO` → **W/H** (R32).

### R20 · Pie de imagen unificado
Todo embed visual estándar (o con overlay/numeración) lleva **Pie de imagen** inmediatamente después, dentro del mismo callout, como **lista numerada**:

```markdown
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/algebra-u1-01-01-flow.svg]]
>
> **Pie de imagen:**
>
> 1. **Sistema 2×2:** dos ecuaciones lineales con dos incógnitas.
> 2. **¿Tiene solución?:** si no hay intersección, el sistema es incompatible.
```

- Formato `1=...` o lista numerada `1. ...`; cada número con descripción no vacía.
- Terminología unificada: **Pie de imagen** (no “Caption”, no “Se lee así” para estándar).
- Texto corrido sin numerar → **W**.

### R21 · Flashcards con metadata SR
Dentro del callout `🧠` (con `>` distribuido):

```markdown
> [!note] 🧠 Repasa con Spaced Repetition
>
> - **Ley de Ohm**::$V = I \times R$ — $V$=Voltaje, $I$=Corriente, $R$=Resistencia <!--SR:!2027-02-15,3,270-->
```

- Metadata obligatoria: `<!--SR:!YYYY-MM-DD,intervalo_días,factor_facilidad-->`.
- Flashcard sin metadata, con formato inválido o fuera del callout `🧠` → **W/H**.

### R22 · Enlaces internos tipados
Los enlaces en `## 🔗 Conexiones` y `## 🔗 Seguir estudiando` usan el formato `[[archivo|tipo:xxx|Alias]]`.

```markdown
## 🔗 Conexiones

> [!note] 🔗 Conexiones tipadas
>
> - [[FORMATO-MAESTRO|tipo:referencia|Contrato maestro universal R1–R33]]
> - [[FORMATO-ALGEBRA|tipo:referencia|Contrato específico de Álgebra Lineal]]
```

**Tipos válidos:** `definición`, `ejemplo`, `ejercicio`, `referencia`, `prerequisito`, `ver_también`, `ampliación` (también se aceptan sin tilde: `definicion`, `ver_tambien`, `ampliacion`).
- Tipo fuera del catálogo → **W**.

### R23 · Métricas de calidad por nota (opcional)
```yaml
quality:
  read_time_min: 15
  difficulty: 3
  completeness: 0.92
  prerequisites:
    - Álgebra elemental
```
- Severidad **informativa** (no genera hallazgo); recomendado para notas publicadas.

### R24 · Versionado de notas (opcional)
```yaml
version: "1.3.0"
changelog:
  - v: "1.3.0"
    date: "2027-02-15"
    changes: "Añadido diagrama de flujo y gráfica de intersección."
```
- `version` debe ser SemVer (`X.Y.Z`); si no lo es → **W**. Formato informativo.

### R25 · Procedencia de SVG — Mermaid primero, nunca dibujado a mano
> [!warning] 🚨 **Regla nueva crítica (v4)**
> Todo `.svg` de diagrama (flowchart, ER, secuencia, clases, estados, mindmap, Gantt, timeline, etc.) **debe generarse convirtiendo su fuente `.mmd` con la herramienta existente `mmdc_ligero.py`**. Está **prohibido**:
> - dibujar el SVG a mano (paths, rects, estilos escritos a mano);
> - generarlo con un script ad hoc de Python/JS/SVG que no sea `mmdc_ligero.py`;
> - editar el `.svg` directamente para cambiar contenido (se edita el `.mmd` y se re-renderiza).

```bash
$env:PUPPETEER_EXECUTABLE_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"
py -3.12 "Universidad/Herramientas/SVG-Pipeline/mmdc_ligero.py" -i X.mmd -o X.svg -b white
```

- Un SVG con fuente `.mmd` debe conservar la firma de Mermaid (`id="my-svg"`, `aria-roledescription`, clases/estructura de Mermaid) y ser reproducible.
- SVG de diagrama sin firma de Mermaid o sin `.mmd` → **H** (`R25-svg-no-mermaid`, `R25-svg-sin-fuente`).
- `generator` del `.mmd` debe ser `mmdc_ligero.py`. La única excepción a esta regla es R26.

### R26 · Única excepción: gráficas de funciones matemáticas con Python
La **única** generación de SVG con Python permitida es la **gráfica de una función matemática o de datos** (por ejemplo, rectas, parábolas, regiones, curvas de nivel) con `matplotlib`.

Requisitos obligatorios:
1. El script `.py` vive al lado del `.svg` con el mismo nombre base.
2. Cabecera de metadata en comentarios del script:
   ```python
   # asset: algebra-u1-01-02-func
   # tipo: funcion-matematica
   # generador: matplotlib
   # render: py -3.12 algebra-u1-01-02-func.py
   # descripcion: Intersección de dos rectas en el punto (3, 1)
   ```
3. Guardar con texto real (`matplotlib.rcParams["svg.fonttype"] = "none"`) y fondo blanco.
4. El SVG no puede ser un diagrama de flujo/ER/arquitectura: si lo es, aplica R25 y es **H**.

- SVG generado por Python sin `.py` hermano o sin cabecera válida → **H** (`R26-py-sin-metadata`).
- Un `.py` en `Diagramas/` que no sea `tipo: funcion-matematica` → **H** (`R26-tipo-invalido`).
- Gráfica matemática en materia con `M-MATEMATICAS` o `M-PYTHON-IMG` activo (R32).

### R27 · Naming canónico de assets de diagramas y gráficas
Los assets de ejemplo y nuevos usan el patrón:

```text
<materia>-uX-YY-NN-<tipo>.mmd    (fuente Mermaid, solo diagramas)
<materia>-uX-YY-NN-<tipo>.svg    (resultado embebido)
<materia>-uX-YY-NN-<tipo>.py     (solo gráficas de funciones, R26)
```

- `<materia>`: slug en minúsculas (`algebra`, `poo`, `cysoc`, `sbd`, `fisica`…).
- `uX`: unidad · `YY`: número de nota (01, 02…) · `NN`: correlativo del asset en la nota (01, 02…).
- `<tipo>`: sufijo del catálogo (`-flow`, `-graph`, `-er`, `-tree`, `-seq`, `-state`, `-mind`, `-class`, `-c4`, `-timing`, `-truth`, `-func`…).
- El nombre base del `.mmd`, `.svg` y `.py` (si aplica) debe ser **idéntico**.
- Naming fuera de patrón en assets nuevos → **W**.

**Catálogo de tipos base:**

| Sufijo | Qué es | Origen |
|---|---|---|
| `-flow` | algoritmo / procedimiento con decisiones | Mermaid `flowchart` |
| `-graph` | panorama / cadena de pasos / comparación | Mermaid `flowchart` |
| `-er` | esquema relacional | Mermaid `erDiagram` |
| `-tree` | jerarquía | Mermaid `flowchart TD` |
| `-seq` | secuencia temporal | Mermaid `sequenceDiagram` |
| `-state` / `-fsm` | máquina de estados | Mermaid `stateDiagram-v2` |
| `-mind` | mapa mental | Mermaid `mindmap` |
| `-class` | diagrama de clases | Mermaid `classDiagram` |
| `-c4` | modelo C4 | Mermaid `C4Context`/`C4Container`/`C4Component`/`C4Code` |
| `-timing` | temporización | Mermaid `timingDiagram` |
| `-truth` | tabla de verdad | Mermaid `flowchart` |
| `-gantt` | cronograma | Mermaid `gantt` |
| `-func` | gráfica de función matemática | **Python + matplotlib (R26)** |

### R28 · Verificación y reproducibilidad del SVG
Antes de embeber o commitear un SVG:
1. Renderizar con `mmdc_ligero.py` (diagramas) o ejecutar el `.py` (gráficas, R26).
2. Verificar XML válido, no vacío y con texto visible.
3. Para diagramas: ejecutar `py -X utf8 verifica_mmd.py <carpeta>` y confirmar `OK` (round-trip: mismo texto visible y mismo `viewBox`).
4. Si hay fuente incrustada: pasar `qa_svg_fuente.py <carpeta>` sin glifos faltantes.
5. El `.svg` debe estar actualizado respecto a su fuente (no obsoleto).

- SVG inválido, vacío o sin texto visible → **H**.
- SVG más antiguo que su `.mmd`/`.py` → **W** (`R28-svg-obsoleto`).

### R29 · Jerarquía de encabezados válida
- Un solo H1 (R2).
- No se saltan niveles: H1 → H2 → H3; nunca H2 → H4.
- No se usan H5/H6 en notas de materia; si hace falta más profundidad, usar negritas o listas dentro de callouts.
- Salto de nivel → **W** (`R29-salto-encabezado`); H5/H6 → **W**.

### R30 · Codificación y texto sano
- Archivo **UTF-8 sin BOM**, con fines de línea consistentes.
- Sin caracteres de reemplazo (`U+FFFD`) ni secuencias de mojibake (`Ã¡`, `Ã©`, `Â`, `â€¦`, `ðŸ…`).
- Sin marcadores provisionales olvidados: `TODO`, `FIXME`, `TBD`, `XXX`, `lorem ipsum` (fuera de bloques de código).
- BOM, U+FFFD o mojibake → **H**; marcador provisional → **W**.

### R31 · Sin HTML ni SVG inline en el cuerpo de la nota
- Prohibido incrustar `<svg ...>`, `<img ...>` o etiquetas HTML crudas en el `.md`; todo lo visual se embebe con `![[...]]` (R12/R18) o tablas Markdown.
- Excepciones: `<br/>` dentro de etiquetas de nodos de Mermaid (en `.mmd`), y comentarios `<!--SR:...-->` de R21.
- `<svg>`/`<img>`/HTML crudo en `.md` → **H** (`R31-html-inline`).

### R32 · Coherencia con los módulos activos del contrato
El contenido debe corresponder a los módulos declarados por la materia (`modulos: [...]`):
- `M-CODIGO`: fences de código real/pseudocódigo y snippets (R19).
- `M-MATEMATICAS`: LaTeX `$$...$$`, matrices, fórmulas.
- `M-MERMAID`: diagramas `.mmd` → `.svg`.
- `M-PYTHON-IMG`: gráficas de funciones con Python y capturas de terminal.
- `M-DATOS-VISUALES`: árboles, grafos, animaciones paso a paso, Big-O.
- `M-CIRCUITOS`, `M-IDIOMAS`, `M-VOCABULARIO`, `M-PROYECTOS`, `M-ETICA-PENSAMIENTO`, `M-DOCUMENTACION`: contenido propio de cada módulo.

- Contenido de un módulo no declarado → **W** (`MOD-CODIGO`, `MOD-MATEMATICAS`, `MOD-MERMAID`, `MOD-PYTHON-IMG`).
- Materias sin `M-CODIGO` no incluyen ejemplos de código Python/Java en el cuerpo; las fórmulas van en LaTeX (adenda R4).

### R33 · Enlaces internos resueltos y referencias verificables
- Todo wikilink `[[destino]]` o `[[destino|tipo:xxx|Alias]]` debe resolver a una nota o asset existente del vault.
- Los enlaces externos usan Markdown `[texto descriptivo](https://...)`; no se dejan URLs desnudas en el cuerpo.
- Wikilink roto, enlace local inexistente o URL desnuda → **W** (`R33-wikilink-roto`, `R33-link-roto`, `R33-url-desnuda`).

---

## MÓDULOS DE CONTENIDO (se activan por `modulos: [...]`)

| Módulo | Qué activa | Materias típicas |
|---|---|---|
| `M-TEORIA` | Definiciones, analogías, ejercicios, metas, flashcards | Todas |
| `M-CODIGO` | Fences java/python/cpp, snippets, imports, main() | POO, FundProg, DSW, Web |
| `M-MATEMATICAS` | LaTeX `$$ $$`, matrices, vectores, fórmulas | Álgebra, Cálculo, Física, MatDis |
| `M-MERMAID` | Diagramas `.mmd` → `.svg`, naming, pipeline | SBD, POO, Álgebra, CYSOC, DSW, Física |
| `M-PYTHON-IMG` | Gráficas de funciones (matplotlib), capturas de terminal | FundProg, DSW, Cálculo, Álgebra |
| `M-IDIOMAS` | Glosas, vocabulario, flashcards bilingües | Inglés, Comunicación |
| `M-VOCABULARIO` | Tablas de vocabulario, flashcards SR, mindmaps, IPA | Inglés MOOC, Técnico, Academic Writing |
| `M-CIRCUITOS` | Circuitos, tablas de verdad, simulaciones, Ley de Ohm | Electricidad, DSW, Algoritmos |
| `M-DATOS-VISUALES` | Árboles, grafos, animaciones paso a paso, Big-O | Estructuras Datos, Algoritmos, BD II |
| `M-PROYECTOS` | C4, Scrum/Kanban, burndown, plantillas Agile | Agile, DSW, Web |
| `M-ETICA-PENSAMIENTO` | Falacias, decisión ética, habit trackers | Ética, Pensamiento Crítico, Bienestar |
| `M-DOCUMENTACION` | ADR, OpenAPI, C4, README, plantillas docs | Comunicación Técnica, Academic Writing, Web |

---

## RECETA DE PRODUCCIÓN (orden canónico)
1. **Esqueleto:** H1 con emoji + H2 canónicas del perfil con emoji, separadas por `---` en raíz (R2, R3).
2. **Callouts:** header `> [!tipo] emoji Título`, línea `>` en blanco, contenido con separadores correctos (R4–R9).
3. **Diagramas Mermaid:** escribir `.mmd` (cabecera per-line `%%`, R18) → `mmdc_ligero.py` → `.svg` → `verifica_mmd.py` (R25, R28) → embeber SVG + Pie de imagen (R14, R20).
4. **Gráficas matemáticas:** script `.py` con cabecera metadata `tipo: funcion-matematica` → ejecutar → embeber SVG + Pie de imagen (R26, R28).
5. **Ejercicios:** solución plegada `> [!success]- ✅` anidada (R8).
6. **Metas:** checkboxes `- [ ]` (R10).
7. **Repaso SR:** directiva `#flashcards/...` en raíz + callout `🧠` con metadata SR (R11, R21).
8. **Cierre:** `**Tags:**` al pie en raíz, separado por `---` + línea en blanco (R13), y enlaces tipados (R22, R33).
9. **Auditar:** `qa_formato_maestro.py` sobre la nota → **0 hallazgos**; confirmar R30 (UTF-8 sin BOM, sin mojibake).

---

## CÓMO SE AUDITA

```bash
# Auditar una nota concreta (archivo o carpeta; ruta relativa al vault o absoluta)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" \
  --solo "Universidad/Herramientas/Mantenimiento/Ejemplo-Maestro/Unidad 1 - Ejemplo Maestro/01 - Sistemas de Ecuaciones Lineales 2x2.md" \
  --modulos M-TEORIA,M-MATEMATICAS,M-MERMAID,M-DATOS-VISUALES --detalle

# Auditar una materia completa (carga su contrato FORMATO-<MATERIA>.md y módulos)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --materia ALGEBRA

# Auditar con los módulos de un contrato explícito
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" \
  --solo "2do Semestre/Programación orientada a objetos" --modulos M-TEORIA,M-CODIGO,M-MERMAID

# Calibrar contra la nota guía SBD (debe dar 0 hallazgos)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --calibrar
```

**Opciones:** `--estricto` (falla con cualquier W), `--estricto-pendientes`, `--fix-rutas`, `--detalle` (lista cada hallazgo con archivo/línea/código), `-o reporte.txt`.
**Severidades:** **H** = error duro (rompe lectura/sitio/publicación); **W** = desviación de formato; **I** = informativa.

**Herramientas complementarias (mismo directorio / SVG-Pipeline):**
- `Universidad/Herramientas/SVG-Pipeline/mmdc_ligero.py` → único generador permitido de SVG de diagrama (R25).
- `Universidad/Herramientas/SVG-Pipeline/verifica_mmd.py` → round-trip `.mmd` ↔ `.svg` (R28).
- `Universidad/Herramientas/SVG-Pipeline/qa_svg_fuente.py` → cobertura de glifos de la fuente incrustada.
- `scan_calidad.py` → embeds y callouts 📖 sin lectura propia.
- `scan_artefactos.py` → caracteres corruptos, palabras en inglés, palabras pegadas.
- `qa_mojibake.py` → barrido de codificación.

---

## ESTADO ACTUAL (15/02/2027)
> [!success] ✅ Base validada
> - **33 reglas (R1–R33)** y **12 módulos** cerrados en este contrato (v4.0.0).
> - Validador único `qa_formato_maestro.py` actualizado a R1–R33, con soporte de `--solo` archivo/carpeta, `--materia`, `--perfil`, `--detalle` y `--modulos`.
> - **Nota de ejemplo completa** en `Universidad/Herramientas/Mantenimiento/Ejemplo-Maestro/` con **0 hallazgos**: incluye diagrama Mermaid generado con `mmdc_ligero.py` y gráfica matemática generada con matplotlib (R26).
> - `Clippings/` limpio: solo conserva los archivos del dueño/otras sesiones; se eliminaron los borradores y assets generados por esta sesión.
> - Pendiente operativo: aplicar R25–R33 a las materias existentes (los hallazgos nuevos se reportan como W/H según corresponda).
