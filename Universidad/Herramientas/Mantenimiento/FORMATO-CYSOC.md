---
dg-publish: false
---

# 💻 FORMATO-CYSOC — contrato de formato de las notas de Computación y Sociedad

> [!info] 📖 Fuente única de verdad
> Este contrato **hereda** de `FORMATO-MAESTRO.md`. La nota de referencia aprobada es:
> `2do Semestre/Computación y Sociedad/Unidad 1 - Historia de la computación/01 - Orígenes e Instrumentos de Cálculo.md`
> (8 H2 con emoji, callouts `info`/`success`/`question`, tablas, 2 embeds SVG con lectura R14, `**Tags:**` al pie).

```yaml
extends: FORMATO-MAESTRO.md
modulos: [M-TEORIA, M-MERMAID]
perfil_default: clase
codigo_catedra: CYSOC          # código de cátedra (pendiente confirmar con cátedra)
flashcards_tag: cysoc
```

---

## Especificidades de CYSOC (lo que NO está en el MAESTRO)

### Perfiles y H2 requeridas
| Perfil | Se aplica a | H2 requeridas |
|---|---|---|
| `clase` | `Unidad N - …/0X - ….md` | `Introducción` (obligatoria) + emoji en todo H2 |
| `material` | `Unidad 0 - Guias y Ejercicios/Material de clase/…` | 0 (todo H2 con emoji) |
| `indice` | Raíz (`Computación y Sociedad.md`, `Índice de Contenido.md`, `Recursos Visuales.md`, `Bienvenida y Syllabus….md`) | 0 (todo H2 con emoji) |

El esqueleto canónico de la nota 01 (8 H2):
```markdown
## 🎯 Introducción
## 🗿 Stonehenge — El primer "computador"
## 🧮 Ábaco — La primera herramienta de cálculo
## ⚙️ Calculadoras Mecánicas
## 🧵 Joseph Jacquard — El telar programable (s. XVIII)
## 🔧 Charles Babbage — El padre de la computación (s. XIX)
## 👩‍💻 Ada Lovelace — La primera programadora (s. XIX)
## 📊 Línea de Tiempo
```
Secciones temáticas extra van entre *Introducción* y *Línea de Tiempo*.

### Diagramas (SVG) — naming CYSOC
**Naming:** `cysoc-uX-YY-NN-tipo.mmd` / `cysoc-uX-YY-NN-tipo.svg`
- `uX` unidad · `YY` nota (01, 02…) · `NN` correlativo en la nota.
- `tipo` ∈ catálogo CYSOC:

| Sufijo | Qué es | Se dibuja como |
|---|---|---|
| `-graph` | panorama / cadena de pasos / comparación | `flowchart` |
| `-flow` | algoritmo o procedimiento con decisiones | `flowchart` |
| `-er` | esquema relacional | `erDiagram` |
| `-tree` | jerarquía | `flowchart TD` |
| `-seq` | secuencia temporal | `sequenceDiagram` |
| `-state` | máquina de estados | `stateDiagram-v2` |

### Capturas de deck (PNG) — naming CYSOC
Carpetas por tema: `Archivos/Historia/` · `Archivos/Internet/` · `Archivos/Propiedad-Intelectual/` · `Archivos/Privacidad/`.
Naming:
- `cysoc-uX-YY-NN-slug.png` (Unidad X, nota YY)
- `cysoc-syllabus-pNN.png` (syllabus)
En la nota se cita con número de página: `slides01, pp. 4-11` / `Syllabus, p. 2`.

---

## Cómo se audita
```bash
# Auditar una nota
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --solo "2do Semestre/Computación y Sociedad/Unidad 1 - Historia de la computación/01 - Orígenes e Instrumentos de Cálculo.md" --modulos CYSOC

# Auditar materia completa
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --materia CYSOC

# Calibrar (debe dar 0 hallazgos en SBD 01)
py -3.12 "Universidad/Herramientas/Mantenimiento/qa_formato_maestro.py" --calibrar
```
Severidades: **H** (error duro), **W** (desviación). `--estricto` falla también W. `--fix-rutas` repara embeds con profundidad incorrecta.

---

## Nota de referencia (aprobada)
`2do Semestre/Computación y Sociedad/Unidad 1 - Historia de la computación/01 - Orígenes e Instrumentos de Cálculo.md`
— 8 H2 con emoji, callouts `info`/`success`/`question`, tablas, 2 embeds SVG con lectura R14, `**Tags:**` al pie. Pasa `qa_formato_maestro.py --modulos CYSOC` con **0 hallazgos**.