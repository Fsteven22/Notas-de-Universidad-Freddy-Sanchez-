---
dg-publish: false
tags: [indice, ejemplos, maestro, referencia]
---

# 📋 Índice de Ejemplos Completos — MAESTRO v3

> [!info] 📖 Propósito
> Este índice lista todos los archivos de ejemplo creados en `Clippings/` que demuestran el cumplimiento total del **FORMATO-MAESTRO v3** (R1–R24, 12 módulos).

---

## 📄 Notas de ejemplo completas

| Archivo | Qué demuestra | Módulos activos |
|---|---|---|
| `ALGEBRA-01-EJEMPLO-COMPLETO-MAESTRO.md` | Nota 01 Álgebra completa fiel al MAESTRO v3 | M-TEORIA, M-MATEMATICAS, M-MERMAID, M-DATOS-VISUALES |

---

## 🎨 Assets gráficos (SVG)

| Archivo | Qué es | Usado en | Pie de imagen |
|---|---|---|---|
| `ejemplo-clasificacion-sel.svg` | Diagrama de decisión Rouché–Frobenius | Álgebra 01 (R18, R20) | Lista numerada 1–5 |
| `ejemplo-timing-spi.svg` | Diagrama de temporización SPI | M-CIRCUITOS (R20) | Lista numerada 1–7 |
| `ejemplo-bst-animacion-paso1.svg` | Animación paso 1 inserción BST | M-DATOS-VISUALES (R20) | Lista numerada 1–5 |
| `ejemplo-bst-animacion-paso2.svg` | Animación paso 2 resultado BST | M-DATOS-VISUALES (R20) | Lista numerada 1–4 |
| `ejemplo-c4-container.svg` | Diagrama C4 nivel contenedor | M-DOCUMENTACION (R20) | Lista numerada 1–6 |

---

## 📦 Archivos fuente Mermaid (.mmd)

| Archivo | Descripción | R18 fix |
|---|---|---|
| `ejemplo-clasificacion-sel.mmd` | Fuente del diagrama de clasificación | Cabecera `%%` **FUERA** del bloque |

---

## 📄 Archivos de documentación técnica

| Archivo | Módulo | Qué demuestra |
|---|---|---|
| `ejemplo-ADR-003.md` | M-DOCUMENTACION | Plantilla ADR con metadata |
| `ejemplo-matricula-api.yaml` | M-DOCUMENTACION + M-CODIGO | OpenAPI snippet con metadata R19 |
| `ejemplo-README-template.md` | M-DOCUMENTACION | Plantilla README estándar |
| `ejemplo-matricula-api.yaml` | M-CODIGO | Snippet con metadata R19 |

---

## 📋 Checklist de cumplimiento MAESTRO v3

| Regla | Qué verificar | Ejemplo en archivos |
|---|---|---|
| **R1** | Frontmatter con `dg-publish`, `tags`, `version`, `changelog`, `quality` | Todos los .md |
| **R2** | H1 con emoji | Todos |
| **R3** | H2 canónicas con emoji + `---` sin `>` | Álgebra 01 |
| **R4** | Todo en callouts; sin bloques código en matemáticas | Álgebra 01 |
| **R5** | Callout con título + emoji | Todos |
| **R6** | `>` blank tras header callout | Todos |
| **R7** | `>` blank antes de tabla/embed | Álgebra 01 (matrices anidadas) |
| **R8** | Callout anidado `> [!success]- ✅` colapsable | Álgebra 01 (Casos de Estudio) |
| **R9** | Etiquetas negrita opcionales en cierres semánticos | Álgebra 01 (Ejemplos, Definiciones) |
| **R10** | Metas con checkboxes por nivel que la nota tenga | Álgebra 01 (no aplica) |
| **R11/R21** | Flashcards SR dentro callout `🧠` con metadata `<!--SR:...-->` | Álgebra 01 (Repaso SR) |
| **R12** | Rutas assets correctas, SVG con `.mmd` al lado | Todos (rutas relativas `../Archivos/...`) |
| **R13** | `**Tags:**` al pie en raíz, separado por `---` sin `>` | Todos |
| **R14** | Híbrida: 3 párrafos (NUEVO) / Pie de imagen (ESTÁNDAR) | Álgebra 01 (Rouché = NUEVO, Diagrama = ESTÁNDAR) |
| **R15/R20** | **Pie de imagen** lista numerada `1=... 2=...` (no "Caption") | Todos los SVG/PNG |
| **R18** | En .md **solo embed SVG**; .mmd con cabecera `%%` **FUERA** del bloque mermaid | `ejemplo-clasificacion-sel.mmd` + SVG |
| **R19** | Snippets con metadata `title`, `line`, `highlight`, `lang` | `ejemplo-matricula-api.yaml`, snippet Python en Álgebra |
| **R20** | **Pie de imagen** lista numerada `1=... 2=...` | Todos los embeds PNG/SVG |
| **R21** | Flashcards SR dentro callout `🧠` con metadata `<!--SR:...-->` | Álgebra 01 (Repaso SR) |
| **R22** | Enlaces tipados `[[archivo|tipo:xxx|Alias]]` | Álgebra 01 (Conexiones) |
| **R23** | Métricas en frontmatter `quality: {read_time_min, difficulty, completeness, prerequisites}` | Álgebra 01 |
| **R24** | Versionado `version` + `changelog` en frontmatter | Todos |
| **Adenda R4** | Sin bloques código en matemáticas (usar LaTeX `$$ $$`) | Álgebra 01 (matrices, sistemas) |
| **M-MERMAID** | Diagramas `.mmd` → `.svg`, naming `uX-YY-NN-tipo`, pipeline | `ejemplo-clasificacion-sel.mmd` + SVG |
| **M-MATEMATICAS** | LaTeX `$$ $$` matrices, vectores, fórmulas | Álgebra 01 (sistemas, matrices, teorema) |
| **M-DATOS-VISUALES** | Animaciones paso a paso con Pie de imagen | `ejemplo-bst-animacion-paso1/2.svg` |
| **M-DOCUMENTACION** | ADR, OpenAPI, C4, README | `ejemplo-ADR-003.md`, `ejemplo-matricula-api.yaml`, `ejemplo-c4-container.svg` |
| **M-CIRCUITOS** | Ley de Ohm `$$ $$`, tabla verdad en callout, Pie de imagen | `ejemplo-timing-spi.svg` |

---

## ✅ Cómo validar

```bash
# Validar Álgebra 01 con módulos ALGEBRA
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" \
  --solo "2do Semestre/Algebra Lineal/Unidad 1 – Sistemas Lineales y Matrices/I – Sistemas de ecuaciones y representación/01 - Sistema de ecuaciones lineales en R2 y R3.md" \
  --modulos ALGEBRA

# Validar con todos los módulos activos
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" \
  --solo "Clippings/ALGEBRA-01-EJEMPLO-COMPLETO-MAESTRO.md" \
  --modulos ALGEBRA
```

---

## 📝 Próximos pasos

1. **Copiar** `ALGEBRA-01-EJEMPLO-COMPLETO-MAESTRO.md` como plantilla para las otras 14 notas 01
2. **Generar** assets SVG/PNG correspondientes en `Archivos/<Materia>/`
3. **Crear** contratos `FORMATO-<MATERIA>.md` heredando del MAESTRO con sus `modulos: [...]`
4. **Ejecutar** auditoría completa por materia → 0 hallazgos