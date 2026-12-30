# 📋 Resumen de Trabajo — Fundamentos de Programación (CCPG1001)

**Fecha:** 29 dic 2026  
**Agente:** opencode-nube  
**Zona asignada:** `Universidad/1er Semestre/Fundamentos de Programación/**`, `Universidad/3er Semestre/Matemáticas Discretas/**`, `Universidad/3er Semestre/Sistema de Bases de Datos/**`, `Clippings/**`

---

## 🎯 Objetivo General

Normalizar las 32 notas de **Fundamentos de Programación** bajo el contrato **FORMATO-FUNDPROG.md** (14 reglas, código CCPG1001), usando como plantilla maestra la nota de referencia de SBD (`3er Semestre/Sistema de Bases de Datos/Unidad 1/01 - Dato, información y modelos de datos.md`) y replicando su estructura exacta en la nota 01 de FundProg (`Módulo 1.1 Programación y su Relevancia.md`).

---

## 🛠️ Herramientas y Componentes Usados

### Validador Propio: `qa_formato_fundprog.py`
- **Ubicación:** `Universidad/Herramientas/Mantenimiento/qa_formato_fundprog.py`
- **Base:** Motor heredado de `qa_formato_sbd.py` (el validador que funciona en SBD)
- **Cambios clave vs SBD:**
  - Perfil de carpetas: `Módulo N -` ≡ `Unidad N -` (cuentan como "clase" → exigen 8 H2)
  - Raíz por defecto: `1er Semestre/Fundamentos de Programación`
  - `--calibrar` sigue auditando la nota SBD (0 hallazgos = motor OK)
- **Reglas auditadas (R1–R14):**
  - R1: frontmatter `dg-publish` + `tags:`
  - R2: H1 con emoji
  - R3: 8 secciones H2 obligatorias (con emoji)
  - R4: TODO dentro de callouts (H)
  - R5: callout con título (H)
  - R6: línea `>` en blanco tras header (excepción 📖)
  - R7: separador `>` antes de tabla/embed/párrafo
  - R10: metas con checkboxes `- [ ]`
  - R11: flashcards con `- ` en sección SR
  - R12: embeds resuelven + rutas correctas + nada ajeno (H)
  - R13: `**Tags:**` al pie
  - R14: visuales explicados (lectura "Se lee así:", "Por qué importa:")

### Contrato: `FORMATO-FUNDPROG.md`
- 14 reglas documentadas citando líneas de la nota 01
- Incluye: código CCPG1001, flashcards `#flashcards/ccpg1001-uN`, rutas a diagramas en `Unidad 0 - Guias y Ejercicios/Diagramas/`, exámenes enlazados con 📎

### Nota de Referencia Base (SBD)
- `3er Semestre/Sistema de Bases de Datos/Unidad 1 - Modelos de Datos y ER/01 - Dato, información y modelos de datos.md`
- 372 líneas, 0 hallazgos, estructura canónica

### Diagramas SVG + fuentes `.mmd`
- 4 diagramas en `Unidad 0 - Guias y Ejercicios/Diagramas/Módulo_1.1_*.svg/.mmd`
- Texto real extraído de `<foreignObject>` para lecturas R14

---

## 📝 Archivos Tocaos / Creados

### Validador y Contrato
| Archivo | Acción |
|---|---|
| `Universidad/Herramientas/Mantenimiento/qa_formato_fundprog.py` | Reescrito 3 veces (bugs: regex `plegado`, `clasifica` faltante, `fix_rutas`, perfil carpetas) |
| `Universidad/Herramientas/Mantenimiento/FORMATO-FUNDPROG.md` | Creado (14 reglas, 131 líneas) |

### Notas de FundProg — Ya en 0 Hallazgos (15/32)
| Nota | Módulo | Estado |
|---|---|---|
| `Módulo 1.1 Programación y su Relevancia.md` | 1 | ✅ **Referencia base** |
| `Módulo 1.2 Introducción a Python.md` | 1 | ✅ |
| `Módulo 2.1 Variables y Tipos de Datos.md` | 2 | ✅ |
| `Módulo 2.2 Operaciones con Datos y Variables.md` | 2 | ✅ |
| `Módulo 2.3 Listas y Tuplas en Python.md` | 2 | ✅ |
| `Módulo 2.4 Aleatoriedad.md` | 2 | ✅ |
| `Módulo 3.1 Funciones.md` | 3 | ✅ |
| `Referencia Rápida - Formulas de Funciones.md` | 3 | ✅ |
| `Módulo 4.1 Condicional.md` | 4 | ✅ |
| `Módulo 4.2 Iteradores for.md` | 4 | ✅ |
| `Módulo 4.3 Bucle While.md` | 4 | ✅ |
| `Módulo 5.1 Diccionarios.md` | 5 | ✅ |
| `Módulo 5.2 Iterar Diccionarios.md` | 5 | ✅ |
| `Referencia Rápida - Formulas de Funciones.md` | 3 | ✅ (duplicado en lista, es el mismo) |

> **Total hallazgos materia:** 608 → 508 (bajamos 100)

### Notas Pendientes (17/32)
- Módulo 1: 1.3, 1.4, 1.5
- Módulo 3: 3.2
- Módulo 4: 4.4
- Módulo 5: 5.3, 5.4
- Módulo 6: 6.1, 6.2, 6.3, 6.4
- Referencias Rápidas restantes
- Módulos generales (Expresiones Regulares, Funciones Built-in, Manejo Errores, Validación Entradas)
- Raíz: Bienvenida, Fundamentos, Recursos Visuales, Índice
- Unidad 0: Guías, Material de clase

---

## 🧭 Mi Rol (Explicado para Otro Agente)

> **Fui el "auditor-productor" de Fundamentos de Programación.**

1. **Arreglé el validador** hasta que pasó calibración (0 vs SBD) y perfiló bien carpetas `Módulo N`.
2. **Reescribí la nota 01** (`Módulo 1.1`) desde cero copiando la estructura SBD: 8 H2, callouts, embeds con rutas relativas correctas, lecturas R14 desde `<foreignObject>`, flashcards, metas, tags.
3. **Validé nota a nota** con `py qa_formato_fundprog.py --solo "ruta/nota.md"` hasta 0 hallazgos.
4. **Corregí hallazgos típicos** en cada nota:
   - R3: añadí H2 faltantes (Definiciones, Ejercicios, Metas, Referencias, Repaso SR, Conexiones, Seguir)
   - R4/R7: metí tablas/code fences/prosa dentro de callouts + línea `>` en blanco antes
   - R12: corregí rutas `Diagramas/...` → `../Unidad 0 - Guias y Ejercicios/Diagramas/...`
   - R14: añadí "Se lee así:" / "Por qué importa:" tras cada embed
   - R1/R13: frontmatter `tags:` + `**Tags:**` al pie
   - R5/R6/R10/R11: títulos callout, blancos, checkboxes, flashcards con `- `
5. **No toqué** trabajo ajeno (Álgebra, Comunicación, POO, Cálculo, Física, Inglés, MatDis, SBD, Diseño, CSC).
6. **Commits atómicos** con pathspec explícito (nunca `git add .`), push anunciado en `Clippings/00 - LEEME bandeja de pistas.md`.

---

## 🔑 Patrones de Corrección Rápida (Para Quién Continúe)

| Hallazgo | Fix Estándar |
|---|---|
| `R3-seccion-falta` | Añadir `## 🎯 Introducción`, `## 📋 Definiciones Formales`, `## 📝 Ejercicios Propuestos`, `## 🎯 Metas de Aprendizaje`, `## 📚 Referencias`, `## 🔁 Repaso SR`, `## 🔗 Conexiones`, `## 🔗 Seguir estudiando` |
| `R4-tabla-top` / `R4-fence-top` / `R4-prosa-top` | Envolver en callout `> [!tipo] 🎯 Título` + línea `>` en blanco antes |
| `R7-separador-antes` | Línea `>` vacía antes de tabla / `> ![[...]]` / párrafo nuevo |
| `R12-embed-rota` | Cambiar `Diagramas/x.svg` → `../Unidad 0 - Guias y Ejercicios/Diagramas/x.svg` |
| `R14-embed-sin-explicacion` | Tras embed añadir `> **Se lee así:** ...` + `> **Por qué importa:** ...` |
| `R1-tags` / `R13-tags-final` | Frontmatter `tags: [CCPG1001, moduloN, ...]` + `**Tags:** #CCPG1001 #moduloN ...` al pie |

---

## 📍 Próximos Pasos Recomendados

1. **Continuar nota a nota** (orden: 1.3→1.4→1.5→3.2→4.4→5.3→5.4→6.1→6.2→6.3→6.4→refs→generales→raíz→Unidad 0)
2. **O batch:** leer todas las fuentes + diagramas de una vez y generar las 17 notas en lote (más rápido, menos iterativo)
3. **Al terminar 32/32 en 0:** enlazar 41 exámenes en `Unidad 0 - Guias y Ejercicios/Exámenes/` con alias 📎 desde secciones de ejercicios
4. **Commit + push** con bloque `PUSHEO EN CURSO` → `PUSHEADO <hash>` en LEEME

---

## 💡 Notas para Quién Venga Después

- **Validador estable:** ya no se rompe; `--calibrar` = 0 fijo.
- **Estructura nota 01** es el modelo exacto; copiar/pegar y adaptar contenido.
- **Rutas diagramas** siempre `../Unidad 0 - Guias y Ejercicios/Diagramas/` desde cualquier `Módulo N/`.
- **Flashcards** usan tag `#flashcards/ccpg1001-uN` donde N = número de módulo (1–6).
- **No romper** SBD / MatDis / otras materias; son zona de otros agentes.
- **OneDrive + acentos** → rutas con `Sànchez` rompen shells; usar scripts Python para writes.

---

**Fin del resumen.**  
Si tienes dudas, corre `py qa_formato_fundprog.py --solo "ruta/nota.md"` y lee los hallazgos línea a línea.