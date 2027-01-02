---
dg-publish: false
---

# 🧮 FORMATO-MATDISC — Contrato de materia de Matemáticas Discretas

> [!info] 📖 Contrato que hereda del maestro y lo moldea
> **Versión:** 2.0.0 (2027-01-01) · **Hereda de:** `FORMATO-MAESTRO.md` 4.0.0 (R1–R33, 12 módulos, 5 perfiles).
> **Código de cátedra:** MATG1051 · **Perfil por defecto:** `clase` · **Módulos activos:** `M-TEORIA`, `M-MATEMATICAS`, `M-MERMAID`, `M-CODIGO`.
> **Validador canónico:** `qa_formato_maestro.py --materia MATDISC` (alias `--materia MATDIS`).
>
> Este archivo **no repite** las reglas R1–R33: las hereda del maestro y declara solo lo que MATDISC moldea para su propio contenido (**D1–D11**). Si una regla local y el maestro parecen chocar, manda el maestro. Vive en `Universidad/Herramientas/Mantenimiento/`, no dentro de la carpeta de la materia.
>
> **Nota de numeración:** la v1 llamaba R1–R17 a sus reglas locales y esas etiquetas chocaban con el maestro (por ejemplo, su R17 era el bloque de definición, mientras la R17 del maestro es la alineación de tablas). En la v2 las molduras locales se llaman **D1–D11**; al final hay un mapa de la v1 a la v2.

```yaml
extends: FORMATO-MAESTRO.md
modulos: [M-TEORIA, M-MATEMATICAS, M-MERMAID, M-CODIGO]
perfil_default: clase
codigo_catedra: MATG1051
flashcards_tag: discretas
```

## 1 · Qué hereda MATDISC del maestro

| Bloque | Reglas heredadas | Qué significa en MATDISC |
|---|---|---|
| Frontmatter y título | R1, R2, R23, R24 | `dg-publish: true`, `tags` con `MATG1051` + unidad + temas, un solo H1 con emoji; `version`, `changelog` y `quality` opcionales (recomendados, D9) |
| Secciones y jerarquía | R3, R29 | H2 con emoji y `---` en raíz; H1 → H2 → H3 sin saltos; las 8 canónicas del maestro en las notas `clase` y el molde local de D1–D2 |
| Callouts | R4–R9 | Todo el cuerpo dentro de callouts; título obligatorio; línea `>` en blanco tras el header; separadores internos; anidado plegable `> > [!success]-`; etiquetas en negrita |
| Metas y repaso | R10, R11, R21 | Metas con checkboxes `- [ ]`; directiva `#flashcards/discretas-uN` en raíz; tarjetas dentro del callout `🧠` con metadata SR obligatoria |
| Assets y rutas | R12, R15, R16 | Un `../` por nivel hasta `Unidad 0 - Guias y Ejercicios/…` (`../../` desde las subcarpetas de U1); PDF/PPTX **nunca** embebidos; SVG solo en `Diagramas/`; figuras PNG en `Figuras/`; nada de `_texto/`, `Contenido Extra/` ni `Herramientas/` |
| Lectura visual | R14, R20 | Pie de imagen numerado en cada figura PNG/Tabla de verdad; etiquetas `**Se lee así:**`, `**Por qué importa:**`, `**Ejemplo:**` en diagramas y visuales no intuitivos; al menos una etiqueta en callouts 📖 que no sean bibliografía |
| Tablas | R17 | Cabecera semántica, separador con alineación explícita (`:---`, `:---:`, `---:`), mínimo 2 columnas y 1 fila de datos, dentro de callout |
| Diagramas | R18, R25–R28 | Solo SVG embebido (nunca mermaid crudo); `.mmd` con cabecera `%%` línea por campo; generado con `mmdc_ligero.py`, nunca a mano; `.mmd` y `.svg` hermanos; `SVG` no obsoleto; naming canónico (D5) |
| Código y matemáticas | R19, R26, R32 | `M-MATEMATICAS` activo para LaTeX `$$ $$`; `M-CODIGO` activo para los bloques de seudocódigo de la Unidad 4; sin `M-PYTHON-IMG` (las gráficas de función van como asset matemático `.py` con `tipo: funcion-matematica`, R26) |
| Enlaces | R22, R33 | Enlaces tipados en `Conexiones` y `Seguir estudiando`; todo wikilink resuelto; enlaces externos en Markdown, sin URLs desnudas |
| Texto sano | R30, R31 | UTF-8 sin BOM, sin mojibake ni placeholders; sin HTML ni SVG inline (salvo `<!--SR:...-->`) |
| Cierre | R13 | `**Tags:**` al pie en raíz, separado del último callout por `---` y línea en blanco |

## 2 · Molduras locales de MATDISC (D1–D11)

### D1 · Esqueleto canónico de la materia (moldea R3)

Las **notas de clase** de MATDISC comparten un esqueleto editorial flexible: el maestro exige 8 secciones canónicas y la materia añade 2 secciones históricas propias (`Resumen Visual` y `Errores Comunes y Principios Lógicos`) que se conservan cuando la nota ya las tiene. Orden recomendado:

```markdown
## 🎯 Introducción
## 📐 Definiciones Formales
## <secciones temáticas: 🔵 …, 🟢 …, 🟡 …, 🧮 …, 🏛️ … >
## 📝 Ejercicios Propuestos
## 📊 Resumen Visual
## ⚠️ Errores Comunes y Principios Lógicos
## 📚 Referencias
## ✅ Metas de Aprendizaje
## 🔁 Repaso SR (flashcards)
## 🔗 Conexiones
## 🔗 Seguir estudiando
```

- **8 secciones canónicas obligatorias en `clase`:** `Introducción`, `Definiciones Formales`, `Ejercicios Propuestos`, `Metas de Aprendizaje`, `Referencias`, `Repaso SR`, `Conexiones`, `Seguir estudiando` (las exige el maestro R3 cuando `M-TEORIA` está activo).
- **2 secciones locales recomendadas:** `Resumen Visual` (mapa/tabla de cierre) y `Errores Comunes y Principios Lógicos` (trampas típicas). Si existen, llevan emoji y `---`.
- `Definiciones Formales` va **justo después** de `Introducción` con un callout de glosario (`> [!note] 📐 Definiciones clave`). Los títulos temáticos históricos como `📋 Definición Formal` **no** sustituyen la sección canónica: se conservan como sección temática y se añade la canónica.
- Las secciones históricas de ejercicios (`Ejercicios Progresivos`, `Ejercicios Resueltos del Curso`, `Ejercicios de Clase — …`, `Ejercicios Propuestos (Guía 1)`) se renombran a `## 📝 Ejercicios Propuestos`; si la nota no trae ejercicios, se redacta la sección con problemas nuevos por nivel (D7).
- `Repaso SR` va después de `Metas de Aprendizaje`; `Conexiones` y `Seguir estudiando` cierran el cuerpo; `Referencias` puede quedar antes de `Metas` (orden histórico de la materia) o al final, sin reordenar lo ya existente.
- Cada H2 lleva emoji visible y se separa de la siguiente H2 con `---` en raíz.
- No se renombran las secciones temáticas de cada lección (`🔵 Divisibilidad`, `🌉 Ciclos de Euler`, …): son propias del tema.

### D2 · Perfiles que usa la materia (moldea R3)

| Perfil | Dónde aplica en MATDISC | H2 requeridas |
|---|---|---|
| `clase` | Las 22 notas `Unidad 2…6 - …/NN - ….md` | Las 8 canónicas de D1 + temáticas |
| `clase-anidada` | Las 12 notas de `Unidad 1 - Logica y Conjuntos/{I..IV} - …/NN - ….md` | El maestro las clasifica `indice` (0 requeridas) porque la carpeta inmediata no empieza por `Unidad N`; el estándar editorial de MATDISC es el mismo de D1 |
| `guia` | Las 6 `Unidad N - …/Guía de Problemas N - Ejercicios Resueltos.md` | El maestro las clasifica `indice` y `qa_formato_matdisc.py` las trata como `guia`: conservan su esqueleto de bloques de ejercicios + `Metas de Aprendizaje` + `Resumen Visual`; no exigen las 8 canónicas |
| `indice` | Las 4 raíces (`Matemáticas Discretas.md`, `Índice de Contenido.md`, `Recursos Visuales.md`, `Bienvenida y Syllabus Matemáticas Discretas.md`) | 0; todo H2 que exista lleva emoji |

- `qa_formato_maestro.py` solo reconoce `clase` cuando la carpeta inmediata empieza por `Unidad N - ` y el archivo por `NN - `; por eso las 12 notas de U1 y las 6 guías cuentan como `indice` en el maestro.
- `qa_formato_matdisc.py` es el validador histórico de la materia (perfiles `clase` / `guia` / `indice`); sigue en 0 hallazgos y no sustituye al maestro.

### D3 · Módulos activos y lo que implican (moldea R32)

- **Activos:** `M-TEORIA` (definiciones, tablas de verdad, ejercicios, metas, flashcards), `M-MATEMATICAS` (LaTeX `$$ $$` en 854 bloques), `M-MERMAID` (152 `.mmd` → 148 `.svg`), `M-CODIGO` (seudocódigo de `Unidad 4` y de las guías).
- **Inactivos:** `M-CIRCUITOS`, `M-PYTHON-IMG`, `M-DATOS-VISUALES`, `M-PROYECTOS`, `M-DOCUMENTACION`, `M-IDIOMAS`, `M-VOCABULARIO`, `M-ETICA-PENSAMIENTO`.
- Los bloques de seudocódigo y las trazas van en fences `text` (o sin lenguaje) con `title="…"` cuando el bloque tenga etiqueta; si se usa un lenguaje real (`python`, `java`, …), R19 exige `title` y coherencia con `lang`.
- Las definiciones, leyes y tablas de verdad van en prosa, LaTeX y tablas Markdown dentro de callouts, nunca como fence de código.
- Las gráficas de función (si aparecen) usan asset `.py` con metadata R26 y `tipo: funcion-matematica`; `M-MATEMATICAS` las habilita.

### D4 · Lecturas visuales, pies de imagen y bloque de definición (moldea R14, R15 y R20)

1. **Pie de imagen numerado** (R20): toda figura rastreable (PNG de `Figuras/`, tablas de verdad generadas) lleva inmediatamente después del embed `**Pie de imagen:**` con lista `1. **Elemento:** …`.
2. **Etiquetas de lectura** (R14):
   - Diagrama SVG (nuevo o no intuitivo): `**Se lee así:**`, `**Por qué importa:**` y `**Ejemplo:**`.
   - Figura PNG didáctica o tabla de verdad: `**Se lee así:**` + `**Por qué importa:**` (el Pie de imagen no exime de la lectura).
   - Callout 📖 que no sea bibliografía: al menos una etiqueta de lectura; los callouts `> [!quote] 📖 Fuentes consultadas` son bibliografía y no la necesitan.
3. **Bloque de definición canónico** (hereda la R17 local de la v1): un callout cuyo título empieza por `Definición`/`Definiciones`:
   - nombra el objeto (`Definición — Negación`, no `Definición` a secas);
   - si hay fórmula, va **arriba** (`**Fórmula:**` o `$$`);
   - toda tabla de verdad lleva su **figura PNG encima** (generada con `gen_tablas_verdad.py`, sin editar a mano) y la tabla Markdown debajo como respaldo;
   - incluye lectura y ejemplo (`**Ejemplo:**`);
   - no contiene callouts anidados (se aplanan a texto o se eliminan).
   - La excepción de R20 para callouts 📖 con emoji aplica solo a capturas de material de clase, que en MATDISC no existen: aquí toda figura se lee.
4. **Renumeración de tablas de verdad:** si se edita una tabla, se regenera su figura (`gen_tablas_verdad.py`) y se valida con `qa_figuras_tabla_verdad.py`; el PNG debe coincidir píxel a píxel.

### D5 · Naming y catálogo de diagramas de MATDISC (moldea R27 y R28)

Patrón canónico para diagramas:

```text
dis-uX-YY-NN-<tipo>.mmd
dis-uX-YY-NN-<tipo>.svg
```

- `dis` = Matemáticas Discretas · `uX` = unidad 1–6 · `YY` = **número de la nota** (`01`, `02`, …) · `NN` = correlativo del diagrama según su orden de aparición en la nota (`01`, `02`, …).
- `YY` debe coincidir con el número del archivo de nota y `uX` con la unidad; el validador reporta `R27-naming-nota` cuando no coincide.
- Los diagramas de notas raíz o material general usan `dis-u0-00-NN-<tipo>`.
- La fuente `.mmd` lleva la cabecera obligatoria R18 (`version`, `author`, `date`, `description`, `generator`) con una línea `%%` por campo; `generator: "mmdc_ligero.py"` y `date` en `YYYY-MM-DD`.
- Render y verificación: `mmdc_ligero.py` → re-render y comparación con `verifica_mmd.py`; el `.svg` debe ser más reciente que su `.mmd` (R28).

| Sufijo | Qué es | Mermaid |
|---|---|---|
| `-graph` | panorama, cadena de pasos, comparación o mapa conceptual | `flowchart` |
| `-flow` | algoritmo, procedimiento o decisión | `flowchart` |

- En MATDISC los diagramas son **flowcharts** (no se usan `mindmap`, `classDiagram` ni `sequenceDiagram`).
- Migración pendiente: los 148 SVG actuales numeran `YY` con la secuencia histórica de lecciones (u1-03 en la nota 01, p. ej.); al migrar se renumeran por nota y se actualizan los embeds de cada `.md` en el mismo commit.

### D6 · Flashcards SR de la materia (moldea R11 y R21)

```markdown
## 🔁 Repaso SR (flashcards)

#flashcards/discretas-uN

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Pregunta?::Respuesta. <!--SR:!2027-02-15,1,250-->
```

- Directiva local: `#flashcards/discretas-uN` (`u1`…`u6`) fuera del callout, **una sola vez** por nota. Es el tag real que ya usan las 16 notas con repaso (`discretas-u1` en U1, `discretas-u2` en U2); el `matdisc-uN` que mencionaba la v1 queda superado.
- Cada tarjeta: `- Pregunta::Respuesta` dentro del callout `🧠` con metadata SR `<!--SR:!YYYY-MM-DD,intervalo,facilidad-->` obligatoria (R21; 75 tarjetas existentes aún sin metadata).
- Volumen sugerido: 6–10 tarjetas por nota de clase, centradas en definiciones, propiedades y criterios de decisión.

### D7 · Ejercicios y metas por nivel (moldea R8 y R10)

- **Ejercicios:** los `## 📝 Ejercicios Propuestos` de cada nota agrupan problemas por nivel (`Nivel 1 — Básico`, `Nivel 2 — Intermedio`, `Nivel 3 — Avanzado`) y cada ejercicio con su solución en callout anidado plegable `> > [!success]- ✅ Solución`.
- **Guías de Problemas:** conservan su formato de cuaderno resuelto `> [!example] ✏️ Ejercicio N` + `> > [!success]- ✅ Solución`; en las notas, los `> >` sueltos sin callout (`R8-doble-gt-sin-callout`, estado actual 129 en 4 notas) se convierten en contenido plano o en callout anidado según corresponda.
- **Metas:** tres callouts `> [!note] Nivel Básico`, `Nivel Intermedio` y `Nivel Avanzado` dentro de `## ✅ Metas de Aprendizaje`, cada meta como checkbox `- [ ]` en primera persona (`Explico…`, `Clasifico…`, `Resuelvo…`).
- Los bloques de conexiones (`> [!quote] 🔗 Conexiones`, `Previo/Siguiente`) van bajo su H2 `## 🔗 Conexiones` o `## 🔗 Seguir estudiando`, nunca colgados dentro de `Metas` (si no, R10 los lee como metas sin checkbox).

### D8 · Material de clase en PDF y figuras (moldea R12 y R15)

- Los **43 PDF** de la materia (14 guías, 6 lecciones, 5 talleres, 17 exámenes, 1 material de clase) y el DOCX de guía se **enlazan** con alias legible y emoji 📎 (`[[…/Guía de problemas 2.pdf|📎 Guía 2]]`), nunca se embeben: el maestro R12 marca cualquier embed `.pdf/.docx/.pptx` como `R12-clase-embebida` (H).
- La excepción histórica de la v1 (permitir embed de PDF en el índice y en las guías) queda **anulada** por el maestro; afecta a 40 embeds en 7 archivos.
- Rutas: desde una nota de unidad `../Unidad 0 - Guias y Ejercicios/...`; desde una nota de U1 en subcarpeta o desde una guía `../../Unidad 0 - Guias y Ejercicios/...`.
- Figuras raster en `Unidad 0 - Guias y Ejercicios/Figuras/` con nombre temático (`venn-2-conjuntos.png`, `tabla-verdad-….png`); diagramas en `.../Diagramas/`.
- Nunca se referencian `_texto/`, `Contenido Extra/`, `Herramientas/`, `site/`, `Reportes/` ni `SVG-Pipeline/`.

### D9 · Frontmatter de calidad y versionado (moldea R23 y R24)

Aunque el maestro los declara opcionales, en MATDISC se recomienda adoptarlos al revisar una nota:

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
    - Lógica proposicional básica
```

- `version` SemVer; `changelog` con `v`, `date` y `changes`; `quality` con `read_time_min` (minutos), `difficulty` (1–5), `completeness` (0.00–1.00) y `prerequisites` (lista).

### D10 · Figuras y assets matemáticos (moldea R25 y R26)

- Todo SVG embebido tiene fuente hermana: `.mmd` (Mermaid) o `.py` con metadata R26 solo si es gráfica de función matemática.
- Las tablas de verdad se generan con `Universidad/Herramientas/Mantenimiento/gen_tablas_verdad.py` y se auditan con `qa_figuras_tabla_verdad.py`; la tabla Markdown de la nota es la fuente única de verdad.
- Prohibido SVG dibujado a mano o por script ad hoc sin fuente y metadata.

### D11 · Referencias, enlaces y cierre (moldea R22, R33 y R13)

- `## 📚 Referencias` reúne las fuentes en callout `> [!quote] 📖 Fuentes consultadas` con numeración IEEE; puede ir antes de `Metas` (orden histórico de la materia).
- Todos los wikilinks de `Conexiones` y `Seguir estudiando` llevan tipo: `[[destino|tipo:referencia|Alias]]`. Tipos válidos (R22): `definición`, `ejemplo`, `ejercicio`, `referencia`, `prerequisito`, `ver_también`, `ampliación` (y sus variantes sin tilde).
- Enlaces internos de las guías y del índice también se validan (R33): deben resolver a una nota o asset existente o ser URL Markdown; nada de URLs desnudas.
- `**Tags:** #MATG1051 #unidadN …` al pie en raíz, separado del último callout por `---` y línea en blanco (R13).

## 3 · Trazabilidad de las molduras

| Moldura | Regla del maestro que moldea | Verificación |
|---|---|---|
| D1 | R3 | `R3-seccion-falta`, `R3-sin-separador`, `R3-h2-emoji` |
| D2 | R3 | `perfil_nota` en `qa_formato_maestro.py` + `qa_formato_matdisc.py` histórico |
| D3 | R19, R26, R32 | `R19-snippet-sin-title`, `R19-lang-incoherente`, `MOD-*` |
| D4 | R14, R17, R20 | `R14-embed-sin-explicacion`, `R20-falta`, `R20-formato` + `qa_formato_matdisc.py` (bloque de definición) + `qa_figuras_tabla_verdad.py` |
| D5 | R18, R27, R28 | `R27-naming`, `R27-naming-nota`, `R18-campos-faltantes`, `R28-svg-obsoleto`, `R25-*` |
| D6 | R11, R21 | `R11-sin-directiva`, `R21-sr-metadata` |
| D7 | R8, R10 | `R8-doble-gt-sin-callout`, `R10-metas-checkbox` |
| D8 | R12, R15, R16 | `R12-clase-embebida`, `R12-ruta-profundidad`, `R12-embed-rota`, `R12-ajeno` |
| D9 | R23, R24 | informativo (sin hallazgo) |
| D10 | R25, R26 | `R25-*`, `R26-*` |
| D11 | R13, R22, R33 | `R13-tags-final`, `R22-sin-tipo`, `R22-tipo-invalido`, `R33-*` |

## 4 · Mapa de la v1 (R1–R17) a la v2 (D1–D11)

| v1 | Regla local | Dónde vive en la v2 |
|---|---|---|
| R1 | Frontmatter | Heredada (maestro R1) |
| R2 | H1 con emoji | Heredada (maestro R2) |
| R3 | Secciones, emoji, `---` y perfiles | D1 y D2 (más las 8 canónicas del maestro) |
| R4–R9 | Callouts, título, `>`, separadores, anidado, etiquetas | Heredadas (maestro R4–R9) |
| R10 | Metas con checkboxes | D7 |
| R11 | Flashcards SR | D6 |
| R12 | Rutas, `.mmd` hermano, PDF y material ajeno | D8 y D10 (PDF ya no se embebe) |
| R13 | Tags al pie | D11 |
| R14 | Lecturas visuales | D4 |
| R15 | No aplica (no hay decks) | D8 (material de clase enlazado) |
| R16 | Nada de material ajeno | D8 |
| R17 | Bloque de definición canónico | D4.3 |
| — | Tablas de verdad (figura + tabla) | D4.3 y D10 |
| — | Naming de diagramas (`dis-uX-YY-NN-tipo`) | D5 |

## 5 · Receta de producción para una nota de MATDISC

1. **Esqueleto** de D1 con `---` entre H2 (R2, R3).
2. **Callouts** con título y línea `>` en blanco; contenido dentro de callouts (R4–R9).
3. **Definiciones y temáticas**: LaTeX `$$ $$`, tablas con alineación explícita, bloque de definición canónico (D4, R17).
4. **Diagramas**: `.mmd` con cabecera `%%` → `mmdc_ligero.py` → verificación → embed SVG + etiquetas de lectura (R14, R18, R25–R28, D5).
5. **Figuras PNG y tablas de verdad**: `gen_tablas_verdad.py` / figuras temáticas → embed + `**Se lee así:**` + `**Pie de imagen:**` numerado (D4, R14, R20).
6. **Ejercicios y metas** por nivel (R8, R10, D7).
7. **Repaso SR**: directiva `#flashcards/discretas-uN` + callout `🧠` con metadata (R11, R21, D6).
8. **Cierre**: `Conexiones` y `Seguir estudiando` tipados (R22, D11), `Referencias`, `**Tags:**` al pie (R13).
9. **Material de clase**: enlazar PDF con alias 📎, nunca embeber (D8).
10. **Auditar** hasta 0 hallazgos con `qa_formato_maestro.py --materia MATDISC` y `qa_formato_matdisc.py`; confirmar UTF-8 sin BOM (R30).

## 6 · Cómo se audita

```bash
# Materia completa (carga este contrato: módulos, perfil y código de cátedra)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --materia MATDISC --detalle

# Nota única con detalle y modo estricto
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" \
  --solo "Universidad/3er Semestre/Matemáticas Discretas/Unidad 3 - Números y Conteo/01 - Divisibilidad y Números Primos.md" \
  --detalle --estricto

# Validador histórico de la materia (perfiles propios y bloque de definición)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_matdisc.py"

# Figuras de tablas de verdad
py -3.12 "Universidad/Herramientas/Mantenimiento/gen_tablas_verdad.py"
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_figuras_tabla_verdad.py"
```

- **Validador canónico:** `qa_formato_maestro.py` (R1–R33 + molduras que tienen verificación automática).
- `qa_formato_matdisc.py` es el validador histórico de la materia: comprueba el estándar previo de 17 reglas locales y sigue en 0 hallazgos; no sustituye al maestro.
- Severidades: **H** (rompe lectura/publicación), **W** (desviación de formato), **I** (informativa). `--estricto` hace fallar también los W.

## 7 · Estado actual (2027-01-01)

> [!info] 🧭 Punto de partida de la migración a maestro v4
> La auditoría canónica de la materia (44 `.md`) reporta **1226 hallazgos**: **H = 169**, **W = 1057**. Histograma: R17 alineación 234 · R18 campos `.mmd` 149 · R28 SVG obsoleto 148 · R8 `> >` suelto 129 (H) · R27 naming-nota 112 · R3 secciones canónicas 88 · R17 separador 75 · R21 metadata SR 75 · R22 enlaces sin tipo 65 · R20 Pie de imagen 50 · R12 PDF embebido 40 (H) · R33 wikilink roto 16 · R33 enlace roto 14 · R10 metas checkbox 9 · R14 embed sin lectura 9 · R5 tipo de callout inválido 5 · R27 naming 3 · R33 URL desnuda 2 · R7 callouts pegados 2 · R30 placeholder 1.

> [!warning] ⏳ Deuda heredada de la etapa anterior al maestro v4
> `qa_formato_matdisc.py` (histórico) permanece en **0 hallazgos** en las 44 notas. La migración al maestro v4 se cierra por bloques: contrato → pase mecánico (R17 alineación/separadores, R5, R7, R8, R22, R30, R33, R10) → assets (R18 cabeceras, R27 renumeración por nota, R28 regeneración, R20 pies, R12 PDF a enlaces) → R3 secciones canónicas en las 22 notas `clase` (y las 12 de U1) → R14 lecturas faltantes y R21 metadata SR → validación final a 0 en ambos validadores.

## Nota de ubicación

Este contrato **no** vive en `3er Semestre/Matemáticas Discretas/`: es una herramienta de auditoría y el sitio no publica la carpeta `Mantenimiento/`. Vive en `Universidad/Herramientas/Mantenimiento/`, junto a `FORMATO-MAESTRO.md`, `qa_formato_maestro.py` y su hermano histórico `qa_formato_matdisc.py`.
