---
dg-publish: false
---

# ☕ FORMATO-POO — contrato de formato de las notas de Programación Orientada a Objetos

> [!info] 📖 Fuente única de verdad
> Este contrato **hereda** de `FORMATO-MAESTRO.md`. La nota de referencia aprobada es:
> `2do Semestre/Programación orientada a objetos/Unidad 1 - Fundamentos de la POO/01 - Introducción al Paradigma Orientado a Objetos.md`
> (6 H2 con emoji, callouts `info`/`note`/`tip`/`success`/`example`/`quote`, tablas, 5 embeds SVG con lectura R14, `**Tags:**` al pie).

```yaml
extends: FORMATO-MAESTRO.md
modulos: [M-TEORIA, M-CODIGO, M-MERMAID]
perfil_default: clase
codigo_catedra: CCPG1044
flashcards_tag: poo
```

---

## Especificidades de POO (lo que NO está en el MAESTRO)

### Perfiles y H2 requeridas
| Perfil | Se aplica a | H2 requeridas |
|---|---|---|
| `clase` | `Unidad N - …/NN - ….md` | `Resumen Visual` (**1**) — `Introducción` ya no exigida (la nota 01 de U1 abre con la pregunta "¿Qué es la POO?"; el resto conserva su `## 🎯 Introducción` por costumbre) |
| `indice` | Raíz (`Programación orientada a objetos.md`, `Índice de Contenido.md`, `Recursos Visuales.md`, `Bienvenida y Syllabus….md`) | 0 (todo H2 con emoji) |

**Esqueleto canónico de una nota de clase:**
```markdown
## 🎯 ¿Qué es la Programación Orientada a Objetos?   (o ## 🎯 Introducción)
## <tema con su emoji>   (1..n secciones temáticas)
## 📊 Resumen Visual
## 💪 Ejercicios Prácticos
## 🚀 Próximos Pasos
```
No son requeridas pero recomendadas: `🏋️ Ejercicios Prácticos`, `🚀 Próximos Pasos`, `📚 Referencias`.

### R15 · Enlaces a material de clase con alias legible (OBLIGATORIO)
```markdown
[[Unidad 0 - Guias y Ejercicios/Guías/SPA-Syllabus-….pdf|Syllabus POO (PDF)]]
```
- El alias es lo que se ve en el sitio: **no vacío**, **no repite la ruta**, **sin `/`** (`R15-enlace-clase-sin-alias`).
- El material de clase (syllabus, guías) **se ENLACE**, no se embebe (R12).

### R12 · Rutas de assets — tabla por profundidad
| La nota vive en | Ejemplo de ruta de asset |
|---|---|
| Raíz de la materia | `Unidad 0 - Guias y Ejercicios/Diagramas/x.svg` |
| `Unidad N - …/` (clase) | `../Unidad 0 - Guias y Ejercicios/Diagramas/x.svg` |

- Todo SVG embebido tiene su `.mmd` fuente al lado (`R12-svg-sin-mmd` → **W**).

### Diagramas (SVG) — naming POO
**Naming:** `uX-YY-NN-tipo.mmd` / `uX-YY-NN-tipo.svg`
- `uX` unidad · `YY` nota (01, 02…) · `NN` correlativo en la nota.
- `tipo` ∈ catálogo POO:

| Sufijo | Qué es | Se dibuja como |
|---|---|---|
| `-graph` | panorama / cadena de pasos / comparación | `flowchart` |
| `-flow` | algoritmo o procedimiento con decisiones | `flowchart` |
| `-class` | diagrama de clases | `classDiagram` |
| `-tree` | jerarquía | `flowchart TD` |
| `-seq` | secuencia temporal | `sequenceDiagram` |
| `-state` | máquina de estados | `stateDiagram-v2` |
| `-er` | esquema relacional | `erDiagram` |

### Capturas de material (PNG)
Carpeta: `Archivos/<tema>/`.
Naming: `poo-<tema>-pNN.png`.
En la nota se cita con número de página. Contenido extraído por texto (PyMuPDF), no a ojo.

### R8 · Callout anidado — bloques `[!code]`
Los bloques de código Java `[!code]` van **dentro de callout** con `> >` en dos niveles.

### R11 · Flashcards (si se usan)
POO no tiene flashcards hoy. Si se añaden:
```markdown
#flashcards/poo-uN

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Pregunta?::Respuesta.
```

### R14 · Severidad `P` (pendiente)
En POO, R14 tiene severidad **P** (pendiente de la ronda de lecturas), no W. `--estricto-pendientes` hace fallar los P.

---

## Cómo se audita
```bash
# Auditar una nota
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --solo "2do Semestre/Programación orientada a objetos/Unidad 1 - Fundamentos de la POO/01 - Introducción al Paradigma Orientado a Objetos.md" --modulos POO

# Auditar materia completa
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --materia POO

# Calibrar (debe dar 0 hallazgos en SBD 01)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --calibrar
```
Severidades: **H** (error duro), **W** (desviación), **P** (pendiente R14). `--estricto` falla W; `--estricto-pendientes` falla P. `--calibrar` audita solo la nota 01 de POO.

---

## Nota de referencia (aprobada)
`2do Semestre/Programación orientada a objetos/Unidad 1 - Fundamentos de la POO/01 - Introducción al Paradigma Orientado a Objetos.md`
— 6 H2 con emoji, callouts `info`/`note`/`tip`/`success`/`example`/`quote`, tablas, 5 embeds SVG con lectura R14, `**Tags:**` al pie. Pasa `qa_formato_maestro.py --modulos POO` con **0 H, 0 P** (solo 44 W de `R12-svg-sin-mmd`, excepción documentada).