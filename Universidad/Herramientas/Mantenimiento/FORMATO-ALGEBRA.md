---
dg-publish: false
---

# 🧮 FORMATO-ALGEBRA — contrato de formato de las notas de Álgebra Lineal

> [!info] 📖 Fuente única de verdad
> Este contrato **hereda** de `FORMATO-MAESTRO.md`. La nota de referencia aprobada es:
> `2do Semestre/Algebra Lineal/Unidad 1 – Sistemas Lineales y Matrices/I – Sistemas de ecuaciones y representación/01 - Sistema de ecuaciones lineales en R2 y R3.md`
> (26+ H2 con emoji, 57+ callouts de 9 tipos, 3 embeds con lectura R14, `**Tags:**` al pie).

```yaml
extends: FORMATO-MAESTRO.md
modulos: [M-TEORIA, M-MATEMATICAS, M-MERMAID]
perfil_default: clase
codigo_catedra: MATG1049
flashcards_tag: algebra
```

---

## Especificidades de Álgebra (lo que NO está en el MAESTRO)

### Perfiles y H2 requeridas
| Perfil | Se aplica a | H2 requeridas |
|---|---|---|
| `clase` | `Unidad N – …/0X – ….md` | emoji en todo H2 (**no hay esqueleto fijo**) |
| `material` | `Unidad 0 - Guias y Ejercicios/Material de clase/…` | 0 (todo H2 con emoji) |
| `indice` | Raíz (`Algebra Lineal.md`, `Índice de Contenido.md`, `Recursos Visuales.md`, `Bienvenida y Syllabus….md`) | 0 (todo H2 con emoji) |

**Anomalía documentada:** 6 notas tienen **dos H1** (documentos fusionados del dueño; p. ej. la referencia lleva un segundo H1 en su línea 616 `# 📐 Ecuaciones de Grado 1 en ℝ² y ℝ³`). Es material del dueño, no defecto: el validador no lo reporta. Al escribir notas **nuevas** va un solo H1.

### R4 · Contenido dentro de callouts — excepción Álgebra
La referencia tiene **0 líneas de prosa/tabla/lista fuera de callouts** (solo frontmatter, `**Tags:**` al pie y 2º H1). El resto de la materia (~780 líneas en 51 notas) es **prosa densa fuera de callouts por diseño del dueño**: el validador lo reporta como **W informativo** (`R4-prosa-top`), no como error. Lo que **sí es H** es un embed suelto top-level (ver R12).

### R8 · `> >` solo dentro de callout anidado (H)
El prefijo `> >` solo es legítimo como contenido de un callout anidado con su propio `[!tipo]`. Un `> >` suelto se renderiza como texto indentado sin estilo. Reportado como **H** (diferente a CYSOC/POO donde es W).

### R10 · Metas de Aprendizaje — **NO APLICA**
Álgebra no tiene sección de Metas (0 notas); no se exige.

### R11 · Flashcards SR — **NO APLICA**
Álgebra no tiene flashcards (0 en la materia); no se exige.

### R12 · Rutas de assets — especificidades Álgebra
- SVG de diagrama: `Unidad 0 - Guias y Ejercicios/Diagramas/` (única fuente). Embed según profundidad: `> ![[01_-_Sistema_de_ecuaciones_lineales_en_R2_y_R3_01.svg]]` (línea 285), con ruta relativa `../../Unidad 0 - …`.
- **SVG ⇒ `.mmd` al lado:** cada SVG debe tener su `.mmd` en `Diagramas/`. Estado actual: algunos SVG sin `.mmd`; se reporta como **W** (`R12-svg-sin-mmd`), no H.
- **Exámenes** (`.pdf`/`.docx`) en `Unidad 0 - Guias y Ejercicios/Exámenes/` se **enlazan con alias 📎**, nunca se embeben visualmente.
- Material ajeno (`_texto/`, `site/`, `Herramientas/`) no se referencia (**H**).

### R13 · Tags al pie — separación obligatoria
`**Tags:** #MATG1049 #algebra-lineal #…` al final, en la raíz, **separado del último callout por línea en blanco + `---`**. Tags pegados al callout → **W** (`R13-tags-pegado`).

### R14 · Callouts 📖 de deck — fix 21/11/2026
La regla heredada marcaba **todo** callout 📖 sin etiqueta. En Álgebra la mayoría son prosa pura (definiciones, taxonomías, bibliografía) **sin embed**. Fix aplicado:
> **Solo dispara R14 si el callout 📖 contiene un embed visual** (`![[…]]` con `.png`/`.svg`).
> Excepción adicional: callouts 📖 de **Fuentes Consultadas** = bibliografía.

### R15 · Páginas capturadas — NO APLICA
Álgebra no tiene PNG de deck (0 en `Archivos/`, salvo `.gitkeep`).

### R16 · SVG = `.mmd` — producción, no auditoría retroactiva
Cada SVG recién generado trae su `.mmd`; round-trip obligatorio. **Ver R12**: algunos SVG aún sin `.mmd`; la regla es de producción (notas nuevas), no de auditoría retroactiva.

### Diagramas (SVG) — naming Álgebra
**Naming:** `uX-YY-NN-tipo.mmd` / `uX-YY-NN-tipo.svg` (sufijos base del MAESTRO: `-graph`, `-flow`, `-er`, `-tree`, `-seq`, `-state`, `-mind`, `-class`, `-c4`).

### Exámenes (material real de práctica)
Los 42 exámenes (14 Parcial I · 14 Parcial II · 14 Mejoramiento, 2009–2026) viven en `Unidad 0 - Guias y Ejercicios/Exámenes/`. Se enlazan con 📎 en secciones de ejercicios; anotar tema (Gauss → algoritmos, autovalores → valores y vectores propios). **Nada se publica como ejercicios resueltos sin fuente; se enlaza el PDF y se usa como autoridad.**

---

## Cómo se audita
```bash
# Auditar una nota
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --solo "2do Semestre/Algebra Lineal/Unidad 1 – Sistemas Lineales y Matrices/I – Sistemas de ecuaciones y representación/01 - Sistema de ecuaciones lineales en R2 y R3.md" --modulos ALGEBRA

# Auditar materia completa
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --materia ALGEBRA

# Calibrar (debe dar 0 hallazgos en SBD 01)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --calibrar
```
Severidades: **H** (bloquea: callout vacío, `> >` sin anclaje, embed roto/ajeno, ruta mal profundizada) y **W** (desviación: prosa suelta, tags, emoji, `.mmd` faltante, lectura). `--fix-rutas` repara embeds con profundidad incorrecta cuando la correcta existe.

**Estado actual (29/12/2026):** 51 notas, 781 hallazgos, **0 H**. Los 781 son únicamente `R4-prosa-top` **W informativo por diseño**.

---

## Nota de referencia (aprobada)
`2do Semestre/Algebra Lineal/Unidad 1 – Sistemas Lineales y Matrices/I – Sistemas de ecuaciones y representación/01 - Sistema de ecuaciones lineales en R2 y R3.md`
— 26+ H2 con emoji, 57+ callouts de 9 tipos, 3 embeds con lectura R14, `**Tags:**` al pie. Pasa `qa_formato_maestro.py --modulos ALGEBRA` con **0 H** y 0 P (los 781 W son `R4-prosa-top`, informativo por diseño).