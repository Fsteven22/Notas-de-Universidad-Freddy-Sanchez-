---
dg-publish: true
tags: [CCPG1042, unidad5, devops, entrega-continua, diseno-software]
---

# 🚀 Entrega Continua y DevOps

## 🎯 Introducción

> [!info] 💡 ¿Por Qué el Docente Cierra con DevOps?
>
> La **entrega continua** lleva tu proyecto del "funciona en mi máquina" al "despliegue repetible con 1 comando". **DevOps** une desarrollo y operaciones: integra, prueba y entrega en ciclos cortos. Es el cierre del curso: todo lo anterior (diseño, tests, Git) existe para poder entregar seguido sin miedo.
>
> **Importancia histórica:** el término DevOps nace alrededor de 2009 (Patrick Debois y las conferencias DevOpsDays) como respuesta al muro entre devs ("funciona en mi máquina") y ops ("en producción no corre"). La integración continua viene de Kent Beck y el *Extreme Programming* de los 90.
>
> **Relevancia actual:** despliegues diarios/semanales son la norma industrial; "release grande cada 6 meses" es arqueología. Tu proyecto con pipeline impresiona más que uno con más features y deploy manual.
>
> **Analogía del mundo real:** piensa en una panadería:
>
> - **Sin DevOps** → Hornean a ciegas y descubren el pan quemado al abrir (deploy manual mensual).
> - **Con DevOps** → Receta versionada + horno calibrado + prueba de cada hornada (pipeline por push).
> - **Tu proyecto** → Compilar + tests + empaquetar automático en cada PR.
>
> | Razón | Deploy Manual | Pipeline |
> |:---|:---|:---|
> | **Frecuencia** | Mensual con miedo | Semanal sin drama |
> | **Errores** | "En mi máquina sí" | Mismo entorno siempre |
> | **Reversión** | Horas | 1 click / 1 comando |
> | **Nota** | Demo frágil | Entrega verificable |

> [!note] 🗺️ Diagrama — Introducción
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u5-03-01-graph.svg]]
>
> **Se lee así:** el diagrama es una tubería de cinco etapas encadenadas: **Commit**, **Build**,
> **Tests JUnit**, **Paquete** y **Despliegue**. De la etapa **Tests JUnit** sale una flecha
> lateral marcada 🔴 **rojo** que apunta a **se detiene aquí**: el fallo no es una excepción, es
> una salida controlada de la tubería.
>
> **Por qué importa:** el orden de las cajas es el argumento completo de la unidad: no se puede
> empaquetar ni desplegar lo que no compiló y no pasó los tests. La salida roja convierte esa
> condición en automática, sin depender de que alguien se acuerde de no desplegar.
>
> **Ejemplo:** en el proyecto de curso de ESPOL, si el test de descuento de `Pedido` falla en el
> push, el pipeline se detiene en rojo y tu PR nunca llega a main.

---

## 📐 Definiciones Formales: Entrega Continua y DevOps

> [!note] 📋 Definiciones clave
>
> | Término | Definición formal |
> |:---|:---|
> | **Integración continua (CI)** | Práctica de integrar y probar automáticamente cada cambio al enviarlo al repositorio. |
> | **Entrega continua (CD)** | Práctica que mantiene el software siempre en estado desplegable mediante un pipeline automatizado. |
> | **Despliegue continuo** | Extensión de CD que lleva cada cambio validado a producción sin intervención manual. |
> | **Pipeline** | Cadena automatizada de etapas: commit, build, pruebas, empaque y despliegue. |
> | **DevOps** | Cultura y conjunto de prácticas que unen desarrollo y operaciones para entregar en ciclos cortos. |
> | **Entorno reproducible** | Configuración que se comporta igual en todas las etapas y evita el «funciona en mi máquina». |

---

## 🧵 Pipeline Mínimo de Curso

### 🎭 CI + CD en 4 Etapas

> [!note] 📋 Definición — Integración, Entrega y Despliegue Continuos
>
> - **CI (integración continua):** cada push compila + corre tests; rojo = no se fusiona.
> - **Entrega continua:** cada commit verde deja un artefacto listo para desplegar (decisión humana para soltarlo).
> - **Despliegue continuo:** el artefacto verificado se despliega solo (un paso más allá; en curso basta la entrega).
>
> 1. **Integración:** cada push compila + corre JUnit (ver U5-01). Rojo = no se fusiona.
> 2. **Empaquetado:** 1 artefacto versionado (jar/zip/imagen) por commit verde.
> 3. **Despliegue:** mismo procedimiento siempre (script, no clicks manuales).
> 4. **Observación:** logs y health-check básicos tras desplegar.
>
> | Práctica | Qué es | Herramienta típica |
> |:---|:---|:---|
> | **CI** | Integrar y probar a cada push | GitHub Actions / Jenkins |
> | **CD** | Desplegar automático o a 1 click | Scripts / plataformas |
> | **IaC** | Infra como código versionado | Archivos de config en Git |
>
> **Conexión con Git (U5-02):** main siempre verde + PRs revisados es el prerrequisito. Sin eso no hay pipeline que valga.

---

## 🗺️ Diagrama de Decisión: ¿Qué Automatizo Primero?

> [!note] 🗺️ Diagrama — ️ Diagrama de Decisión: ¿Qué Automatizo Primero
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u5-03-02-flow.svg]]
>
> **Se lee así:** el diagrama es una cascada de tres preguntas. Primero **¿tests automatizados?**:
> si la respuesta es **no**, dice **primero U5-01: sin tests no hay CI**. Si es **sí**, pregunta
> **¿build repetible?**; sin build repetible la salida es **scripts de build versionados**, y con
> él se llega a **CI por push + artefacto**. Entonces aparece la última pregunta, **¿deploy manual
> duele?**: si duele, **automatiza deploy (CD)**; si todavía no, **quédate en entrega continua**.
>
> **Por qué importa:** el diagrama impone el orden en que se invierte el esfuerzo: primero los
> tests, después el build, después el pipeline y solo al final el despliegue automático. Cada
> salto está condicionado por el anterior, así que automatizar el deploy sin tests automatizados
> es automatizar un error.
>
> **Ejemplo:** en el proyecto de curso de ESPOL, si publicas sin suite de JUnit, el diagrama te
> devuelve al primer paso (U5-01) antes de dejarte configurar el pipeline.

> [!tip] 💡 Lectura del diagrama
>
> El orden importa: tests → build → CI → entrega → despliegue. Saltarse escalones construye castillos en el aire.

---

## ⚠️ Problemas Comunes y Soluciones

> [!danger] ❌ Error 1: "DevOps" = Una Carpeta Llamada deploy-final-2 (viola **despliegue como código**)
>
> **Síntomas:** despliegue = pasos orales que solo una persona sabe.
>
> **Solución:**
>
> - Todo despliegue escrito como script en el repo desde el día 1.
> - Si no corre en limpio (máquina nueva), no es entrega continua.

> [!danger] ❌ Error 2: Pipeline sin Tests que lo Sostengan (viola **puerta de calidad**)
>
> **Síntomas:** pipeline verde que despliega bugs porque solo compila, no verifica nada.
>
> **Solución:** el gate mínimo es compilación + suite unitaria; sin eso el pipeline es teatro.

> [!danger] ❌ Error 3: Desplegar Todo Siempre (viola **progresividad**)
>
> **Síntomas:** cada push a producción con cambios a medio probar "porque el pipeline lo permite".
>
> **Solución:** entrega continua ≠ despliegue continuo: ten el artefacto listo siempre, suelta por decisión (más aún en curso).

---

## 🎯 Mejores Prácticas

> [!tip] 🏆 Checklist
>
> **1. Verde para avanzar**
>
> Merge solo con tests en verde: protege main como tu nota.
>
> **2. Despliega temprano y seguido**
>
> Primera entrega mínima temprano en el curso, no todo al final.
>
> **3. Un comando, un entorno**
>
> Mismo script en tu laptop y en el servidor; "en mi máquina sí" queda prohibido.
>
> **4. Observa lo desplegado**
>
> Logs + health-check mínimo: desplegar sin mirar es soltar y rezar.

---

## 📝 Ejercicios Propuestos

> [!example] 📋 Nivel 1 — Básico
>
> **1.** Diferencia integración continua, entrega continua y despliegue continuo.
>
> **2.** ¿Qué 4 etapas tiene un pipeline mínimo y qué verifica cada una?
>
> **3.** ¿Por qué sin tests no hay CI aunque compile?
>
> **4.** Explica "main siempre verde" y su relación con el pipeline.
>
> **5.** ¿Qué es IaC y qué problema resuelve?
>
> > [!success]- ✅ Respuestas — Nivel 1
> >
> > - **1.** CI: integrar+probar por push. Entrega: artefacto listo siempre. Despliegue: soltar automático.
> > - **2.** Integración (compila+tests), empaquetado (artefacto versionado), despliegue (mismo script), observación (logs/health).
> > - **3.** Porque compilar solo prueba sintaxis; sin tests no hay puerta de calidad que detenga bugs.
> > - **4.** Main desplegable en cada commit; el pipeline lo garantiza corriendo todo por push.
> > - **5.** Infraestructura como código versionado: elimina "funciona en mi máquina".

> [!example] 📋 Nivel 2 — Intermedio
>
> **6.** Diseña el pipeline mínimo de tu proyecto: herramientas, gates y artefacto.
>
> **7.** Tu pipeline tarda 40 minutos. Diagnostica con esta nota y propone 3 recortes.
>
> **8.** ¿Entrega o despliegue continuo para un proyecto de curso? Justifica.
>
> **9.** Escribe el checklist "desplegable" de tu proyecto (qué debe ser verdad para soltar).
>
> **10.** Conecta main verde (Git) + tests (JUnit) + pipeline: dibuja la cadena completa.
>
> > [!success]- ✅ Respuestas — Nivel 2
> >
> > - **6.** Respuesta libre guiada: push → build → JUnit → artefacto → deploy script, con gates en rojo.
> > - **7.** Sospechosos: tests lentos/integración en cada push, artefactos gigantes, sin caché. Recortes: paralelizar, separar suites, cachear dependencias.
> > - **8.** Entrega: tener listo siempre sin soltar automático da control con nota en juego.
> > - **9.** Ej.: compila limpio, suite verde, artefacto versionado, migraciones probadas, rollback conocido.
> > - **10.** Commit → PR (tests) → merge a main verde → artefacto → deploy: cada flecha con su gate.

> [!example] 📋 Nivel 3 — Avanzado
>
> **11.** Argumenta DevOps como respuesta histórica al muro dev/ops (2009, Debois/DevOpsDays).
>
> **12.** Diseña estrategia de releases para tu proyecto: versionado, notas de cambio y criterio de "listo para soltar".
>
> **13.** ¿Cuándo el despliegue continuo es mala idea aunque tengas pipeline? Da 2 casos.
>
> **14.** Relaciona IaC con reproducibilidad científica: ¿por qué versionar infra es como versionar un experimento?
>
> **15.** Evalúa "carpeta deploy-final-2" vs pipeline con criterios de esta nota (repetibilidad, autoría, reversión).
>
> > [!success]- ✅ Respuestas — Nivel 3
> >
> > - **11.** Devs optimizaban cambio, ops estabilidad: el muro generaba fricción; DevOps comparte pipeline, métricas y responsabilidad.
> > - **12.** Respuesta libre guiada: semver, changelog por release, gate de criterios objetivos.
> > - **13.** Regulación que exige aprobación humana; usuarios que no toleran cambios frecuentes (ej. firmware médico).
> > - **14.** Ambos exigen repetir el resultado desde cero con los mismos insumos versionados.
> > - **15.** Carpeta: irrepetible, sin autor, irreversible. Pipeline: script versionado, firmado, reversible en 1 comando.

---

## 📋 Resumen Ejecutivo

> [!summary] 📋 Lo Esencial
>
> - **CI** integra y prueba por push; **entrega** deja artefacto listo; **despliegue** suelta (manual o auto).
> - Orden: tests → build → CI → entrega → despliegue. Sin saltos.
> - Despliegue como **código versionado**, nunca oral.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
>
> - [ ] Diferencio CI, entrega y despliegue con ejemplo.
> - [ ] Describo las 4 etapas del pipeline mínimo.
> - [ ] Explico por qué sin tests no hay CI.

> [!note] 🎯 Nivel Intermedio
>
> - [ ] Diseño un pipeline mínimo para mi proyecto.
> - [ ] Diagnostico pipelines lentos con criterio.
> - [ ] Decido entrega vs despliegue según contexto.

> [!note] 🎯 Nivel Avanzado
>
> - [ ] Argumento DevOps históricamente (muro dev/ops).
> - [ ] Diseño releases con versionado y criterios.
> - [ ] Evalúo prácticas de deploy con la regla "corre en limpio".

---

## 📊 Resumen Visual

> [!note] 🗺️ Diagrama — Resumen Visual
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u5-03-03-mind.svg]]
>
> **Se lee así:** es un mapa mental con raíz **DevOps** y tres ramas. **CI** significa **build +
> tests**, **CD** significa **deploy 1 click** y la rama **Base** dice **Git + main verde**. Las
> tres se leen de abajo arriba: la base sostiene a las otras dos.
>
> **Por qué importa:** el mapa resume la unidad completa en tres capas y deja claro que CI y CD
> no se inventan: se apoyan en la base. Sin **Git + main verde** no hay sobre qué montar un
> pipeline, y sin pipeline no hay despliegue de un clic.
>
> **Ejemplo:** en el proyecto de curso de ESPOL, el **main verde** que tu equipo protege con PR
> es la base, y el pipeline que corre `build` + `tests` en cada push es la capa de CI que
> sostiene el despliegue.

> [!success] 🔍 Comparación Final
>
> | Aspecto | Manual | Pipeline |
> |:---|:---|:---|
> | **Riesgo** | ❌ Alto | ✅ Bajo y reversible |
> | **Frecuencia** | Rara | Continua |
> | **Decisión** | Adivinada | Con diagrama propio |
> | **Uso Recomendado** | Nunca en equipo | ✅ **Cierre del curso** |

---

## 🚀 Próximos Pasos

> [!quote] 🌟 Continuando
>
> **Has aprendido:**
>
> ✅ Pipeline CI/CD en 4 etapas: build, test, deploy y monitor
> ✅ Qué automatizar primero (y qué no) con el diagrama de decisión
> ✅ Errores de DevOps que se ven en proyectos de coursework
>
> **Próximo tema:**
>
> | Tema | Qué verás | Por qué importa |
> |:---|:---|:---|
> | **Cierre de la materia** | Patrones (S8), smells (S11) y repaso de U1–U5 | Los tres parciales se evalúan con los apuntes de este vault |
>
> **Cierre de U5:** U5-01 pruebas JUnit + U5-02 Git + U5-03 DevOps = validar, colaborar y
> entregar. Repasa patrones (S8) y smells (S11) para las lecciones del 19-oct y 4-nov.

---

## 🔁 Repaso SR (flashcards)

#flashcards/diseno-u5

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿CI vs entrega vs despliegue?::Integra+prueba por push / deja artefacto listo / suelta (manual o auto). <!--SR:!2027-02-15,1,250-->
> - ¿Orden del pipeline?::Tests → build → CI → entrega → despliegue, sin saltos. <!--SR:!2027-02-15,1,250-->
> - ¿Despliegue cómo?::Como código versionado, nunca oral. <!--SR:!2027-02-15,1,250-->
> - ¿Entrega deja qué?::Un artefacto listo para soltar. <!--SR:!2027-02-15,1,250-->

---

## 🔗 Conexiones

> [!note] 🔗 Conexiones tipadas
>
> - [[../Unidad 5 - Pruebas unitarias/01 - Pruebas unitarias con JUnit 5|tipo:prerequisito|La suite automatizada es una etapa obligatoria del pipeline]]
> - [[../Unidad 5 - Pruebas unitarias/02 - Control de versiones con Git|tipo:prerequisito|Cada push dispara la integración continua]]
> - [[../Unidad 2 - Diseño orientado a objetos/01 - Diseño arquitectónico y estilos|tipo:ver_también|La arquitectura elegida condiciona el despliegue]]
> - [[../Unidad 4 - Refactorización/01 - Qué y cuándo refactorizar, smells|tipo:ver_también|Entrega frecuente reduce el riesgo de refactorizar]]

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../Diseño de Software|tipo:referencia|Diseño de Software]]
> - Anterior: [[02 - Control de versiones con Git|tipo:prerequisito]]
> - Syllabus: [[../Bienvenida y Syllabus Diseño de Software|tipo:referencia|Bienvenida y Syllabus Diseño de Software]]

---

## 📚 Referencias

> [!quote] 📖 Fuentes
>
> - Políticas oficiales 01a: entrega continua / DevOps.
> - P. Debois, DevOpsDays (2009) — origen del movimiento; K. Beck, XP (CI).
> - R. Pressman, B. Maxim, *Software Engineering: A Practitioner's Approach*, 9th ed.

---

**Tags:** #CCPG1042 #unidad5 #devops #cd #diseno-software
