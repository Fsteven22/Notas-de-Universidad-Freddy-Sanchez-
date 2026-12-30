---
dg-publish: false
tags: [propuesta, maestro, reglas-nuevas, modulos-nuevos, revision]
---

# 📋 PROPUESTA: Extensión MAESTRO — R17–R24 + 6 Módulos Nuevos

> **Estado:** En revisión — **no integrado aún al MAESTRO**.
> **Objetivo:** Que revises regla por regla y módulo por módulo, y me digas: ✅ queda, ❌ quita, ✏️ modifica, ➕ añade.

---

## 📌 Índice rápido

| Sección | Qué contiene |
|---|---|
| [6 Módulos Nuevos](#6-módulos-nuevos-para-el-maestro) | M-VOCABULARIO, M-CIRCUITOS, M-DATOS-VISUALES, M-PROYECTOS, M-ETICA-PENSAMIENTO, M-DOCUMENTACION |
| [8 Reglas Nuevas R17–R24](#8-reglas-nuevas-r17r24) | R17 Tablas semánticas, R18 Versionado diagramas, R19 Metadata snippets, R20 Capturas anotadas, R21 Flashcards SR, R22 Enlaces tipados, R23 Métricas, R24 Versionado notas |
| [Checklist de revisión](#checklist-de-revisión-para-ti) | Tu plantilla para responder |

---

## 6 MÓDULOS NUEVOS PARA EL MAESTRO

### M-VOCABULARIO
**Activa en:** Inglés MOOC, Inglés Técnico, Academic Writing, Comunicación Efectiva, Comunicación Técnica
```yaml
M-VOCABULARIO:
  columnas_obligatorias: [Palabra, IPA, Significado, Ejemplo, Contexto]
  flashcards: bilingües (Q=palabra, A=traducción+contexto+IPA)
  pronunciacion: IPA entre /.../
  diagramas: sufijos -mind (gramática), -flow (procesos comunicativos)
  tablas_en_callout: obligatorio
```
**¿De dónde sale?** Inglés MOOC (A1-A2), Inglés Técnico, Academic Writing, Comunicación Efectiva, Comunicación Técnica — todas usan tablas vocabulario + flashcards bilingües + IPA + mindmaps/flowcharts.

---

### M-CIRCUITOS
**Activa en:** Fundamentos de Electricidad, DSW (lógica digital), Algoritmos (circuitos lógicos)
```yaml
M-CIRCUITOS:
  diagramas: circuitikz / draw.io → SVG, sufijo -circuit, -timing, -truth
  tablas_verdad: en callout, columnas [Entradas | Salida | Explicación]
  simulaciones: capturas de Falstad/Logisim → PNG en Archivos/Circuitos/
  notacion: LaTeX para fórmulas (Ley de Ohm, Kirchhoff, Boole)
  sufijos_nuevos: -circuit, -timing, -truth, -fsm
```
**¿De dónde sale?** Fundamentos de Electricidad, DSW (lógica digital), Algoritmos (circuitos lógicos) — diagramas de compuertas, tablas de verdad, diagramas de temporización, máquinas de estados finitos.

---

### M-DATOS-VISUALES
**Activa en:** Estructuras de Datos, Algoritmos, Bases de Datos II, DSW, Gestión de Proyectos
```yaml
M-DATOS-VISUALES:
  diagramas_mermaid: graph TD (árboles), flowchart (algoritmos), stateDiagram (autómatas)
  animaciones_paso_a_paso: capturas secuenciales PNG → Archivos/Animaciones/
  sufijos_nuevos: -tree, -heap, -graph-algo, -queue, -stack, -hash
  complejidad_visual: tablas Big-O en callout con columnas [Operación | Mejor | Promedio | Peor | Espacio]
  annotate_code: snippets con comentarios de complejidad por línea
```
**¿De dónde sale?** Estructuras de Datos (árboles, heaps, grafos), Algoritmos (paso a paso), BD II (índices), DSW (diagramas de clases/estados), Gestión Proyectos (diagramas de Gantt/burndown).

---

### M-PROYECTOS
**Activa en:** Gestión de Proyectos/Agile, DSW, Programación Web, Comunicación Técnica
```yaml
M-PROYECTOS:
  diagramas: C4 (contexto/contenedor/componente/código), flowchart (Scrum flow), gantt (cronogramas)
  artefactos_agile: user story map, burndown chart, velocity chart → PNG en Archivos/Agile/
  plantillas: Definition of Ready/Done, retrospective format, sprint planning checklist
  sufijos_nuevos: -scrum, -kanban, -burndown, -storymap, -retro
  tabs_arquitectura: C4Context / C4Container / C4Component / C4Code
```
**¿De dónde sale?** Gestión Proyectos/Agile (Scrum/Kanban), DSW (arquitectura C4), Programación Web (despliegue), Comunicación Técnica (documentación de proyectos).

---

### M-ETICA-PENSAMIENTO
**Activa en:** Ética Profesional, Pensamiento Crítico, Bienestar y Salud Mental
```yaml
M-ETICA-PENSAMIENTO:
  frameworks: decision_tree (ética), argument_map (argumentación), fallacy_taxonomy (pensamiento crítico)
  diagramas: mindmap (valores), flowchart (proceso decisión ética), graph (mapa falacias)
  plantillas: ethical_decision_checklist, fallacy_identification_template, habit_tracker
  sufijos_nuevos: -ethics, -fallacy, -argument, -habit, -wellness
  tablas: [Falacia | Definición | Ejemplo | Contraejemplo | Cómo evitar]
```
**¿De dónde sale?** Ética Profesional (árboles de decisión), Pensamiento Crítico (taxonomía falacias, mapas de argumentos), Bienestar (habit trackers, wellness wheels).

---

### M-DOCUMENTACION
**Activa en:** Comunicación Técnica, Academic Writing, Programación Web, DSW
```yaml
M-DOCUMENTACION:
  plantillas: README.md, ADR.md, RFC.md, API_SPEC.md, CHANGELOG.md
  diagramas: C4, sequenceDiagram (API flows), ER (data model), deployment
  especificaciones: OpenAPI/Swagger snippets, GraphQL schema, AsyncAPI
  sufijos_nuevos: -readme, -adr, -api, -changelog, -deployment
  validacion: markdownlint, markdown-link-check, broken-link-checker
```
**¿De dónde sale?** Comunicación Técnica (documentación técnica), Academic Writing (paper structure), Programación Web (API docs, OpenAPI), DSW (ADR, arquitectura).

---

## 8 REGLAS NUEVAS R17–R24

---

### R17 · Tablas con cabecera semántica
**Severidad:** W
**Qué valida:** Toda tabla markdown debe tener:
1. Primera fila = cabecera semántica (nombres de columna descriptivos)
2. Segunda fila = separador con alineación explícita: `:---` (izq), `:---:` (centro), `---:` (der)
3. Mínimo 2 columnas, 2 filas de datos

**Ejemplo válido:**
```markdown
| Falacia | Definición | Ejemplo | Contraejemplo | Cómo evitar |
|:---|:---|:---|:---|:---|
| Ad Hominem | Atacar a la persona | "Eres tonto, tu argumento es falso" | Criticar el argumento, no a la persona | Enfocarse en premisas/conclusión |
```

**¿De dónde sale?** Tablas de vocabulario, falacias, tablas de verdad, tablas Big-O, ética — todas necesitan header semántico y alineación para render correcto en sitio.

---

### R18 · Diagramas versionados
**Severidad:** W
**Qué valida:** Cada archivo `.mmd` debe llevar cabecera YAML al inicio:
```mermaid
%%
version: "1.2"
author: "usuario"
date: "2026-12-30"
description: "Diagrama ER para sistema de matrícula"
tags: [er, matricula, u2]
%%
erDiagram
    ESTUDIANTE ||--o{ MATRICULA : "cursa"
```

**Validador verifica:**
- Existe cabecera `%% ... %%` al inicio
- Campos obligatorios: `version`, `author`, `date`
- `version` sigue semver (major.minor.patch)
- `date` formato YYYY-MM-DD

---

### R19 · Snippets con metadata
**Severidad:** W
**Qué valida:** Fences de código con metadata estructurada:
````markdown
```python title="matricula.py" line="10" highlight="3-5,12" lang="python"
def matricular(estudiante_id, materia_id):
    # línea 10
    if not existe(estudiante_id):
        raise ValueError("Estudiante no existe")  # highlight
    ...
```
````

**Campos soportados:**
| Campo | Qué hace | Ejemplo |
|---|---|---|
| `title` | Nombre archivo (se muestra en UI) | `title="matricula.py"` |
| `line` | Número línea inicial | `line="10"` |
| `highlight` | Líneas resaltadas (rango o lista) | `highlight="3-5,12"` |
| `lang` | Lenguaje (override) | `lang="python"` |

**Validador verifica:** Si hay `title`, debe ser string no vacío; `highlight` parsea rangos `a-b` y números sueltos.

---

### R20 · Capturas anotadas
**Severidad:** W
**Qué valida:** Capturas PNG con overlay de números/flechas → caption referencia los números.

**Formato caption:**
```markdown
> ![[../Archivos/Circuitos/timing-u1-01-01-capture.png]]
>
> **Caption:** 1=Clock rising edge  2=Setup time (t<sub>su</sub>)  3=Hold time (t<sub>h</sub>)  4=Data valid window
```

**Validador verifica:**
- Si PNG tiene overlay visible (detectado por heurística: bordes rojos/azules, números superpuestos) → exige caption con formato `**Caption:** 1=... 2=...`
- Cada número en caption debe tener descripción no vacía

**¿De dónde sale?** Circuitos (diagramas de temporización), Estructuras datos (paso a paso inserción en árbol), Agile (burndown charts con hitos numerados).

---

### R21 · Flashcards con metadata SR
**Severidad:** W
**Qué valida:** Flashcards con metadata de Spaced Repetition embebida:
```markdown
- ¿Qué es Ad Hominem?::Atacar a la persona en lugar del argumento <!--SR:!2026-12-30,1,250-->
- Fórmula Ley de Ohm::V = I × R <!--SR:!2026-12-30,3,270-->
```

**Formato metadata (estándar Obsidian SR):**
```
<!--SR:!YYYY-MM-DD,intervalo_días,factor_facilidad-->
```
- `YYYY-MM-DD` = fecha próxima revisión
- `intervalo_días` = días hasta próxima revisión
- `factor_facilidad` = 130-300 (default 250)

**Validador verifica:**
- Si flashcard tiene `<!--SR:...-->` → valida formato regex `^!\\d{4}-\\d{2}-\\d{2},\\d+,\\d+$`
- Advierte si flashcard sin metadata SR (recomendado para materias con SR activo)

---

### R22 · Enlaces internos tipados
**Severidad:** W
**Qué valida:** Wikilinks con tipo semántico explícito:
```markdown
[[nota.md#sección|tipo:definición|alias]]
[[ejercicio.md|tipo:ejercicio|Práctica 3]]
[[referencia.md|tipo:referencia|Paper original]]
[[prerequisito.md|tipo:prerequisito|Fundamentos de POO]]
```

**Tipos válidos:** `definición`, `ejemplo`, `ejercicio`, `referencia`, `prerequisito`, `ver_también`, `ampliación`

**Validador verifica:**
- Si wikilink tiene `|tipo:...|` → tipo ∈ lista válida
- Recomienda tipar enlaces en secciones `## 🔗 Conexiones` y `## 🔗 Seguir estudiando`

---

### R23 · Métricas de calidad por nota (opcional)
**Severidad:** — (informativa, no falla)
**Qué propone:** Frontmatter opcional con métricas:
```yaml
---
dg-publish: true
tags: [CCPG1045, dsw, analisis]
quality:
  read_time_min: 15          # tiempo estimado lectura (min)
  difficulty: 3              # 1=fácil .. 5=experto
  completeness: 0.92         # 0.0-1.0 (qué tan completa está)
  prerequisites:             # prerequisitos explícitos
    - CCPG1044 (POO)
    - CCPG1046 (Electricidad)
---
```

**Uso:** Dashboard de calidad del vault, filtros por dificultad/tiempo, alertas de notas incompletas.

---

### R24 · Versionado de notas (opcional)
**Severidad:** — (informativa)
**Qué propone:** Frontmatter con versionado semántico + changelog:
```yaml
---
dg-publish: true
tags: [CCPG1045, dsw, analisis]
version: "1.3.0"
changelog:
  - v: "1.3.0"
    date: "2026-12-30"
    changes: "Añadido diagrama C4 nivel contenedor; actualizado ADR-003"
  - v: "1.2.1"
    date: "2026-12-15"
    changes: "Fix en naming diagrama ER; añadida tabla verdad"
  - v: "1.0.0"
    date: "2026-11-01"
    changes: "Versión inicial publicada"
---
```

**Uso:** Materias vivas (Web, Agile, SQL Avanzado, DSW) — trazabilidad de cambios, rollback semántico, dashboard de actualizaciones.

---

## CHECKLIST DE REVISIÓN PARA TI

> Copia esta tabla, edita la columna **Tu veredicto** y devuélvemela.

| Item | Tipo | Tu veredicto (✅/❌/✏️/➕) | Comentario |
|---|---|---|---|
| **M-VOCABULARIO** | Módulo |  |  |
| **M-CIRCUITOS** | Módulo |  |  |
| **M-DATOS-VISUALES** | Módulo |  |  |
| **M-PROYECTOS** | Módulo |  |  |
| **M-ETICA-PENSAMIENTO** | Módulo |  |  |
| **M-DOCUMENTACION** | Módulo |  |  |
| **R17** Tablas semánticas | Regla |  |  |
| **R18** Diagramas versionados | Regla |  |  |
| **R19** Snippets metadata | Regla |  |  |
| **R20** Capturas anotadas | Regla |  |  |
| **R21** Flashcards SR metadata | Regla |  |  |
| **R22** Enlaces tipados | Regla |  |  |
| **R23** Métricas nota | Regla |  |  |
| **R24** Versionado nota | Regla |  |  |

---

## 🗂️ Próximos pasos si apruebas

1. **Integro al `FORMATO-MAESTRO.md`** (añado 6 módulos + R17–R24)
2. **Creo 15 `FORMATO-<MATERIA>.md`** heredando del MAESTRO con sus `modulos: [...]`
3. **Actualizo `qa_formato_maestro.py`** para resolver nuevos módulos + validar R17–R24
4. **Genero 15 notas "01" de referencia** aplicando contratos
5. **Auditoría completa** → 0 hallazgos → commit + push

---

## 💬 Tu turno

Edita la tabla **Checklist de revisión** arriba con tus veredictos y devuélvemela. Yo integro lo aprobado y descartamos lo rechazado.

> **Nota:** Si quieres ver ejemplos concretos de cómo se vería cada regla en una nota real, dime y genero 1-2 notas de prueba.