---
dg-publish: false
---

# 📘 FORMATO-INGLES3 — contrato de formato de las notas de Inglés III

> [!info] 📖 Fuente única de verdad
> Nota de referencia: `3er Semestre/Sistema de Bases de Datos/Unidad 1 - Modelos de Datos y ER/01 - Dato, información y modelos de datos.md` (la "01" de SBD, personalmente corregida por el dueño del vault). Cada regla cita los números de línea como ejemplo literal. Este archivo es el contrato: cualquier sesión (humana o asistente) debe escribir notas de Inglés III que **pasen** `qa_formato_ingles3.py`.
>
> Además del formato, el contenido debe estar **bien explicado y bien documentado para fácil lectura**: una nota que solo transcribe el PDF del deck es tan útil como leer el PDF. Ver **R14**.

## Las reglas

### R1 · Frontmatter
```
---
dg-publish: true
tags: [IDIG1008, unitN, tema]
---
```
Sin `dg-publish: true` la nota no se publica (`qa_omitidas.py` la detecta). El código de cátedra es **IDIG1008** (sílabo oficial ESPOL).

### R2 · Título H1 con emoji
`# 💬 Vocabulary & Use: ...` — emoji visible + texto. La referencia de SBD lo hace en la línea 6 con `# 💾 Dato, Información y Modelos de Datos`. Al escribir notas nuevas va un solo H1.

### R3 · Secciones H2 con emoji
Todo H2 abre con emoji. No hay esqueleto fijo: cada nota elige sus secciones por tema (Vocabulary, Grammar, Functional Language, Reading/Writing/Speaking).

### R4 · TODO el contenido dentro de callouts
La nota de referencia tiene **0 líneas de prosa, tabla, lista o fórmula fuera de callouts** (las únicas líneas "fuera" son el frontmatter, el H1, los H2, los `---` y los `**Tags:**` al pie, todas legítimas). Un embed suelto top-level se reporta como **H** (`R4-embed-top`).

### R5 · Callout con título siempre
`> [!info] 💡 ¿Por qué es importante este vocabulario?` — tipo + emoji + texto. Nunca un callout sin título.

### R6 · Línea en blanco `>` después del encabezado del callout
```
> [!info] 💡 Título
>
> El cuerpo del callout…
```

### R7 · Separadores internos dentro de un callout
Línea `>` en blanco antes de un embed, tabla o párrafo nuevo dentro del callout.

### R8 · `> >` solo como callout anidado con su propio `[!tipo]`
```
> [!tip] 💪 Exercises
>
> **Exercise 1: …**
>
> > [!success]- ✅ Answers — Exercise 1
> >
> > 1. **cotton**
```
Prefijo `> >` en dos niveles, y el `success` **plegado** (`[!success]-`): el enunciado se ve, la solución se abre cuando la quieres. **Un `> >` suelto (sin `[!tipo]` propio) se reporta como `R8-doble-gt-sin-callout`.**

### R9 · Ejemplos con título en su propio callout
Cada ejemplo va en su propio callout con título, nunca como texto suelto:
```
> [!example] 💬 Ejemplo en contexto
>
> - This shirt is made of cotton.
> - The window is made of glass.
```

### R10 · Metas de Aprendizaje con checkboxes
Si la nota tiene la sección: contenido como `- [ ]` dentro de callouts `[!note] 📋 Nivel Básico / Intermedio`.

### R11 · Flashcards SR dentro de la sección Repaso
`#flashcards/ingles3-uN` fuera del callout; las Q/A con `::` dentro del `> [!note] 🧠 …`, cada una con guion `- `. Inglés III **sí** usa flashcards en la Unidad 1.

### R12 · Rutas de assets correctas y existentes
- SVG de diagrama: `Unidad 0 - Guias y Ejercicios/Diagramas/` (única fuente). La referencia los embebe así: `> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/…svg]]`, con ruta relativa según profundidad.
- **SVG ⇒ `.mmd` al lado:** cada SVG embebido debe tener su fuente `.mmd` en `Diagramas/`.
- **PDF/PPTX/DOC de clase** no se embeben: se enlazan con alias 📎.
- Material ajeno (`_texto/`, `site/`, `Herramientas/`) no se referencia (H).

### R13 · Tags al pie
`**Tags:** #english #vocabulary …` al final de la nota, separado del último callout por línea en blanco + `---`.

### R14 · Todo lo visual se explica (no se transcribe)
Cada embed (.svg/.png) lleva en las líneas siguientes su lectura, **en español como la referencia**:

| Etiqueta | Qué responde | Mínimo |
|---|---|---|
| `**Se lee así:**` | Qué dice la imagen en su propia forma | 2-4 frases |
| `**Por qué importa:**` | Qué consecuencia tiene / qué error evita | 1-3 frases |
| `**Ejemplo:**` | Aplicación a un caso propio | 1 frase |

La referencia lo cumple en todos sus diagramas (cada uno con las tres etiquetas). La lectura se fundamenta en el contenido del propio diagrama (parseando `<foreignObject>`/`<text>` o el `.mmd` fuente), no se inventa.

### R15 · Diagramas: vocabulario en mindmap, procesos en flowchart (regla propia de esta materia)
> [!important] 🎯 La regla que diferencia esta materia
> Los diagramas que **agrupan** vocabulario (verbos, términos online, collocations) van en **mermaid `mindmap`**; los `flowchart` se reservan para **estructura/proceso** donde el orden o la jerarquía de bloques importa.
>
> En Inglés III la convención de nombres del pipeline ya lo codifica:
>
> - `-NN-01-graph.svg` → `flowchart` (estructura general, mapa de la unidad).
> - `-NN-02-mind.svg` → `mindmap` (árbol de vocabulario por categorías).
>
> `qa_formato_ingles3.py` comprueba que el **sufijo** (`-graph`/`-mind`) coincida con el **tipo** del `.mmd` fuente; si un `-mind` es `flowchart` (o viceversa) lo reporta como `R15`.
>
> **Por qué:** un `flowchart` de vocabulario sugiere secuencia (*primero esto, luego aquello*) cuando el vocabulario no tiene orden: es un conjunto jerárquico. El `mindmap` comunica "árbol de categorías", no "camino".

### R16 · Enlaces a exámenes con alias 📎
Los exámenes viven en `Unidad 0 - Guias y Ejercicios/Exámenes/` y se **enlazan con alias** `[[…|📎 Examen …]]`, nunca se embeben visualmente. **No aplica hoy** (Inglés III no tiene exámenes en `Exámenes/`; el material de clase se enlaza con alias 📎 desde el Índice).

### R17 · Pronunciación legible (regla propia de esta materia)
> [!important] 🎯 La regla que diferencia esta materia
> La pronunciación se escribe con símbolos fonéticos **reconocibles** y, cuando sea posible, con una aproximación fonética en español entre paréntesis. **Nunca símbolos fonéticos sueltos sin contexto.**
>
> ```
> /kɒt.ən/ → "cotón" (algodón)
> /ˈɡɒs.ɪp/ → "gósip" (chisme)
> ```
>
> **Por qué:** un símbolo como `/wʊl/` sin más no se lee; el estudiante no sabe si es "ul", "ool" o "uol". La aproximación entre paréntesis hace que el símbolo sea accesible desde el primer día.

## Material que NO entra
`_texto/`, PDFs de clase crudos (se enlazan con alias 📎 desde el Índice), `Contenido Extra/`, docs de `Herramientas/`, `site/`.

## Receta de producción (las reglas en orden)
1. Frontmatter con `IDIG1008` + tags (R1).
2. Un solo H1 con emoji (R2).
3. H2 con emoji, sin esqueleto fijo (R3).
4. Callouts con título, blanco `>` tras header, separadores internos (R5-R7).
5. Vocabulario en tablas dentro de callouts.
6. Diagramas: `-graph` (flowchart) para estructura, `-mind` (mindmap) para vocabulario (R15).
7. Embeber el SVG **dentro del callout**, y **leerlo** con las tres etiquetas en español (R12, R14).
8. Ejercicios con solución plegada (R8).
9. Flashcards con `#flashcards/ingles3-uN` + Q/A con `::` (R11).
10. `**Tags:**` al pie, separado (R13).
11. Auditar y corregir hasta 0 H (`qa_formato_ingles3.py`).

## Cómo se audita
```
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_ingles3.py"
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_ingles3.py" --solo "3er Semestre/Ingles III/Unit 1 - Can We Talk/01 - Vocabulary & Use - Communication & Online Life.md"
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_ingles3.py" --calibrar
```
Severidades: **H** (error duro) y **W** (desviación de formato). `--fix-rutas` repara embeds con profundidad incorrecta cuando la correcta existe.

> [!success] ✅ Reglas heredadas de SBD, verificadas
> `qa_formato_ingles3.py` **importa** `qa_formato_algebra.py` (que a su vez importa el núcleo de SBD): no reimplementa R1..R14, las ejecuta. Si el contrato base cambia, Inglés III lo hereda sin tocar una línea. La nota de referencia es la de SBD; la de Inglés III sirve para medir el contrato contra material real de esta materia. El código de cátedra (IDIG1008) y la convención `-graph`/`-mind` son lo único propio de Inglés III.