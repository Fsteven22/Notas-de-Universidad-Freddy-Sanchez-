---
dg-publish: true
tags: [CCPG1042, unidad4, refactoring, smells, diseno-software]
---

# 🔧 Qué y Cuándo Refactorizar + Code Smells

## 🎯 Introducción

> [!info] 💡 ¿Por Qué Cambiar Código que Funciona?
>
> La **refactorización** (Fowler) es reestructurar código existente sin cambiar su comportamiento observable, para hacerlo más simple de mantener. No agrega funciones: paga deuda para que el próximo cambio cueste menos.
>
> **Importancia histórica:** el término se popularizó con el libro de Fowler (1999, 2da ed. 2019 con Kent Beck) — antes se llamaba simplemente "limpiar código" y nadie lo enseñaba sistemáticamente. Hoy es disciplina con catálogo, y tu docente le dedica S12-S13 completas.
>
> **Relevancia actual:** cada PR que revisas en un trabajo real incluye refactor menor; saber hacerlo sin romper nada es literalmente empleabilidad.
>
> **Analogía del mundo real:** piensa en ordenar un taller:
>
> - **Sin refactorizar** → Cada arreglo tarda más porque nada está en su lugar.
> - **Con refactorización** → Ordenas 10 min al día; arreglar sigue siendo rápido en 6 meses.
> - **Condición** → Ordenas sin tirar herramientas (los tests confirman que nada se rompió).
>
> | Razón | Nunca Refactorizar | Refactorizar Continuo |
> |:---|:---|:---|
> | **Velocidad futura** | Cada cambio más lento | Ritmo sostenible |
> | **Bugs** | Miedo a tocar (más bugs) | Tests + pasos pequeños |
> | **Lectura** | Solo el autor entiende | Cualquiera se ubica |
> | **Costo** | Reescritura total al final | Inversión diaria pequeña |

> [!note] 🗺️ Diagrama — Introducción
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u4-01-01-graph.svg]]
>
> **Se lee así:** el diagrama entra por **código con smells** y hace la pregunta **¿refactorizo?**.
> La rama ❌ es **parche encima**, y su cuenta final es: **funciona hoy**, **deuda crece**,
> **reescritura**. La rama ✅ es **pasos pequeños + tests**, que promete **mismo
> comportamiento**, **diseño más simple** y **cambios baratos**. Cada rama lleva escrita su
> consecuencia.
>
> **Por qué importa:** el diagrama pone las dos rutas lado a lado para que el costo del parche se
> vea completo: funciona hoy, sí, pero la deuda crece y termina en reescritura. La ruta buena no
> promete resultados más rápidos hoy, promete que el cambio futuro sale más barato.
>
> **Ejemplo:** en el proyecto de curso de ESPOL, el `Pedido` al que se le pega un `if` más por
> cada tarifa nueva es el camino ❌; extraer la tarifa a una interfaz y correr los tests entre
> cada paso es el camino ✅.

---

## 📐 Definiciones Formales: Refactorización y Smells

> [!note] 📋 Definiciones clave
>
> | Término | Definición formal |
> |:---|:---|
> | **Refactorización** | Reestructurar código existente sin cambiar su comportamiento observable, para hacerlo más simple de mantener. |
> | **Smell (code smell)** | Síntoma en el código que sugiere un problema de diseño y señala un posible refactor. |
> | **Deuda técnica** | Costo futuro acumulado por atajos o decisiones de diseño pobres tomadas hoy. |
> | **Suite de pruebas** | Conjunto de tests que verifica que la refactorización no rompe el comportamiento. |
> | **Duplicación de código** | Smell en el que el mismo fragmento aparece repetido en varios lugares y obliga a cambios en paralelo. |
> | **Cambio divergente** | Smell en el que un mismo concepto obliga a modificar varios lugares del código. |
> | **Envidia de funcionalidad** | Smell en el que un método usa más datos de otra clase que de la propia. |

---

## 🧵 Definición y Cuándo Hacerlo (Fowler caps. 1-4)

### 🎭 Las Dos Reglas de Oro + Los 3 Momentos

> [!note] 📋 Definición — Refactor ≠ Reescritura
>
> Reestructurar la **estructura interna** verificando con tests que el comportamiento externo no cambió. Si agregas funcionalidad a la vez, no estás refactorizando: estás mezclando dos tareas y duplicando el riesgo.
>
> **Los 3 momentos que manda Fowler:**
>
> | Momento | Qué significa | Ejemplo en tu proyecto |
> |:---|:---|:---|
> | **Regla de tres** | A la 3ra vez que haces algo similar, generaliza | Tercer `if` de tarifa → Strategy |
> | **Refactor preparatorio** | Limpia antes de agregar la función | Extrae método para entender dónde enganchar |
> | **Refactor de limpieza** | Ordena lo que acabas de ensuciar | Terminada la feature: renombra y simplifica |
>
> **Condición innegociable:** red de tests (aunque sea mínima) corriendo en verde *antes* de empezar. Sin tests, cada cambio es un salto al vacío — por eso existe la Unidad 5.

### 🔍 El Ciclo de 5 Minutos

> [!example] 🧪 Ritmo Seguro
>
> 1. Detecta un smell pequeño (nombre confuso, método largo, duplicado).
> 2. Aplica UNA técnica del catálogo (ver nota 02).
> 3. Corre los tests: todo verde o revierte.
> 4. Commit pequeño con mensaje claro.
>
> Pasos de minutos, nunca refactors de 3 horas sin red. Si el cambio asusta, es demasiado grande: pártelo.

---

## 🗺️ Diagrama de Decisión: ¿Refactorizo Ahora?

> [!note] 🗺️ Diagrama — ️ Diagrama de Decisión: ¿Refactorizo Ahora
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u4-01-02-flow.svg]]
>
> **Se lee así:** el diagrama es un flujo que arranca en **veo un smell** y decide por pasos.
> Primero pregunta **¿tengo tests verdes?**: si la respuesta es **no**, la instrucción es
> **escribe 3 asserts primero**; si es **sí**, pregunta **¿voy a tocar ese código pronto?**. Si
> tampoco la vas a tocar, la salida es **anótalo y sigue (YAGNI)**; si sí, la salida es
> **refactoriza en pasos de 5 min + commit**.
>
> **Por qué importa:** el diagrama convierte «refactorizar cuando se pueda» en una decisión con
> dos filtros. El primero es la red de tests —sin ella ni se empieza— y el segundo es el
> criterio de oportunidad: el smell que no vas a tocar se anota y se sigue, no se arregla de
> paso.
>
> **Ejemplo:** en el proyecto de curso de ESPOL, si te cruzas con un método sospechoso de
> `Cliente` que no vas a modificar en esta entrega, se anota; si el `Pedido` sí lo vas a tocar,
> primero se escriben 3 asserts y después se avanza en pasos de 5 minutos con commit.

> [!tip] 💡 Lectura del diagrama
>
> No todo smell se ataca al verlo: solo el del código que vas a tocar. El resto es lista de deseos, no trabajo de hoy.

---

## 🧵 Catálogo de Smells Esenciales (Fowler cap. 3)

### 🎭 Los 12 que Debes Oler a Distancia

> [!warning] 📊 Smells Agrupados por Familia
>
> **Nombres y duplicación (los más baratos de arreglar):**
>
> | Smell | Síntoma | Técnica que lo cura |
> |:---|:---|:---|
> | **Nombre misterioso** | `x1`, `procesar2()`, `data` | Rename Variable/Function |
> | **Código duplicado** | Mismo bloque en 2+ lugares | Extract Function + Pull Up |
> | **Función larga** | +20 líneas, hace 3 cosas | Extract Function por misión |
> | **Lista larga de parámetros** | 4+ params, varios booleanos | Introduce Parameter Object |
>
> **Datos y estado (los que más duelen en equipo):**
>
> | Smell | Síntoma | Técnica que lo cura |
> |:---|:---|:---|
> | **Dato global mutable** | `static` tocado por todos | Encapsulate Variable |
> | **Obsesión primitiva** | `String telefono`, `int tipo` por doquier | Replace Primitive with Object |
> | **Grupo de datos** | `calle, ciudad, zip` siempre juntos | Extract Class / Parameter Object |
> | **Clase perezosa** | Existe pero casi no hace nada | Inline Class o Collapse Hierarchy |
>
> **Acoplamiento y dispersión (los arquitectónicos):**
>
> | Smell | Síntoma | Técnica que lo cura |
> |:---|:---|:---|
> | **Envidia de funcionalidad** | Método que usa más datos ajenos que propios | Move Function a la clase dueña |
> | **Cambio divergente** | 1 clase cambia por 5 motivos distintos | Split Phase / Extract Class |
> | **Cirugía shotgun** | 1 cambio toca 8 archivos | Move Function + Inline |
> | **Cadena de mensajes** | `a.getB().getC().haz()` | Hide Delegate |
>
> **Regla práctica:** si huele en 2 tablas a la vez (p. ej. función larga + envidia), ataca primero la envidia: mover revela la extracción correcta.

---

## ⚠️ Problemas Comunes y Soluciones

> [!danger] ❌ Error 1: Refactor Gigante sin Tests, "big bang" (viola **pasos pequeños + red de tests**)
>
> **Síntomas:** rama de 2 semanas, 40 archivos tocados, merge imposible y nadie sabe qué se rompió.
>
> **Solución:**
>
> - Límite: 1 smell, 1 técnica, 1 commit, tests verdes entre cada uno.
> - Sin tests previos, escríbelos para el código a tocar (aunque sean 3 asserts).
> - Commits pequeños se revierten; ramas gigantes se abandonan.

> [!danger] ❌ Error 2: Mezclar Refactor con Features (viola **un sombrero a la vez**)
>
> **Síntomas:** el diff muestra reordenamientos Y lógica nueva; el review no sabe qué revisar ni qué revertir si falla.
>
> **Solución:** sombrero de función (agrego, no reordeno) o sombrero de refactor (reordeno, no agrego) — nunca ambos en el mismo commit.

> [!danger] ❌ Error 3: Refactorizar Código que Nadie Toca (viola **YAGNI**)
>
> **Síntomas:** semanas puliendo un módulo legacy estable que nadie modificará.
>
> **Solución:** refactoriza el código del camino (lo que vas a tocar); el resto, anótalo y sigue.

---

## 🎯 Mejores Prácticas

> [!tip] 🏆 Checklist de Refactor Diario
>
> **1. Separa los dos sombreros**
>
> Función: agrego comportamiento, no reordeno. Refactor: reordeno, no agrego.
>
> **2. Nombra antes de extraer**
>
> Un buen nombre hace innecesario el comentario; un mal nombre esconde el smell.
>
> **3. Mide el dolor, no la estética**
>
> Refactoriza el código que cambias seguido, no el que "se ve feo" pero nadie toca.
>
> **4. 1 técnica, 1 commit, tests verdes**
>
> Sin excepciones: es lo que separa refactor de "toqué cosas".

---

## 📝 Ejercicios Propuestos

> [!example] 📋 Nivel 1 — Básico
>
> **1.** Define refactorización y explica por qué no es lo mismo que reescritura.
>
> **2.** Nombra los 3 momentos de Fowler con un ejemplo de tu proyecto cada uno.
>
> **3.** Clasifica estos smells por familia: `x1`, `static` mutable global, `a.getB().getC()`, función de 40 líneas.
>
> **4.** ¿Por qué los tests deben estar en verde ANTES de empezar a refactorizar?
>
> **5.** Explica la regla "si asusta, pártelo" con un ejemplo concreto.
>
> > [!success]- ✅ Respuestas — Nivel 1
> >
> > - **1.** Reestructurar el interior sin cambiar comportamiento observable, verificado con tests. Reescritura desecha y rehace.
> > - **2.** Regla de tres (tercer `if` de tarifa → Strategy); preparatorio (extraer para entender dónde enganchar); limpieza (renombrar tras la feature).
> > - **3.** Nombres (misterioso), datos/estado (global mutable), acoplamiento (cadena), nombres/duplicación (función larga).
> > - **4.** Porque son la red que detecta si el cambio rompió algo; sin red no hay forma de saberlo.
> > - **5.** Un cambio que da miedo esconde varios cambios: extrae primero lo entendible y repite.

> [!example] 📋 Nivel 2 — Intermedio
>
> **6.** Tu clase `Pedido` valida, calcula, factura y notifica. ¿Qué smells huele y en qué orden los atacas?
>
> **7.** Un método usa 4 campos del cliente y 1 propio. ¿Qué smell es y qué técnica lo cura?
>
> **8.** Explica cambio divergente vs cirugía shotgun con un ejemplo de cada uno en el mismo sistema.
>
> **9.** ¿Cuándo conviene Introduce Parameter Object frente a seguir agregando parámetros? Da el umbral práctico.
>
> **10.** Diseña tu "ciclo de 5 minutos" personal para antes de cada commit.
>
> > [!success]- ✅ Respuestas — Nivel 2
> >
> > - **6.** Función larga + cambio divergente (+quizás envidia). Orden: envidia primero (mueve lo ajeno), luego extrae por misión.
> > - **7.** Envidia de funcionalidad → Move Function a Cliente.
> > - **8.** Divergente: 1 clase, 5 motivos de cambio. Shotgun: 1 cambio, 8 archivos. Misma enfermedad (mala distribución), síntomas opuestos.
> > - **9.** Desde 3-4 parámetros relacionados: el objeto agrupa lo que siempre viaja junto.
> > - **10.** Respuesta libre guiada: detectar → 1 técnica → tests → commit chico.

> [!example] 📋 Nivel 3 — Avanzado
>
> **11.** Argumenta por qué "refactorizar código que nadie toca" destruye valor aunque mejore el código.
>
> **12.** Un equipo quiere "semana de refactor total, sin features". Evalúa con los 3 momentos de Fowler y propón alternativa.
>
> **13.** ¿Cómo se relaciona YAGNI con la decisión de NO atacar un smell visible? Da criterios.
>
> **14.** Diseña una guía de 1 página para tu equipo: cuándo refactorizar, cuándo no, y cómo verificarlo.
>
> **15.** Conecta falsabilidad (Martin, cap. 4) con la red de tests: ¿por qué un código no testeable no es refactorizable?
>
> > [!success]- ✅ Respuestas — Nivel 3
> >
> > - **11.** Riesgo sin retorno: cada cambio puede romper lo estable y nadie usará la mejora. Valor = mejora × probabilidad de tocarlo.
> > - **12.** Viola los 3 momentos (ninguno pide pausar todo): mejor refactor continuo atado a features (preparatorio + limpieza por sprint).
> > - **13.** Si el código no está en el camino de trabajo próximo, el smell es inventario, no tarea (ver diagrama de decisión).
> > - **14.** Respuesta libre guiada: momentos, ciclo 5 min, regla 1-1-1, verificación con tests.
> > - **15.** Sin tests no hay forma de refutar que algo se rompió: el cambio no es falsable, luego no es seguro.

---

## 📋 Resumen Ejecutivo

> [!summary] 📋 Lo Esencial
>
> - **Refactorizar** = reestructurar sin cambiar comportamiento, con tests en verde.
> - **3 momentos:** regla de tres, preparatorio, limpieza. **Ciclo:** 5 minutos por paso.
> - **12 smells** en 3 familias, cada uno con su técnica de cura.
> - Solo se ataca el smell del código que vas a tocar.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
>
> - [ ] Defino refactor y distingo los 3 momentos con ejemplo.
> - [ ] Clasifico 12 smells por familia con su técnica.
> - [ ] Describo el ciclo de 5 minutos sin mirar.

> [!note] 🎯 Nivel Intermedio
>
> - [ ] Ordeno ataques multi-smell (envidia primero).
> - [ ] Decido con el diagrama si un smell se ataca hoy o se anota.
> - [ ] Distingo cambio divergente de cirugía shotgun en código real.

> [!note] 🎯 Nivel Avanzado
>
> - [ ] Evalúo "semanas de refactor" con criterio Fowler.
> - [ ] Escribo la guía de refactor de 1 página de mi equipo.
> - [ ] Conecto falsabilidad con red de tests correctamente.

---

## 📊 Resumen Visual

> [!note] 🗺️ Diagrama — Resumen Visual
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u4-01-03-mind.svg]]
>
> **Se lee así:** es un mapa mental con raíz **Refactor** y tres ramas. **Cuándo** lista los tres
> momentos de Fowler: **regla de tres**, **preparatorio** y **limpieza**. **Smells** agrupa lo
> que vas a encontrar en **nombres**, **datos** y **acoplamiento**. **Cómo** fija el ritmo:
> **1 técnica**, **tests verdes** y **commit chico**.
>
> **Por qué importa:** el mapa junta las tres preguntas de la unidad en un solo lugar: cuándo se
> refactoriza, qué se busca y con qué ritmo se avanza. La rama **Cómo** es la que evita el error
> típico de la unidad: tocar cinco cosas y commitear una sola vez al final.
>
> **Ejemplo:** en el proyecto de curso de ESPOL, la **regla de tres** aparece cuando el tercer
> `if` de tarifa te obliga a generalizar, y el **commit chico** es el que te deja revertir solo
> esa extracción si el review la rechaza.

> [!success] 🔍 Comparación Final
>
> | Aspecto | Parche Encima | Refactor Continuo |
> |:---|:---|:---|
> | **Riesgo** | ❌ Crece en silencio | ✅ Tests por paso |
> | **Decisión** | Adivinada | Con diagrama propio |
> | **Alcance** | Todo lo feo | Solo tu camino |
> | **Uso Recomendado** | Emergencia con ticket | ✅ **Rutina diaria** |

---

## 🚀 Próximos Pasos

> [!quote] 🌟 Continuando
>
> **Has aprendido:**
>
> ✅ Definición + 3 momentos + ciclo de 5 minutos
> ✅ 12 smells con cura + diagrama de decisión propio
> ✅ 3 errores numerados + falsabilidad
>
> **Próximo tema:**
>
> | Tema | Qué verás | Por qué importa |
> |:---|:---|:---|
> | **Catálogo Fowler** | Extract, Move, Rename paso a paso | Las manos del refactor |

---

## 🔁 Repaso SR (flashcards)

#flashcards/diseno-u4

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Refactorizar qué es?::Reestructurar sin cambiar comportamiento, con tests en verde. <!--SR:!2027-02-15,1,250-->
> - ¿3 momentos para hacerlo?::Regla de tres + preparatorio + limpieza. <!--SR:!2027-02-15,1,250-->
> - ¿Ciclo de trabajo?::5 minutos por paso. <!--SR:!2027-02-15,1,250-->
> - ¿12 smells organizados cómo?::En 3 familias, cada uno con su técnica de cura. <!--SR:!2027-02-15,1,250-->
> - ¿Qué smell ataco?::Solo el del código que voy a tocar. <!--SR:!2027-02-15,1,250-->

---

## 🔗 Conexiones

> [!note] 🔗 Conexiones tipadas
>
> - [[../Unidad 1 - Introducción al diseño/04 - Principios SOLID|tipo:prerequisito|SOLID orienta qué se considera buen diseño al refactorizar]]
> - [[../Unidad 4 - Refactorización/02 - Catálogo esencial de Fowler, Extract Move Rename|tipo:ampliación|Las técnicas concretas que curan cada smell]]
> - [[../Unidad 5 - Pruebas unitarias/01 - Pruebas unitarias con JUnit 5|tipo:prerequisito|La suite verde es la red de seguridad del refactor]]
> - [[../Unidad 1 - Introducción al diseño/02 - Principios de diseño, cohesión y acoplamiento|tipo:ver_también|Cohesión y acoplamiento como criterio de diseño sano]]
> - [[../Unidad 2 - Diseño orientado a objetos/05 - Del diagrama de clases al código|tipo:ver_también|Refactorizar también alinea código y diagrama]]

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../Diseño de Software|tipo:referencia|Diseño de Software]]
> - Siguiente: [[02 - Catálogo esencial de Fowler, Extract Move Rename|tipo:ver_también]]
> - Syllabus: [[../Bienvenida y Syllabus Diseño de Software|tipo:referencia|Bienvenida y Syllabus Diseño de Software]]

---

## 📚 Referencias

> [!quote] 📖 Fuentes
>
> - M. Fowler, K. Beck, *Refactoring*, 2nd ed., caps. 1-4 (definición, cuándo, smells).
> - R. C. Martin, *Clean Architecture*, cap. 4 (falsabilidad y tests).
> - Sílabo CCPG1042, Unidad 4: refactorización (5h).

---

**Tags:** #CCPG1042 #unidad4 #refactoring #smells #diseno-software
