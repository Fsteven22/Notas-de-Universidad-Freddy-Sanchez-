---
dg-publish: false
tags: [propuesta, maestro, reglas-nuevas, modulos-nuevos, revision]
---

# 📋 PROPUESTA: Extensión MAESTRO — R17–R24 + 6 Módulos Nuevos

> [!info] 📖 Estado
> **En revisión** — no integrado aún al MAESTRO.
> **Objetivo:** Revisar regla por regla y módulo por módulo con ejemplos concretos, y decir: ✅ queda, ❌ quita, ✏️ modifica, ➕ añade.

> [!warning] ⚠️ Cambios clave en esta versión
> - **M-VOCABULARIO**: Flashcards SR y mindmap **dentro** del callout (distribuir `>` entre header y contenido)
> - **M-CIRCUITOS**: Fórmula principal en `$$ $$` centrada; tabla de verdad **dentro** del callout (header + contenido unidos); **"Caption" → "Pie de imagen"**
> - **R18**: Cabecera `%% ... %%` **fuera** del bloque mermaid (fix: "No diagram type detected")
> - **Terminología unificada**: "Caption" → **"Pie de imagen"**

---

## 🎯 Checklist de revisión

> Edita la columna **Tu veredicto** y devuélvemela.

| Item | Tipo | Tu veredicto (✅/❌/✏️/➕) | Comentario |
|---|---|---|---|
| **M-VOCABULARIO** | Módulo |  |  |
| **M-CIRCUITOS** | Módulo |  |  |
| **M-DATOS-VISUALES** | Módulo |  |  |
| **M-PROYECTOS** | Módulo |  |  |
| **M-ETICA-PENSAMIENTO** | Módulo |  |  |
| **M-DOCUMENTACION** | Módulo |  |  |
| **R17** Tablas semánticas | Regla |  |  |
| **R18** Diagramas versionados (fix mermaid) | Regla |  |  |
| **R19** Snippets metadata | Regla |  |  |
| **R20** Pie de imagen | Regla |  |  |
| **R21** Flashcards SR metadata | Regla |  |  |
| **R22** Enlaces tipados | Regla |  |  |
| **R23** Métricas nota | Regla |  |  |
| **R24** Versionado nota | Regla |  |  |

---

## 📦 6 MÓDULOS NUEVOS — CON EJEMPLOS CONCRETOS (.MD REAL)

---

### M-VOCABULARIO

> [!info] 💡 Qué activa
> Inglés MOOC, Inglés Técnico, Academic Writing, Comunicación Efectiva, Comunicación Técnica.

> [!note] 📋 Vocabulario — Unit 1: Basic Greetings
>
> | Palabra | IPA | Significado | Ejemplo | Contexto |
> |:---|:---|:---|:---|:---|
> | **Hello** | /həˈloʊ/ | Hola | *Hello, how are you?* | Formal / Neutral |
> | **Hi** | /haɪ/ | Hola (informal) | *Hi there!* | Informal / Amigos |
> | **Good morning** | /ɡʊd ˈmɔːrnɪŋ/ | Buenos días | *Good morning, everyone!* | Antes de 12:00 |
> | **How are you?** | /haʊ ɑːr juː/ | ¿Cómo estás? | *How are you today?* | Pregunta estándar |
>
> #flashcards/ingles-u1
>
> > [!note] 🧠 Repasa con Spaced Repetition
> > - **Hello**::/həˈloʊ/ — Hola (formal/neutral) — *Hello, how are you?* <!--SR:!2026-12-30,1,250-->
> > - **Hi**::/haɪ/ — Hola (informal) — *Hi there!* <!--SR:!2026-12-30,1,250-->
> > - **Good morning**::/ɡʊd ˈmɔːrnɪŋ/ — Buenos días — *Good morning, everyone!* <!--SR:!2026-12-30,1,250-->
> > - **How are you?**::/haʊ ɑːr juː/ — ¿Cómo estás? — *How are you today?* <!--SR:!2026-12-30,1,250-->
>
> > [!tip] 💡 Mindmap — Gramática: Saludos
> > ![[../Archivos/Inglés/ingles-u1-01-01-mindmap.svg]]
> >
> > **Pie de imagen:** Mapa mental: categorías de saludos (formales, informales, por hora del día).

**Qué aporta el módulo (M-VOCABULARIO):**
- Tabla vocabulario con columnas fijas: `Palabra | IPA | Significado | Ejemplo | Contexto` (R17)
- Flashcards bilingües con metadata SR **dentro** del callout (R21)
- Pronunciación en IPA entre `/.../`
- Mindmap/flowchart para gramática (sufijos `-mind`, `-flow`) **dentro** del callout
- Tablas obligatoriamente en callout (R4 + R17)

---

### M-CIRCUITOS

> [!info] 💡 Qué activa
> Fundamentos de Electricidad, DSW (lógica digital), Algoritmos (circuitos lógicos).

> [!note] 📋 Definición — Ley de Ohm
>
> $$V = I \times R$$
>
> - **V** = Voltaje (Voltios, V)
> - **I** = Corriente (Amperios, A)
> - **R** = Resistencia (Ohmios, Ω)
>
> > [!example] 🎯 Tabla de verdad — Compuerta AND
> > | Entradas | Salida | Explicación |
> > |:---|:---:|:---|
> > | A=0, B=0 | 0 | Ninguna entrada activa |
> > | A=0, B=1 | 0 | Solo B activa |
> > | A=1, B=0 | 0 | Solo A activa |
> > | A=1, B=1 | 1 | Ambas activas → salida alta |
>
> > [!tip] 💡 Diagrama — Circuito serie/paralelo
> > ![[../Archivos/Circuitos/electricidad-u1-01-01-circuit.svg]]
> >
> > **Pie de imagen:** 1=Fuente  2=Resistencia R1  3=Resistencia R2  4=Amperímetro (serie)  5=Voltímetro (paralelo)
>
> > [!note] 📋 Simulación — Falstad
> > ![[../Archivos/Circuitos/electricidad-u1-01-02-simulation.png]]
> >
> > **Pie de imagen:** 1=Fuente DC 5V  2=Resistencia 100Ω  3=LED  3=Corriente 20mA  5=Caída tensión 2V

**Qué aporta el módulo (M-CIRCUITOS):**
- Fórmula principal en `$$ $$` centrada (Ley de Ohm, Kirchhoff, Boole)
- Tablas de verdad **dentro** del callout: header + contenido unidos (R17)
- Diagramas circuitikz/draw.io → SVG con sufijos `-circuit`, `-timing`, `-truth`, `-fsm` (R18 fix)
- Capturas de simulador (Falstad/Logisim) con **Pie de imagen** numerado (R20)
- Notación LaTeX para fórmulas

---

### M-DATOS-VISUALES

> [!info] 💡 Qué activa
> Estructuras de Datos, Algoritmos, Bases de Datos II, DSW, Gestión de Proyectos.

> [!note] 📋 Definición — Árbol Binario de Búsqueda (BST)
>
> Propiedad: $\forall$ nodo $n$, clave(izq) < clave(n) < clave(der)
>
> > [!note] 📋 Inserción paso a paso — `insert(7)` en BST
> >
> > ![[../Archivos/Animaciones/edd-u1-01-01-insert-step1.png]]
> >
> > **Pie de imagen:** 1=Raíz (10)  2=7 < 10 → va a izquierda  3=Nodo 5  4=7 > 5 → va a derecha  5=Nuevo nodo 7 insertado
> >
> > ![[../Archivos/Animaciones/edd-u1-01-02-insert-step2.png]]
> >
> > **Pie de imagen:** 1=Árbol resultante  2=Inorder: 5, 7, 10  3=Altura: 2  4=Balanceado ✓
>
> > [!note] 📋 Complejidad — Operaciones BST
> >
> > | Operación | Mejor | Promedio | Peor | Espacio |
> > |:---|:---:|:---:|:---:|:---:|
> > | Búsqueda | $O(1)$ | $O(\log n)$ | $O(n)$ | $O(1)$ |
> > | Inserción | $O(1)$ | $O(\log n)$ | $O(n)$ | $O(1)$ |
> > | Eliminación | $O(1)$ | $O(\log n)$ | $O(n)$ | $O(1)$ |
> > | Recorrido | $O(n)$ | $O(n)$ | $O(n)$ | $O(h)$ |
> >
> > **Pie de imagen:** Tabla Big-O: mejor/promedio/peor caso y espacio.
>
> > [!example] 💻 Snippet — Inserción recursiva (Python)
> >
> > ```python title="bst.py" line="10" highlight="4-7" lang="python"
> > class Nodo:
> >     def __init__(self, clave):
> >         self.clave = clave
> >         self.izq = None
> >         self.der = None
> >
> > def insertar(raiz, clave):          # línea 10
> >     if raiz is None:
> >         return Nodo(clave)          # highlight
> >     if clave < raiz.clave:
> >         raiz.izq = insertar(raiz.izq, clave)
> >     else:
> >         raiz.der = insertar(raiz.der, clave)
> >     return raiz
> > ```

**Qué aporta el módulo (M-DATOS-VISUALES):**
- Diagramas Mermaid: `graph TD` (árboles), `flowchart` (algoritmos), `stateDiagram` (autómatas)
- Animaciones paso a paso: capturas secuenciales PNG → `Archivos/Animaciones/` con **Pie de imagen** (R20)
- Tablas Big-O con columnas `[Operación | Mejor | Promedio | Peor | Espacio]` (R17)
- Snippets con metadata: `title`, `line`, `highlight`, `lang` (R19)
- Complejidad visual en callouts

---

### M-PROYECTOS

> [!info] 💡 Qué activa
> Gestión de Proyectos/Agile, DSW, Programación Web, Comunicación Técnica.

> [!note] 📋 Definición — Scrum Framework
>
> Framework ágil para desarrollar productos complejos. 3 roles, 5 eventos, 3 artefactos.
>
> > [!tip] 💡 Diagrama — Scrum Flow
> > ![[../Archivos/Agile/proyectos-u1-01-01-scrum.svg]]
> >
> > **Pie de imagen:** 1=Product Backlog  2=Sprint Planning  3=Sprint Backlog  4=Daily Scrum  5=Increment  6=Sprint Review  7=Retrospective
>
> > [!note] 📋 Artefacto — Definition of Ready (DoR)
> >
> > | Criterio | Descripción | Verificación |
> > |:---|:---|:---|
> > | **Independiente** | La historia no depende de otra | Se puede desarrollar sola |
> > | **Negociable** | Detalles se acuerdan con PO | No es contrato fijo |
> > | **Valiosa** | Aporta valor al usuario | PO lo confirma |
> > | **Estimable** | Equipo puede estimar esfuerzo | Planning poker |
> > | **Pequeña** | Cabe en un Sprint | < 8 story points |
> > | **Testeable** | Criterios de aceptación claros | QA puede verificar |
>
> > [!note] 📋 Plantilla — Definition of Done (DoD)
> >
> > - [ ] Código revisado (PR aprobado)
> > - [ ] Tests unitarios > 80% cobertura
> > - [ ] Tests de integración pasan
> > - [ ] Documentación actualizada (README, ADR)
> > - [ ] Desplegado en staging
> > - [ ] PO acepta criterios de aceptación
>
> > [!tip] 💡 Burndown Chart — Sprint 3
> > ![[../Archivos/Agile/proyectos-u1-01-02-burndown.png]]
> >
> > **Pie de imagen:** 1=Día 1 (40 pts)  2=Día 3 (32 pts)  3=Día 5 (20 pts)  4=Día 7 (8 pts)  5=Día 9 (0 pts) ✓  6=Línea ideal  7=Real completado antes

**Qué aporta el módulo (M-PROYECTOS):**
- Diagramas C4, Scrum flow, Gantt
- Artefactos Agile: user story map, burndown/velocity charts → PNG en `Archivos/Agile/` con **Pie de imagen** (R20)
- Plantillas: DoR, DoD, retrospective format, sprint planning checklist
- Tablas con criterios semánticos (R17)
- Tabs arquitectura: C4Context / C4Container / C4Component / C4Code (R18)

---

### M-ETICA-PENSAMIENTO

> [!info] 💡 Qué activa
> Ética Profesional, Pensamiento Crítico, Bienestar y Salud Mental.

> [!note] 📋 Definición — Falacia Ad Hominem
>
> Atacar a la persona que presenta el argumento en lugar de refutar el argumento mismo.
>
> > [!note] 📋 Taxonomía — Falacias de Relevancia
> >
> > | Falacia | Definición | Ejemplo | Contraejemplo | Cómo evitar |
> > |:---|:---|:---|:---|:---|
> > | **Ad Hominem** | Atacar a la persona | *"Eres tonto, tu argumento es falso"* | *"Tu premisa es falsa porque..."* | Enfocarse en premisas/conclusión |
> > | **Straw Man** | Deformar el argumento | *"Dices que debemos matar a todos"* | *"Propongo reducir presupuesto militar"* | Parafrasear fielmente antes de refutar |
> > | **Appeal to Authority** | Apelar a autoridad falsa | *"Einstein creía en Dios, así que Dios existe"* | *"El 97% de climatólogos coinciden"* | Verificar expertise y consenso |
> > | **False Dilemma** | Presentar solo 2 opciones | *"O estás conmigo o contra mí"* | *"Hay opciones intermedias"* | Buscar tercera vía |
>
> > [!tip] 💡 Mapa mental — Proceso de decisión ética
> > ![[../Archivos/Etica/etica-u1-01-01-decision-tree.svg]]
> >
> > **Pie de imagen:** 1=Identificar stakeholders  2=Listar opciones  3=Evaluar consecuencias  4=Aplicar principios (utilitarismo, deontología, virtud)  5=Decidir  6=Revisar
>
> > [!note] 📋 Plantilla — Checklist de decisión ética
> >
> > - [ ] ¿Identifiqué todos los stakeholders afectados?
> > - [ ] ¿Consideré al menos 3 opciones?
> > - [ ] ¿Evalué consecuencias a corto/mediano/largo plazo?
> > - [ ] ¿Apliqué al menos 2 frameworks éticos? (utilitarismo, deontología, virtud)
> > - [ ] ¿La decisión respeta la dignidad humana?
> > - [ ] ¿Puedo defenderla públicamente?

**Qué aporta el módulo (M-ETICA-PENSAMIENTO):**
- Tablas de falacias con columnas `[Falacia | Definición | Ejemplo | Contraejemplo | Cómo evitar]` (R17)
- Diagramas: mindmap (valores), flowchart (decisión ética), graph (mapa falacias) — sufijos `-ethics`, `-fallacy`, `-argument`, `-habit`, `-wellness`
- Plantillas: checklist decisión ética, identificación falacias, habit tracker
- Frameworks: decision_tree, argument_map, fallacy_taxonomy

---

### M-DOCUMENTACION

> [!info] 💡 Qué activa
> Comunicación Técnica, Academic Writing, Programación Web, DSW.

> [!note] 📋 Definición — ADR (Architecture Decision Record)
>
> Documento que captura una decisión arquitectural significativa, su contexto y consecuencias.
>
> > [!note] 📋 Plantilla — ADR Template
> >
> > ```markdown title="ADR-003-usar-postgresql.md" lang="markdown"
> > # ADR-003: Usar PostgreSQL como base de datos principal
> >
> > ## Estado
> > Aceptado
> >
> > ## Contexto
> > Necesitamos base de datos relacional para el módulo de matrícula. Requisitos: ACID, JSON, extensiones geoespaciales, replicación.
> >
> > ## Decisión
> > Usar PostgreSQL 15+.
> >
> > ## Consecuencias
> > - ✅ JSONB nativo, PostGIS, replicación streaming
> > - ❌ Más complejo que SQLite
> > - ❌ Requiere operador/DevOps
> > ```
>
> > [!note] 📋 Especificación — OpenAPI Snippet (Matrícula API)
> >
> > ```yaml title="matricula-api.yaml" line="1" lang="yaml"
> > openapi: 3.0.3
> > info:
> >   title: Matrícula API
> >   version: 1.0.0
> > paths:
> >   /matriculas:
> >     post:
> >       summary: Crear matrícula
> >       requestBody:
> >         required: true
> >         content:
> >           application/json:
> >             schema:
> >               $ref: '#/components/schemas/MatriculaRequest'
> > ```
>
> > [!tip] 💡 Diagrama — Arquitectura C4 Nivel Contenedor
> > ![[../Archivos/Documentacion/doc-u1-01-01-c4-container.svg]]
> >
> > **Pie de imagen:** 1=Frontend (React)  2=API Gateway (Kong)  3=Matrícula Service (FastAPI)  4=PostgreSQL  5=Redis Cache  6=Message Broker (RabbitMQ)
>
> > [!note] 📋 Plantilla — README.md Structure
> >
> > ```markdown title="README.md" lang="markdown"
> > # Nombre del Proyecto
> >
> > ## Descripción
> > Breve descripción del qué y por qué.
> >
> > ## Instalación
> > ```bash
> > pip install -r requirements.txt
> > ```
> >
> > ## Uso
> > ```python
> > from proyecto import main
> > main()
> > ```
> >
> > ## Tests
> > ```bash
> > pytest --cov=src
> > ```
> >
> > ## Licencia
> > MIT
> > ```

**Qué aporta el módulo (M-DOCUMENTACION):**
- Plantillas: README.md, ADR.md, RFC.md, API_SPEC.md, CHANGELOG.md
- Diagramas: C4, sequenceDiagram (API flows), ER (data model), deployment
- Especificaciones: OpenAPI/Swagger, GraphQL, AsyncAPI (R19 metadata en snippets)
- Validación: markdownlint, markdown-link-check, broken-link-checker
- Sufijos: `-readme`, `-adr`, `-api`, `-changelog`, `-deployment`

---

## ⚙️ 8 REGLAS NUEVAS — CON EJEMPLOS EN .MD REAL

---

### R17 · Tablas con cabecera semántica

> [!example] 🎯 Ejemplo válido en .md

> [!note] 📋 Tabla de verdad — Compuerta XOR
> > | Entradas | Salida | Explicación |
> > |:---|:---:|:---|
> > | A=0, B=0 | 0 | Iguales → 0 |
> > | A=0, B=1 | 1 | Diferentes → 1 |
> > | A=1, B=0 | 1 | Diferentes → 1 |
> > | A=1, B=1 | 0 | Iguales → 0 |

**Qué valida R17:**
1. Primera fila = cabecera semántica (nombres descriptivos)
2. Segunda fila = separador con alineación explícita: `:---` (izq), `:---:` (centro), `---:` (der)
3. Mínimo 2 columnas, 2 filas de datos

---

### R18 · Diagramas versionados (FIX MERMAID)

> [!warning] ⚠️ Fix crítico
> La cabecera `%% ... %%` va **FUERA** del bloque mermaid, NO dentro.

> [!example] 🎯 Ejemplo correcto .mmd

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
    MATRICULA }|--|| MATERIA : "incluye"
    ESTUDIANTE {
        string carnet PK
        string nombre
        string email
    }
    MATERIA {
        string codigo PK
        string nombre
        int creditos
    }
    MATRICULA {
        string carnet FK
        string codigo FK
        date fecha
        string estado
    }
```

**Error común (causa "No diagram type detected"):**
```mermaid
%% version: "1.2" ... %%   ← DENTRO del bloque = ERROR
erDiagram
    ...
```

**Fix:** Cabecera `%% ... %%` **FUERA** del bloque ```mermaid ... ```.

**Qué valida R18:**
- Cabecera `%% ... %%` **FUERA** del bloque mermaid
- Campos obligatorios: `version` (semver), `author`, `date` (YYYY-MM-DD)
- `version` sigue semver (major.minor.patch)

---

### R19 · Snippets con metadata

> [!example] 🎯 Ejemplo en .md

> [!example] 💻 Snippet — Inserción en BST (Python)
> ```python title="bst.py" line="10" highlight="4-7" lang="python"
> class Nodo:
>     def __init__(self, clave):
>         self.clave = clave
>         self.izq = None
>         self.der = None
>
> def insertar(raiz, clave):          # línea 10
>     if raiz is None:
>         return Nodo(clave)          # highlight
>     if clave < raiz.clave:
>         raiz.izq = insertar(raiz.izq, clave)
>     else:
>         raiz.der = insertar(raiz.der, clave)
>     return raiz
> ```

**Campos soportados:**
| Campo | Qué hace | Ejemplo |
|---|---|---|
| `title` | Nombre archivo (UI) | `title="bst.py"` |
| `line` | Número línea inicial | `line="10"` |
| `highlight` | Líneas resaltadas | `highlight="4-7,12"` |
| `lang` | Lenguaje override | `lang="python"` |

**Validador verifica:** `title` no vacío; `highlight` parsea rangos `a-b` y números sueltos.

---

### R20 · Pie de imagen (antes "Caption")

> [!example] 🎯 Ejemplo en .md

> [!tip] 💡 Diagrama de temporización — SPI
> > ![[../Archivos/Circuitos/timing-u1-01-01-spi.png]]
> >
> > **Pie de imagen:** 1=SCK (clock)  2=MOSI (master out)  3=MISO (slave in)  4=CS (chip select)  5=Setup time $t_{su}$  6=Hold time $t_{h}$  7=Data valid window

**Formato obligatorio si PNG tiene overlay:**
```markdown
**Pie de imagen:** 1=Descripción  2=Descripción  3=Descripción ...
```

**Validador verifica:**
- Si PNG tiene overlay detectado → exige **Pie de imagen** con formato `**Pie de imagen:** 1=... 2=...`
- Cada número en el pie tiene descripción no vacía

---

### R21 · Flashcards con metadata SR

> [!example] 🎯 Ejemplo en .md (dentro del callout)

> #flashcards/etica-u1
>
> > [!note] 🧠 Repasa con Spaced Repetition
> > - **Ad Hominem**::Atacar a la persona en lugar del argumento — *Ej: "Eres tonto, tu argumento es falso"* <!--SR:!2026-12-30,1,250-->
> > - **Ley de Ohm**::$V = I \times R$ — $V$=Voltaje, $I$=Corriente, $R$=Resistencia <!--SR:!2026-12-30,3,270-->
> > - **Straw Man**::Deformar el argumento del oponente para refutarlo fácilmente <!--SR:!2026-12-30,1,250-->

**Formato metadata (estándar Obsidian SR):**
```
<!--SR:!YYYY-MM-DD,intervalo_días,factor_facilidad-->
```
- `YYYY-MM-DD` = fecha próxima revisión
- `intervalo_días` = días hasta próxima revisión
- `factor_facilidad` = 130–300 (default 250)

**Validador verifica:**
- Si flashcard tiene `<!--SR:...-->` → valida regex `^!\\d{4}-\\d{2}-\\d{2},\\d+,\\d+$`
- Flashcards **dentro** del callout `🧠` (R21 + M-VOCABULARIO)

---

### R22 · Enlaces internos tipados

> [!example] 🎯 Ejemplo en .md

> ## 🔗 Conexiones
>
> - [[POO/01 - Introducción.md#herencia|tipo:prerequisito|Herencia en POO]]
> - [[Estructuras Datos/01 - Árboles.md|tipo:ampliación|Árboles binarios]]
> - [[Algoritmos/01 - Complejidad.md|tipo:referencia|Complejidad de operaciones BST]]
> - [[Ejercicios/01 - BST.md|tipo:ejercicio|Práctica: Insertar en BST]]
> - [[Referencias/01 - Cormen.md|tipo:referencia|Cormen Cap. 12 - Árboles binarios]]

**Tipos válidos:** `definición`, `ejemplo`, `ejercicio`, `referencia`, `prerequisito`, `ver_también`, `ampliación`

**Validador verifica:**
- Si wikilink tiene `|tipo:...|` → tipo ∈ lista válida
- Recomienda tipar enlaces en `## 🔗 Conexiones` y `## 🔗 Seguir estudiando`

---

### R23 · Métricas de calidad por nota (opcional)

> [!example] 🎯 Ejemplo frontmatter

```yaml
---
dg-publish: true
tags: [CCPG1045, dsw, analisis]
quality:
  read_time_min: 15
  difficulty: 3
  completeness: 0.92
  prerequisites:
    - CCPG1044 (POO)
    - CCPG1046 (Electricidad)
---
```

**Campos:**
| Campo | Tipo | Qué mide |
|---|---|---|
| `read_time_min` | int | Tiempo estimado lectura (min) |
| `difficulty` | int 1-5 | 1=fácil … 5=experto |
| `completeness` | float 0.0-1.0 | Qué tan completa está |
| `prerequisites` | array | Códigos de materias prerequisito |

**Uso:** Dashboard de calidad, filtros por dificultad/tiempo, alertas de notas incompletas.

---

### R24 · Versionado de notas (opcional)

> [!example] 🎯 Ejemplo frontmatter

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

**Campos:**
| Campo | Tipo | Qué hace |
|---|---|---|
| `version` | string semver | Versión actual de la nota |
| `changelog` | array | Historial de cambios |
| `changelog[].v` | string | Versión del cambio |
| `changelog[].date` | YYYY-MM-DD | Fecha del cambio |
| `changelog[].changes` | string | Qué cambió |

**Uso:** Materias vivas (Web, Agile, SQL Avanzado, DSW) — trazabilidad, rollback semántico, dashboard de actualizaciones.

---

## 📝 TU TURNO

> Edita la tabla de abajo con tu veredicto y devuélmela.

| Item | Tipo | Tu veredicto (✅/❌/✏️/➕) | Comentario |
|---|---|---|---|
| **M-VOCABULARIO** | Módulo |  |  |
| **M-CIRCUITOS** | Módulo |  |  |
| **M-DATOS-VISUALES** | Módulo |  |  |
| **M-PROYECTOS** | Módulo |  |  |
| **M-ETICA-PENSAMIENTO** | Módulo |  |  |
| **M-DOCUMENTACION** | Módulo |  |  |
| **R17** Tablas semánticas | Regla |  |  |
| **R18** Diagramas versionados (fix mermaid) | Regla |  |  |
| **R19** Snippets metadata | Regla |  |  |
| **R20** Pie de imagen | Regla |  |  |
| **R21** Flashcards SR metadata | Regla |  |  |
| **R22** Enlaces tipados | Regla |  |  |
| **R23** Métricas nota | Regla |  |  |
| **R24** Versionado nota | Regla |  |  |

---

## 🗂️ Próximos pasos si apruebas

1. **Integro al `FORMATO-MAESTRO.md`** (añado 6 módulos + R17–R24 con fixes)
2. **Creo los 15 `FORMATO-<MATERIA>.md`** heredando del MAESTRO con sus `modulos: [...]`
3. **Actualizo `qa_formato_maestro.py`** para resolver los nuevos módulos y validar R17–R24
4. **Genero 15 notas "01" de referencia** aplicando contratos
5. **Auditoría completa** → 0 hallazgos → commit + push

---

> **¿Listo?** Edita la tabla de arriba con tus veredictos y devuélmela. Yo integro lo aprobado al `FORMATO-MAESTRO.md` y genero los 15 contratos.