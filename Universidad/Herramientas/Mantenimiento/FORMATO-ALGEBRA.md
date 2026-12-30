---
dg-publish: false
---

# 🧮 FORMATO-ALGEBRA — contrato de formato de las notas de Álgebra Lineal

> [!info] 📖 Fuente única de verdad
> Nota de referencia: `Unidad 1 – Sistemas Lineales y Matrices/I – Sistemas de ecuaciones y representación/01 - Sistema de ecuaciones lineales en R2 y R3.md` (la "01" de la I, la más estructurada de la materia). Cada regla cita los números de línea como ejemplo literal. Este archivo es el contrato: cualquier sesión (humana o asistente) debe escribir notas de Álgebra que **pasen** `qa_formato_algebra.py`.
>
> Además del formato, el contenido debe estar **bien explicado y bien documentado para fácil lectura**: una nota que solo transcribe fórmulas o diagramas es tan útil como leer el fuente original. Ver **R14**.

## Las 16 reglas

### R1 · Frontmatter
```
---
dg-publish: true
tags: [MATG1049, algebra-lineal, unidadN, tema]
---
```
Sin `dg-publish: true` la nota no se publica (`qa_omitidas.py` la detecta). El código de cátedra es **MATG1049** (sílabo oficial ESPOL, 5.8 ECTS).

### R2 · Título H1 con emoji
`# 📐 Sistemas de Ecuaciones Lineales (S.E.L.)` (línea 6 de la referencia). Emoji visible + texto.

**Anomalía documentada de la materia:** 6 notas tienen **dos H1** (documentos fusionados del dueño; p. ej. la referencia lleva un segundo H1 en su línea 616 `# 📐 Ecuaciones de Grado 1 en ℝ² y ℝ³`). Es material del dueño, no un defecto de formato: el validador no lo reporta. Al escribir notas **nuevas** va un solo H1.

### R3 · Secciones H2 con emoji
Todo H2 abre con emoji. La referencia tiene 26+ H2 con emoji (líneas 8, 25, 120, 166, 302, 374, 400, 473, 511, 571, 617, 652, 677, 768, 791, 851, 889, 951, 1016, 1072, 1182, 1319, 1357, 1419, 1464, 1525, 1535, 1578, 1618, 1648, 1670, 1696, 1721…).

No hay esqueleto obligatorio: cada nota elige sus secciones por tema. El contrato fija lo común, no el esqueleto de otras materias.

**Perfiles.** El validador distingue las notas por su ruta:

| Perfil | Se aplica a | H2 requeridas |
|---|---|---|
| `clase` | `Unidad N – …/0X – ….md` | emoji en todo H2 (no hay esqueleto fijo) |
| `material` | `Unidad 0 - Guias y Ejercicios/Material de clase/…` | ninguna (**0**), pero todo H2 que exista lleva emoji |
| `indice` | notas raíz | ninguna (**0**), pero todo H2 que exista lleva emoji |

### R4 · Contenido dentro de callouts
La referencia tiene **0 líneas de prosa, tabla o lista fuera de callouts** (sus únicas líneas "fuera" son el frontmatter, los `**Tags:**` al pie y el segundo H1, todas legítimas). El resto de la materia es prosa densa fuera de callouts por diseño del dueño (~780 líneas en 51 notas): el validador lo reporta como **W informativo**, no como error. Lo que sí es **H** es un embed suelto top-level (ver R12).

### R5 · Callout con título siempre
`> [!info] 💡 Introducción a los Sistemas de Ecuaciones Lineales` (línea 10 de la referencia): tipo + emoji + texto. Nunca un callout sin título.

### R6 · Línea en blanco `>` después del encabezado del callout
El callout arranca con una línea `>` sola (líneas 11, 29, 54, 92, 124, 171, 283, 294, 306, 352, 399, 475, 513, 573, 619, 637, 656, 711, 770, 792, 818, 892, 913, 953, 1020, 1043, 1074, 1127, 1184, 1211, 1245, 1289, 1321, 1360, 1381, 1421, 1466, 1526, 1537, 1580, 1620, 1650, 1672, 1698, 1722 de la referencia). Los callouts de deck 📖 pueden arrancar con prosa directo.

### R7 · Separadores internos dentro de un callout
- Antes de un embed `> ![[...]]`: línea `>` vacía (líneas 285-286, 1527-1528 de la referencia).
- Antes de una tabla `> |...`: línea `>` vacía (líneas 296-297, 639-640, 735-736 de la referencia).
- Entre dos párrafos de prosa: una línea `>` vacía entre medio (líneas 11-12).
- Los items del mismo punto/lista van pegados (líneas 38-44; 99-107; 315-336).

### R8 · `> >` solo dentro de callout anidado
El prefijo `> >` solo es legítimo como contenido de un callout anidado con su propio `[!tipo]`. Un `> >` suelto se renderiza como texto indentado sin estilo: se baja un nivel conservando el emoji. Reportado como **H** (igual que CYSOC/POO).

### R9 · Ejemplos con etiqueta en negrita
Dentro del callout: `> **Ejemplo:**`, `> **Se lee así:**`, `> **Por qué importa:**` (líneas 288-289, 1531-1532 de la referencia).

### R10 · Metas de Aprendizaje con checkboxes
Solo si la nota tiene la sección: contenido como `- [ ]`. **No aplica** a Álgebra (0 notas con esta sección; no se exige).

### R11 · Flashcards SR dentro de la sección Repaso
`#flashcards/algebra-lineal-uN` fuera del callout; las Q/A dentro del `> [!note] 🧠 …`. **No aplica** a Álgebra (0 flashcards en la materia; no se exige).

### R12 · Rutas de assets correctas y existentes
- SVG de diagrama: `Unidad 0 - Guias y Ejercicios/Diagramas/` (única fuente). La referencia los embed así: `> ![[01_-_Sistema_de_ecuaciones_lineales_en_R2_y_R3_01.svg]]` (línea 285), con ruta relativa según profundidad.
- **SVG ⇒ `.mmd` al lado:** cada SVG debe tener su fuente `.mmd` en `Diagramas/`. Estado actual: los SVG deben tener su `.mmd` fuente al lado. Mientras dure el déficit, se reporta como **W** (`R12-svg-sin-mmd`), no como H.
- **Exámenes** (`.pdf`/`.docx`) viven en `Unidad 0 - Guias y Ejercicios/Exámenes/` y se **enlazan con alias 📎**, nunca se embeben visualmente.
- Material ajeno (`_texto/`, `site/`, `Herramientas/`) no se referencia (H).

### R13 · Tags al pie
`**Tags:** #MATG1049 #algebra-lineal #…` al final de la nota, en la raíz, separado del último callout por línea en blanco + `---`. La referencia lo cumple (línea 613 de la referencia, por ser un documento fusionado; hay una segunda sección de tags tras el segundo H1).

### R14 · Todo lo visual se explica (no se transcribe)
> [!warning] 🚨 La regla que separa "leer la nota" de "leer el PDF"
> Un embed o un bloque de deck **sin lectura propia** es una transcripción: es tan difícil de entender como el material original. Cada pieza visual lleva, **en las líneas siguientes**, una interpretación propia.

**Qué exige R14 (mecanizado en `qa_formato_algebra.py`):**

1. **Cada PNG de deck** va seguido de una de estas etiquetas:
   `**Se lee así:**` · `**Por qué importa:**` · `**Ejemplos:**` / `**Ejemplo:**` · `**Nota:**`
   — o de prosa propia de **≥ 60 caracteres** que **no** sea la ruta del embed.
   La ruta del propio embed **no cuenta** como explicación.
2. **Cada SVG (mermaid)** va seguido de la misma lectura.
3. **Cada callout 📖 de deck** que contenga un embed visual (`![[…]]` con `.png`/`.svg`) lleva al menos una de esas etiquetas en su interior.
   Excepción: los callouts 📖 de **"Fuentes Consultadas"** son bibliografía y no necesitan lectura.

**Etiquetas aceptadas (case-insensitive):** `Se lee así` · `Por qué importa` · `Ejemplo(s)` · `Nota` · `Cómo se lee` · `Verificación` · `Analogía` · `Resumen` · `Para qué sirve` · `Qué notas` · `Pista`.

**Cómo se escribe una buena lectura** (3 párrafos, en este orden):

| Etiqueta | Qué responde | Mínimo |
|---|---|---|
| `**Se lee así:**` | ¿Qué dice la imagen **en su propia forma**? (qué cajas hay, qué flechas, qué filas, qué columnas, qué palabras del deck) | 2–4 frases |
| `**Por qué importa:**` | ¿Qué **consecuencia** tiene? ¿Qué error evita? ¿Por qué la cátedra la puso? | 1–3 frases |
| `**Ejemplo:**` | ¿Cómo se aplica a **un caso propio** de la ESPOL o de la carrera? | 1 frase con caso concreto |

> [!example] ✅ Bloque modelo (callout de deck con SVG)
> ```
> > [!info] 📊 01 - Sistema De Ecuaciones Lineales En R2 Y R3 01
> >
> > ![[01_-_Sistema_de_ecuaciones_lineales_en_R2_y_R3_01.svg]]
> >
> > **Se lee así:** el diagrama presenta la clasificación de sistemas de ecuaciones lineales: incompatible (sin solución), compatible determinado (una solución) y compatible indeterminado (infinitas soluciones)…
> >
> > **Por qué importa:** conecta el álgebra con la geometría: cuántas soluciones tiene un sistema y por qué, lo que se evalúa en todo parcial de Álgebra.
> ```

### R15 · Páginas capturadas citadas con su número
Las capturas PNG de decks/syllabus van en `Archivos/<Tema>/` con naming `algebra-uX-YY-NN-slug.png` y se citan con su página (`slides01, p. 2`). **No aplica hoy**: Álgebra no tiene PNG de deck (0 en `Archivos/`, que está vacía salvo `.gitkeep`).

### R16 · Deck embebido = `.mmd` al lado para todo SVG
Cada SVG recién generado trae su `.mmd` en la misma carpeta; round-trip obligatorio. **Ver R12**: el estado actual es que algunos SVG aún no tienen `.mmd` generado; la regla es de producción (para notas nuevas), no de auditoría retroactiva.

## Material que NO entra
`_texto/`, PDFs de clase crudos (se capturan sus páginas), `Contenido Extra/`, docs de `Herramientas/`.

## Exámenes (material real de práctica)
Los exámenes de la cátedra viven en `Unidad 0 - Guias y Ejercicios/Exámenes/`. Las secciones de ejercicios de cada tema son el lugar natural para enlazarlos con 📎; al citar un examen conviene anotar su tema (Gauss → algoritmos, autovalores → valores y vectores propios, etc.). **Nada se publica como ejercicios resueltos sin fuente; se enlaza el PDF y se usa como autoridad.**

## Receta de producción (las 16 reglas en orden)
1. Frontmatter con `MATG1049` + slug (R1).
2. Un solo H1 con emoji (R2).
3. H2 con emoji, sin esqueleto fijo (R3).
4. Callouts con título, blanco `>` tras header, separadores internos (R5-R7).
5. Diagramas: escribir el `.mmd`, renderizar, embeber, y **leerlo** (R12, R14, R16).
6. Ejemplos con etiqueta en negrita (R9); ejercicios con solución plegada si los hay (R8).
7. `**Tags:**` al pie, separado (R13).
8. Auditar y corregir hasta 0 H (`qa_formato_algebra.py`).

## Cómo se audita
```
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_algebra.py" --solo "2do Semestre/Algebra Lineal"
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_algebra.py" --calibrar
```
Severidades: **H** (bloquea: callout vacío, `> >` sin anclaje, embed roto/ajeno, ruta mal profundizada) y **W** (desviación: prosa suelta, tags, emoji, `.mmd` faltante, lectura). `--fix-rutas` repara embeds con profundidad incorrecta cuando la correcta existe.

## Nota de referencia (aprobada)
`2do Semestre/Algebra Lineal/Unidad 1 – Sistemas Lineales y Matrices/I – Sistemas de ecuaciones y representación/01 - Sistema de ecuaciones lineales en R2 y R3.md`
— 26+ H2 con emoji, 57+ callouts de 9 tipos, 3 embeds con lectura, `**Tags:**` al pie. Pasa `qa_formato_algebra.py` con **0 H** y 0 P (los 781 W son `R4-prosa-top`, informativo por diseño del dueño).
