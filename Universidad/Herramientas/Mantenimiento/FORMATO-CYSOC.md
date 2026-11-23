---
dg-publish: false
---

# 💻 FORMATO-CYSOC — contrato de formato de las notas de Computación y Sociedad

> [!info] 📖 Fuente única de verdad
> Nota de referencia: `Unidad 1 - Historia de la computación/01 - Orígenes e Instrumentos de Cálculo.md` (la "01"), corregida siguiendo el patrón de `FORMATO-SBD.md`. Cada regla cita los números de línea como ejemplo literal. Este archivo es el contrato: cualquier sesión (humana o asistente) debe escribir notas de Computación y Sociedad que **pasen** `qa_formato_cysoc.py`.
>
> Además del formato, el contenido debe estar **bien explicado y bien documentado para fácil lectura**: una nota que solo transcribe el PDF del deck es tan útil como leer el PDF. Ver **R14**.

## Las 14 reglas

### R1 · Frontmatter
```
---
dg-publish: true
tags: [CYSOC, unidadN, temas...]
---
```
Sin `dg-publish: true` la nota no se publica (`qa_omitidas.py` la detecta). El código de cátedra se fija en la nota raíz de la materia.

### R2 · Título H1 con emoji
`# 🏛️ Orígenes e Instrumentos de Cálculo` (línea 6 de la referencia). Emoji visible + texto.

### R3 · Secciones H2, cada una con emoji y separadas por `---`
El esqueleto mínimo medido en las notas de clase de CYSOC (líneas 7, 19, 33, 49, 77, 95, 112, 129 de la referencia):
```
## 🎯 Introducción
## 🗿 Stonehenge — El primer "computador"
## 🧮 Ábaco — La primera herramienta de cálculo
## ⚙️ Calculadoras Mecánicas
## 🧵 Joseph Jacquard — El telar programable (s. XVIII)
## 🔧 Charles Babbage — El padre de la computación (s. XIX)
## 👩‍💻 Ada Lovelace — La primera programadora (s. XIX)
## 📊 Línea de Tiempo
```
Secciones temáticas extra van entre Introducción y Línea de Tiempo.

**Perfiles.** El validador distingue las notas por su ruta:

| Perfil | Se aplica a | H2 requeridas |
|---|---|---|
| `clase` | `Unidad N - …/0X - ….md` | `Introducción` (obligatoria) + emoji en todo H2 |
| `material` | `Unidad 0 - Guias y Ejercicios/Material de clase/…` | ninguna (**0**), pero todo H2 que exista lleva emoji |
| `indice` | notas raíz (`Computación y Sociedad.md`, `Índice de Contenido.md`, `Recursos Visuales.md`, `Bienvenida y Syllabus….md`) | ninguna (**0**), pero todo H2 que exista lleva emoji |

### R4 · TODO el contenido dentro de callouts
La nota de referencia tiene **0 líneas de prosa, tabla o lista fuera de callouts** (la única excepción son los metadatos del frontmatter y los `**Tags:**` al pie). Todo bloque textual, tabla, embed y fórmula va dentro de un callout.

### R5 · Callout con título siempre
`> [!info] 💡 ¿Cómo empezó todo?` (línea 9 de la referencia): tipo + emoji + texto. Nunca un callout sin título.

### R6 · Línea en blanco `>` después del encabezado del callout
El callout arranca con una línea `>` sola (líneas 10-11, 21-22, 35-36 de la referencia). Los callouts de deck 📖 pueden arrancar con prosa directo.

### R7 · Separadores internos dentro de un callout
- Entre dos párrafos de prosa: una línea `>` vacía entre medio (líneas 11-12).
- Antes de un embed `> ![[...]]`: línea `>` vacía (el 100% de los embeds de la referencia; 0 violaciones).
- Antes de una tabla `> |...`: línea `>` vacía (líneas 24-25, 41-42, 59-60, 72-73, 85-86).
- Los items del mismo punto/lista van pegados (líneas 13-15; 26-29).

### R8 · Callout anidado plegado en los ejercicios
```
> [!example] 📋 Planteamiento
>
> Enunciado...
>
> > [!success]- ✅ Solución
> >
> > Respuesta...
```
Prefijo `> >` en dos niveles.

### R9 · Ejemplos con etiqueta en negrita
Dentro del callout, la cierre va con etiqueta en negrita: `> **Se lee así:**`, `> **Por qué importa:**`, `> **Ejemplos:**` / `> **Ejemplo:**` (líneas 13-15, 133-135 de la referencia).

### R10 · Metas de Aprendizaje con checkboxes
Solo si la nota tiene la sección:
```
> [!note] 📋 Nivel Básico
>
> - [ ] Defino X sin mirar.
```
Un callout por nivel, contenido como checkboxes.

### R11 · Flashcards SR dentro de la sección Repaso
```
#flashcards/cysoc-uN

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Pregunta?::Respuesta.
```
(La línea `#flashcards/cysoc-uN` queda **fuera** del callout; es una directiva del plugin. Todas las líneas `- Q::A` van **dentro** del `> [!note] 🧠`. Una flashcard suelta en el cuerpo no cumple R4.)

### R12 · Rutas de assets correctas y existentes
`../Unidad 0 - Guias y Ejercicios/Diagramas/...` (líneas 13, 133 de la referencia). **Un solo nivel de `../`** porque las notas de clase viven a profundidad 1 (`Computación y Sociedad/Unidad N - …/`): `../../` rompe la resolución. El archivo referenciado debe existir.

Además: **no se embeben PDF/PPTX/DOC/XLS de clase** (`R12-clase-embebida`). Un taller, un deck o un enunciado se **capturan como PNG** y se citan por número de página.

Material ajeno (`_texto/`, `Contenido Extra/`, `Herramientas/`, `site/`, `reportes/`, `svg-pipeline/`) no se referencia ni se embebe (`R12-ajeno`).

### R13 · Tags al pie
`**Tags:** #CYSOC #...` al final de la nota (línea 139 de la referencia).

### R14 · Todo lo visual se explica (no se transcribe)
> [!warning] 🚨 La regla que separa "leer la nota" de "leer el PDF"
> Un embed o un bloque de deck **sin lectura propia** es una transcripción: es tan difícil de entender como el material original. Cada pieza visual lleva, **en las líneas siguientes**, una interpretación propia.

**Qué exige R14 (mecanizado en `qa_formato_cysoc.py`):**

1. **Cada PNG de deck** va seguido de una de estas etiquetas:
   `**Se lee así:**` · `**Por qué importa:**` · `**Ejemplos:**` / `**Ejemplo:**` · `**Nota:**`
   — o de prosa propia de **≥ 60 caracteres** que **no** sea la ruta del embed.
   La ruta del propio embed **no cuenta** como explicación.
2. **Cada SVG (mermaid)** va seguido de la misma lectura.
3. **Cada callout 📖 de deck** (los que citan láminas del PDF del profe) lleva **al menos una** de esas etiquetas en su interior.
   Excepción: los callouts 📖 de **"Fuentes Consultadas"** son bibliografía y no necesitan lectura.

**Etiquetas aceptadas (case-insensitive):** `Se lee así` · `Por qué importa` · `Ejemplo(s)` · `Nota` · `Cómo se lee` · `Verificación` · `Analogía` · `Resumen` · `Para qué sirve` · `Qué notas` · `Pista`.

**Cómo se escribe una buena lectura** (3 párrafos, en este orden):

| Etiqueta | Qué responde | Mínimo |
|---|---|---|
| `**Se lee así:**` | ¿Qué dice la imagen **en su propia forma**? (qué cajas hay, qué flechas, qué filas, qué columnas, qué palabras del deck) | 2–4 frases |
| `**Por qué importa:**` | ¿Qué **consecuencia** tiene? ¿Qué error evita? ¿Por qué la cátedra la puso? | 1–3 frases |
| `**Ejemplo:**` | ¿Cómo se aplica a **un caso propio** de la ESPOL o de la carrera? | 1 frase con caso concreto |

> [!example] ✅ Bloque modelo (callout de deck)
> ```
> > > [!info] 📖 El deck de cátedra: la historia del ábaco (slides01, p. 4)
> > >
> > > El deck del profe muestra el ábaco como el primer instrumento de cómputo…
> > >
> > > **Se lee así:** la lámina (p. 4) muestra un ábaco con cuentas sobre varillas, etiquetado como "primera externalización del cálculo"…
> > >
> > > **Por qué importa:** entender el origen del cálculo manual explica por qué las computadoras modernas siguen usando la misma idea de representar valores con posición física.
> ```

### R14.5 · Páginas capturadas citadas con su número
Toda captura PNG va en `Archivos/<Tema>/` con naming `cysoc-uX-YY-NN-slug.png` (o `cysoc-syllabus-pNN.png` para el syllabus) y se cita en la nota con su número de página (`slides01, p. 8` / `Syllabus, p. 2`).

### R15 · Deck embebido = `.mmd` al lado para todo SVG
Cada SVG recién generado debe traer su fuente `.mmd` en la misma carpeta (reconstruida parseando el XML del SVG; si no se puede reconstruir con fidelidad, se rehace el diagrama desde cero en mermaid y se re-renderiza). **Round-trip obligatorio:** re-renderizar el `.mmd` con `mmdc_ligero.py` y comparar contra el SVG original (texto visible + viewBox).

## Material que NO entra
`_texto/`, PDFs de clase (se capturan), `Contenido Extra/`, docs de `Herramientas/` — (carriles CLAUDE2 y existentes en `qa_material_nuevo.py`).

## Receta de producción

### Diagramas (SVG)
Todos los diagramas viven en `Unidad 0 - Guias y Ejercicios/Diagramas/` y son **mermaid**, con su fuente `.mmd` **al lado** (R12, R15).

**Naming:** `uX-YY-NN-tipo.mmd` / `uX-YY-NN-tipo.svg`
- `uX` unidad · `YY` nota (01, 02…) · `NN` correlativo del diagrama en esa nota.
- `tipo` ∈ catálogo:

| Sufijo | Qué es | Se dibuja como |
|---|---|---|
| `-graph` | panorama / cadena de pasos / comparación | `flowchart` |
| `-flow` | algoritmo o procedimiento con decisiones | `flowchart` |
| `-er` | esquema relacional | `erDiagram` |
| `-tree` | jerarquía | `flowchart TD` |
| `-seq` | secuencia temporal | `sequenceDiagram` |
| `-state` | máquina de estados | `stateDiagram-v2` |

**Render:**
```
py -3.12 Herramientas/SVG-Pipeline/mmdc_ligero.py -i X.mmd -o X.svg -b white
$env:PUPPETEER_EXECUTABLE_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"
```

### Capturas de deck (PNG)
1. Se **captura la página** del PDF, no se embebe el PDF.
2. **DPI 140** → 1862×1027 px (láminas 16:9) o 1637×1158 px (láminas 4:3).
3. Carpeta por tema: `Archivos/Historia/` · `Archivos/Arquitectura/` · `Archivos/Ética/` · `Archivos/Talleres/`.
4. Naming:
   - `cysoc-sNN-pX.png` (slides01…slides06)
   - `cysoc-deck-pX.png` (decks sueltos)
   - `cysoc-tallerN*.png` (talleres)
5. En la nota se cita **con el número de página**: `slides04, pp. 2-4` / `Deck Ética, p. 14` / `Taller 4_20agorep.pdf, p. 1`.
6. El contenido de la lámina se extrae **por texto** del PDF (`extrae_texto_pdf.py`, PyMuPDF) o del PPTX (`pptx_texto.py`). **No se leen las imágenes a ojo**: la lectura escrita sale del texto extraído.

### Nota nueva: orden de trabajo
1. Esqueleto con los H2 del perfil y `---` entre ellos.
2. Callouts con definiciones y ejemplos (**R4**, **R5**, **R6**, **R9**).
3. Diagramas: escribir el `.mmd`, renderizar, embeber, y **leerlo** (**R14**).
4. Capturas: capturar la página correcta, embeber, y **leerla** (**R14**).
5. Ejercicios con solución plegada (**R8**).
6. Metas con checkboxes (**R10**) y flashcards dentro del callout 🧠 (**R11**).
7. `**Tags:**` al pie (**R13**).
8. Auditar y corregir hasta 0 hallazgos.

## Cómo se audita
```
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_cysoc.py" --solo "2do Semestre/Computación y Sociedad"
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_cysoc.py" --calibrar
```
Severidades: **H** (error duro, rompe lectura o el sitio) y **W** (desviación de formato). `--estricto` también hace fallar los W. `--fix-rutas` repara automáticamente los embeds con profundidad incorrecta cuando la profundidad correcta sí existe. `--calibrar` audita la nota candidata de referencia (`Unidad 1 - Historia de la computación/01 - Orígenes e Instrumentos de Cálculo.md`).

## Nota de referencia (aprobada)
`2do Semestre/Computación y Sociedad/Unidad 1 - Historia de la computación/01 - Orígenes e Instrumentos de Cálculo.md`
— 8 H2 con emoji, callouts `info`/`success`/`question`, tablas, 2 embeds SVG con lectura, `**Tags:**` al pie. Pasa `qa_formato_cysoc.py` con **0 hallazgos**.
