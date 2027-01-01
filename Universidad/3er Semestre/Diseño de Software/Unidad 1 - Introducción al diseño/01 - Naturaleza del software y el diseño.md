---
dg-publish: true
tags: [CCPG1042, unidad1, software, diseno, diseno-software]
version: "1.2.0"
changelog:
  - v: "1.2.0"
    date: "2026-12-31"
    changes: "Alineación explícita de tablas, Pie de imagen numerado con fuente en los 7 visuales, metadata en snippets Java, enlaces tipados, frontmatter de calidad, diagramas renombrados a u1-01-XX, secciones reordenadas y 6 tarjetas SR nuevas."
  - v: "1.1.0"
    date: "2026-12-30"
    changes: "Migración al contrato maestro v4 (R1–R33) y separación de callouts contiguos para el render en Obsidian."
  - v: "1.0.0"
    date: "2026-11-10"
    changes: "Versión inicial de la nota."
quality:
  read_time_min: 18
  difficulty: 2
  completeness: 1.00
  prerequisites:
    - Programación orientada a objetos básica (clases y objetos)
    - Lectura básica de diagramas UML
---

# 🏗️ Naturaleza del Software y el Diseño

## 🎯 Introducción

> [!info] 💡 ¿Por Qué Diseñar Antes de Codificar?
>
> El **diseño de software** es el puente entre los requerimientos y el código: decide la arquitectura, los componentes y sus interfaces *antes* de que programar sea caro de corregir.
>
> **Importancia histórica:** en 1968, la OTAN organizó la primera **Conferencia de Ingeniería de Software** en Garmisch, Alemania, para enfrentar lo que se llamó la **"crisis del software"**: proyectos que se entregaban tarde, sobre presupuesto y con errores, porque se programaba sin método ni diseño previo. De ahí nace la idea de tratar el desarrollo de software como una disciplina de ingeniería —con procesos, modelos y diseño formal— y no como un oficio artesanal improvisado.
>
> **Relevancia actual:** esa misma crisis se repite a pequeña escala en cualquier proyecto sin diseño: metodologías ágiles, DevOps y arquitecturas de microservicios modernas siguen dependiendo de decisiones de diseño explícitas (aunque se tomen de forma iterativa) para no colapsar bajo su propio peso al crecer.
>
> **Analogía del mundo real:** piensa en construir una casa:
>
> - **Sin diseño** → Pegas ladrillos y descubres que la puerta no abre (refactor gigante).
> - **Con diseño** → Planos, cimientos y tuberías definidos antes del primer ladrillo.
> - **Software** → Instrucciones + estructuras de datos + documentación que lo describe.
> - **Diseño** → El plano: qué piezas existen y cómo se conectan.
>
> | Razón | Codificar Directo | Diseñar Primero |
> |:---|:---|:---|
> | **Cambios** | Rompen todo (alto acoplamiento) | Localizados en un componente |
> | **Mantenimiento** | Solo el autor entiende | Cualquiera lee el modelo UML |
> | **Calidad** | Se prueba al final | Se valida desde el modelo |
> | **Equipo** | Pisan su código | Interfaces claras, trabajo paralelo |

> [!note] 🗺️ Diagrama — Introducción
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u1-01-01-graph.svg]]
>
> **Pie de imagen:**
>
> 1. **Requerimientos:** punto de partida del flujo.
> 2. **¿Diseñas?:** decisión central entre código directo y modelo de diseño.
> 3. **Rama sin diseño:** todo conectado, cambios caros y deuda técnica.
> 4. **Rama con diseño:** arquitectura clara, componentes con UML y cambios más baratos.
>
> **Se lee así:** El diagrama parte de los *Requerimientos* y abre la pregunta "¿Diseñas?". Si la respuesta es "código directo", las consecuencias son que todo queda conectado, los cambios se vuelven caros, aparece la deuda técnica y el proyecto queda frágil. Si la respuesta es "modelo de diseño", se llega a arquitectura clara, componentes con UML, cambios baratos y un producto mantenible.
>
> **Por qué importa:** convierte una decisión de fondo —diseñar o no— en una cadena de consecuencias visibles, que es la misma comparación de la tabla "Codificar Directo / Diseñar Primero" de arriba.
>
> **Ejemplo:** en el proyecto de curso de ESPOL, escribir el modelo UML antes de abrir el IDE es lo que evita quedarse en la rama "todo conectado" y "cambios caros".

---

## 📐 Definiciones Formales: Ingeniería de Software

> [!note] 📋 Definición (IEEE)
>
> El **IEEE** define la ingeniería de software como: *"la aplicación de un enfoque sistemático, disciplinado y cuantificable al desarrollo, operación y mantenimiento del software."*
>
> En la práctica, esto se traduce en tres capas que trabajan juntas:
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u1-01-02-graph.svg]]
>
> **Pie de imagen:**
>
> 1. **Compromiso con la calidad:** idea que encabeza la cadena.
> 2. **Proceso:** marco de trabajo que organiza el desarrollo.
> 3. **Métodos:** técnicas concretas de diseño, pruebas y modelado.
> 4. **Herramientas:** soporte automatizado (UML, Git, IDEs).
>
> **Se lee así:** La figura arranca en "Un compromiso con la calidad" y se despliega en tres capas encadenadas: *Proceso* (cómo organizas el trabajo), *Métodos* (las técnicas concretas: diseño, pruebas) y *Herramientas* (UML, IDEs, control de versiones). Son las tres capas con las que la nota glosa la definición del IEEE.
>
> **Por qué importa:** sitúa esta materia dentro del proceso: el diseño es una de las técnicas de la capa de métodos, y se apoya en las herramientas de la tercera.
>
> **Ejemplo:** en el proyecto de curso de ESPOL, el proceso es el Scrum del semestre, el método es el diagrama UML de clases y la herramienta es el IDE con Git.
>
> - **Proceso:** el marco de trabajo (ej. ágil, cascada) que organiza cuándo ocurre cada actividad.
> - **Métodos:** las técnicas concretas — cómo modelar requerimientos, cómo diseñar, cómo probar.
> - **Herramientas:** el soporte automatizado o semiautomatizado de los métodos (UML, Git, IDEs).
>
> El **diseño** (esta materia) vive dentro de "métodos" — es una de las técnicas centrales de todo el proceso.

---

## 🧵 Qué es el Software (Pressman cap. 1)

> [!note] 🎨 Definición Operativa — Tres Caras del Mismo Producto
>
> **Software = instrucciones + estructuras de datos + documentación.** No es solo código: incluye lo que permite operar y mantener el programa.
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u1-01-03-graph.svg]]
>
> **Pie de imagen:**
>
> 1. **Necesidad:** origen del desarrollo.
> 2. **Instrucciones:** programas que ejecutan el comportamiento.
> 3. **Datos:** estructuras que manipulan las instrucciones.
> 4. **Documentación:** descripción de la operación y el uso.
> 5. **Software útil:** resultado de las tres capas juntas.
>
> **Se lee así:** Es una cadena de cuatro pasos: *Necesidad* → *Instrucciones* → *Datos* → *Documentación* → *Software útil*. La necesidad se convierte en instrucciones ejecutables, esas instrucciones manipulan estructuras de datos, y todo eso queda documentado; solo con las tres capas se llega a un software que realmente sirve.
>
> **Por qué importa:** muestra que el software no es solo código: sin datos no hay programa que corra, y sin documentación nadie puede operarlo ni mantenerlo.
>
> **Ejemplo:** en un sistema de matrícula de ESPOL, las clases Java son las instrucciones, la base de datos con los estudiantes son los datos, y el README con los diagramas UML es la documentación.
>
> | Cara | Qué es | Ejemplo en tu proyecto |
> |:---|:---|:---|
> | **Instrucciones** | Programas que se ejecutan | Clases Java del sistema |
> | **Datos** | Estructuras que manipulan | Modelos, archivos, BD |
> | **Documentación** | Describe operación y uso | Diagramas UML + README |

> [!info] 📖 El deck de cátedra: qué es diseño de software (01b, pp. 4-13)
> *"Diseño de software es un proceso que define la arquitectura, co…"* — el deck abre así y de ahí sale el **modelo general de proceso de diseño** que aparece en la p. 5.
>
> **Se lee así:** La apertura del deck distingue dos sentidos: el diseño de software puede ser un proceso o el resultado de ese proceso. El proceso, según SWEBOK, "define la arquitectura, componentes, interfaces y otras características de un sistema o un componente"; el resultado, según Sommerville, es "una descripción de la estructura del software a ser implementado, los modelos de datos y estructuras usadas por el sistema, las interfaces entre los componentes del sistema y, algunas veces, los algoritmos utilizados". De ahí sale el modelo general de proceso de diseño con entradas, actividades y salidas.
>
> **Por qué importa:** los dos sentidos conviven en la carrera —el boceto UML que uno hace es el proceso, y el diagrama que entrega es el resultado— y confundirlos lleva a hacer el diagrama como trámite posterior, que es el Error 2 de esta nota.
>
> **Ejemplo:** en el proyecto de ESPOL, el boceto de clases en el pizarrón es el proceso de diseño y el UML versionado en el repositorio es su resultado.

> [!note] 🖼️ captura 01b-p5 — Qué es el Software (Pressman cap. 1)
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p5.png]]
>
> **Pie de imagen:**
>
> 1. **Design inputs:** entradas del proceso de diseño.
> 2. **Design activities:** diseño de interfaces, selección y diseño de componentes y diseño de base de datos.
> 3. **Design outputs:** artefactos que salen del proceso y guían la construcción.
>
> **Fuente:** deck 01b, p. 5 (modelo general del proceso de diseño).
>
> **Se lee así:** La figura es un modelo general de proceso de diseño con tres bandas: *Design inputs* (entradas), *Design activities* (interface design, component selection and design, database design) y *Design outputs* (salidas). Las actividades de diseño dibujadas son justamente las tres que producen los artefactos que entrega esta materia.
>
> **Por qué importa:** muestra que el diseño no es un paso único, sino entradas → actividades → salidas, y que las salidas (interfaces, componentes, base de datos) son lo que después se construye.
>
> **Ejemplo:** en un proyecto de ESPOL, el diagrama de clases y el modelo de datos son las "design outputs" que salen de las actividades de diseño de interfaces y de base de datos del diagrama.

> [!note] 💡 Los 7 principios de diseño del deck (pp. 6-13)
>
> **Los 7 principios de diseño del deck (pp. 6-13):** cada uno tiene su diapositiva con la definición textual, y varios reaparecen en [[02 - Principios de diseño, cohesión y acoplamiento]].

> [!note] 📊 Tabla — Qué es el Software (Pressman cap. 1)
>
> | # | Principio | La frase del deck |
> |:---:|:---|:---|
> | 1 | **Abstracción** | Vista de un objeto enfocándose en la información relevante a un propósito particular e ignorando el resto |
> | 2 | **Acoplamiento** | Grado de interdependencia entre módulos (el otro par es la cohesión) |
> | 3 | **Descomposición y modularización** | El software se divide en componentes más pequeños con interfaces |
> | 4 | **Encapsulamiento y ocultamiento de información** | Agrupar los detalles internos de una abstracción y protegerlos |
> | 5 | **Separación de interfaz e implementación** | Especificar el componente por su interfaz pública (conocida) |
> | 6 | **Suficiencia, completitud y primitivismo** | Cada componente debe tener lo suficiente y nada de más |
> | 7 | **Separación de preocupaciones** | Cada área de interés (concern) vive en su propio lugar |

> [!note] 💡 Qué es el Software (Pressman cap. 1)
>
> La p. 13 desarrolla el último con su figura — la separación de preocupaciones es la idea detrás de las capas y de MVC:

> [!note] 🖼️ captura 01b-p13 — Qué es el Software (Pressman cap. 1)
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p13.png]]
>
> **Pie de imagen:**
>
> 1. **Presentational (visual design) Concerns:** vista de presentación de la interfaz.
> 2. **Services (conditions for data & business) Concerns:** vista de servicios con datos y reglas de negocio.
> 3. **Separación de preocupaciones:** cada vista concentra un área de interés para reducir la complejidad.
>
> **Fuente:** deck 01b, p. 13 (principio 7: separación de preocupaciones).
>
> **Se lee así:** La diapositiva enuncia el principio 7, "separación de preocupaciones": una preocupación (*concern*) es un área de interés del diseño, y la arquitectura debe tener vistas de preocupaciones que permitan concentrarse en pocas cosas a la vez para reducir la complejidad. La figura lo ilustra con dos vistas: *Presentational (visual design) Concerns* y *Services (conditions for data & business) Concerns*.
>
> **Por qué importa:** es la idea detrás de las capas y de MVC que la nota menciona justo antes: si cada vista se ocupa de un área, la complejidad se reparte en vez de acumularse.
>
> **Ejemplo:** en un sistema web de ESPOL, la vista de presentación (HTML/CSS) y la vista de servicios (reglas de negocio y acceso a datos) son las dos vistas de preocupaciones que separa la figura.

> [!success] 📋 Por Qué el Software NO es Como el Hardware
>
> Pressman señala tres diferencias fundamentales entre software y hardware que justifican por qué el software necesita un tipo distinto de ingeniería:
>
> | Característica | Hardware | Software |
> |:---|:---|:---|
> | **Se fabrica o se construye** | Se **manufactura** en serie (misma pieza, miles de copias idénticas) | Se **diseña/construye**; cada copia es una reproducción perfecta y gratuita del original — el costo está en construir el *primero*, no en copiarlo |
> | **Desgaste con el uso** | Se **desgasta físicamente** (fricción, fatiga de materiales) | **No se desgasta** — una función que funcionaba hace 5 años funciona igual hoy si nadie la tocó |
> | **Deterioro** | Sigue una curva de fallas conocida ("curva de bañera": fallas tempranas por defectos de fábrica, vida útil estable, fallas por desgaste al final) | **Se deteriora por los cambios**: cada modificación mal planeada introduce nuevos defectos y aumenta la complejidad — a esto se le llama *entropía del software* |
> | **Reparación** | Reemplazar la pieza dañada restaura el sistema | "Reparar" un defecto a veces introduce otro — el software no tiene piezas físicas intercambiables, solo lógica interconectada |

> [!tip] 🎯 Caso límite: la "curva de bañera" del software
>
> En hardware, la tasa de fallas grafica una curva en forma de "U" o bañera: alta al inicio (defectos de fabricación), baja y estable en medio (vida útil), alta al final (desgaste). El software **no sigue esta curva** — idealmente, su tasa de fallas debería mantenerse baja y constante si nadie lo toca. En la práctica, cada vez que se modifica (un parche, una nueva función) la tasa de fallas **sube temporalmente** antes de volver a estabilizarse, y con cada cambio mal diseñado, el nivel base de fallas tiende a subir un poco más que la vez anterior. Esa acumulación progresiva de deterioro por cambios sin control es exactamente lo que el diseño cuidadoso busca frenar.

---

## 🗂️ Tipos de Aplicaciones de Software

> [!note] 📋 Categorías según Pressman
>
> No todo software se diseña igual — el tipo de aplicación condiciona qué tan crítico es el diseño previo:
>
> | Tipo | Qué hace | Ejemplo |
> |:---|:---|:---|
> | **Software de sistema** | Da servicio a otros programas (SO, drivers, compiladores) | Linux kernel, un driver de impresora |
> | **Software de aplicación** | Resuelve una necesidad específica del usuario/negocio | Un ERP, un editor de texto |
> | **Software científico/de ingeniería** | Cálculo numérico intensivo, simulaciones | Software de análisis estructural, clima |
> | **Software embebido** | Vive dentro de un dispositivo, controla hardware específico | Firmware de un microondas, un ECU automotriz |
> | **Software de línea de producto** | Una base de código, muchas variantes configurables | Un mismo CRM adaptado por industria |
> | **Aplicaciones web y móviles** | Distribuidas, interfaces ricas, consumo de APIs | Tu proyecto de NexusFS, apps de banca |
> | **Software con IA** | Usa técnicas no algorítmicas tradicionales (aprendizaje, inferencia) | Sistemas de recomendación, visión por computadora |
>
> **Por qué importa para diseño:** entre más crítico y de mayor escala sea el tipo de aplicación (ej. software embebido en un marcapasos vs. un script personal), más riguroso debe ser el proceso de diseño previo — el costo de un defecto no es el mismo.

---

## 🔍 Dónde Vive el Diseño en el Proceso

> [!example] 🧪 Del Requerimiento al Código
>
> 1. **Requerimientos** (qué debe hacer) → Pressman cap. 7-8.
> 2. **DISEÑO** (cómo lo hará): arquitectura → componentes → interfaces → **esta materia**.
> 3. **Construcción** (código + versiones + pruebas) → Unidades 4-5.
> 4. **Validación** (¿cumple?) → pruebas unitarias + proyecto final.
>
> **Regla de oro:** si no puedes dibujarlo en UML, aún no lo entiendes lo suficiente para codificarlo.

> [!warning] ⚠️ Por Qué Diseñar Temprano Sale Más Barato
>
> Existe un principio ampliamente documentado en ingeniería de software (curva de costo de Boehm): **el costo de corregir un defecto crece exponencialmente** mientras más tarde se detecta en el ciclo de vida del proyecto.
>
> | Etapa donde se detecta el error | Costo relativo de corregirlo |
> |:---|:---:|
> | Durante el diseño (pizarrón, UML) | 1x (el más barato: borras y rehaces) |
> | Durante la construcción (código) | 5x-10x |
> | Durante las pruebas | 10x-20x |
> | Después de entregado al cliente | 100x o más |
>
> Un error de arquitectura detectado en un diagrama cuesta una conversación de 10 minutos; el mismo error detectado en producción puede costar semanas de reescritura.

> [!note] 📋 Las Cuatro Vistas del Diseño de Software
>
> El diseño de software no es una sola actividad — Pressman lo descompone en cuatro niveles, que se profundizarán en unidades posteriores de este curso:
>
> | Nivel | Qué decide | Se verá en |
> |:---|:---|:---:|
> | **Diseño de datos** | Estructuras de datos que soportan el software | Unidad 2 |
> | **Diseño arquitectónico** | Organización general en componentes/subsistemas | Unidad 2-3 |
> | **Diseño de interfaces** | Cómo se comunican los componentes entre sí y con el usuario | Unidad 3 |
> | **Diseño a nivel de componente** | Estructura interna detallada de cada módulo | Unidad 4 |

---

## 🗺️ ¿Cuánto Diseño Necesito? — Diagrama de Decisión

> [!note] 🗺️ Diagrama de Decisión — ¿Cuánto Diseño Necesito?
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u1-01-04-flow.svg]]
>
> **Pie de imagen:**
>
> 1. **Nuevo módulo o proyecto:** nodo de inicio.
> 2. **¿Más de 1 persona lo va a tocar?:** si no, evalúa si es un script desechable.
> 3. **¿Se va a mantener más de unas semanas?:** si no, código directo; si sí, se requiere diseño.
> 4. **¿Más de 7 clases sin agrupar?:** si sí, falta arquitectura y hay que definir subsistemas; si no, basta un boceto UML.
>
> **Se lee así:** Es un árbol de decisión que parte de "Nuevo módulo o proyecto" y pregunta primero "¿Más de 1 persona lo va a tocar?". Si la respuesta es "Sí", se sigue con "¿Se va a mantener más de unas semanas?"; si es "No, soy solo yo" y además "No, script desechable", el diagrama concluye que el código directo es aceptable. Si el módulo sí se mantiene, aparece la pregunta "¿Más de 7 clases sin agrupar?": con más de 7 clases falta arquitectura y hay que definir subsistemas; con menos, basta un boceto UML y seguir adelante.
>
> **Por qué importa:** da un criterio verificable para calibrar cuánto diseño hacer, en lugar de aplicar siempre el mismo nivel de formalidad.
>
> **Ejemplo:** en un trabajo en grupo de ESPOL con un módulo que vive más de un semestre, el diagrama lleva a la rama "diseña arquitectura e interfaces antes de codear".

> [!tip] 💡 Lectura del diagrama
>
> El diseño formal no es un trámite obligatorio para absolutamente todo — un script de uso personal y desechable no lo necesita. Pero en cuanto hay **más de una persona involucrada** o el código **va a vivir más de unas semanas**, el costo de no diseñar (ver la curva de Boehm) supera por mucho el tiempo invertido en el boceto previo.

---

## ⚠️ Problemas Comunes y Soluciones

> [!danger] ❌ Error 1: "Diseñar es Perder Tiempo" (viola **diseño previo/costo de Boehm**)
>
> **Síntomas:** saltan al IDE directamente; a mitad del proyecto nadie sabe qué clase hace qué.
>
> ```java title="Sistema.java" lang="java"
> // ❌ EL ERROR ESTÁ AQUÍ: se codificó sin diagrama previo; una clase lo hace todo
> class Sistema {
>     void matricular() { /* + cobrar + reportar + enviar mails, todo aquí */ }
> }
> ```
>
> **Solución:**
>
> - 30 min de modelo (diagrama de clases borrador) antes de cada módulo nuevo.
> - Si el diagrama tiene más de 7 clases sin agrupar, falta arquitectura (ver nota 02 y Unidad 2).

> [!danger] ❌ Error 2: Confundir "Documentar" con "Diseñar" (viola **diseño como herramienta previa**)
>
> **Síntomas:** se hace el diagrama UML *después* de terminar el código, solo para "cumplir con la entrega" — el diagrama no refleja decisiones reales, solo describe lo que ya se hizo por accidente.
>
> - ❌ **EL ERROR ESTÁ AQUÍ:** el UML nace del código, no de decisiones — ningún diagrama influyó en nada.
>
> **Solución:** el diagrama debe preceder al código y ser una herramienta de pensamiento, no un formalismo posterior. Si cambia el código, el diagrama también debe actualizarse — ambos documentan la misma verdad.

> [!danger] ❌ Error 3: Sobre-diseñar un Proyecto Pequeño (viola **proporcionalidad del diseño**)
>
> **Síntomas:** se invierten días en diagramas UML exhaustivos y patrones de diseño complejos para un script de una sola clase que se usará una vez.
>
> ```java title="Limpiador.java" lang="java"
> // ❌ EL ERROR ESTÁ AQUÍ: abstracción sin segunda variante que la justifique (YAGNI)
> interface Limpiador { void limpiar(String ruta); }
> class LimpiadorUnico implements Limpiador {
>     public void limpiar(String ruta) { /* único uso, una sola vez */ }
> }
> ```
>
> **Solución:** el nivel de diseño debe ser proporcional a la vida útil y complejidad esperada del software (ver el diagrama de decisión de esta nota) — diseñar de más es tan costoso como no diseñar.

---

## 🎯 Mejores Prácticas

> [!tip] 🏆 Checklist de Apertura
>
> **1. Todo módulo nuevo nace en el pizarrón, no en el IDE**
>
> Requerimiento → boceto UML → critícalo con tu equipo → recién codea.
>
> **2. Documenta mientras diseñas**
>
> El diagrama ES documentación: guárdalo en el repo junto al código, y actualízalo si el diseño cambia.
>
> **3. Conecta con POO (tu prerrequisito)**
>
> Pilares + UML básico de POO son el piso; aquí construyes la casa.
>
> **4. Calibra el esfuerzo de diseño al proyecto**
>
> No todo necesita arquitectura de microservicios — usa el diagrama de decisión de esta nota para no sobre-diseñar ni sub-diseñar.

---

## 📝 Ejercicios Propuestos

> [!example] 📋 Nivel 1 — Básico
>
> **1.** Define software con tus propias palabras usando las "tres caras" (instrucciones, datos, documentación).
>
> **2.** Menciona dos diferencias entre software y hardware según Pressman.
>
> **3.** ¿En qué etapa del proceso (requerimientos, diseño, construcción, validación) se decide la arquitectura de un sistema?
>
> **4.** Clasifica según el tipo de aplicación: (a) un firmware de termostato inteligente, (b) un sistema de nómina de una empresa.
>
> **5.** ¿Qué significa que el software "se deteriora" en vez de "desgastarse"?
>
> > [!success]- ✅ Respuestas — Nivel 1
> >
> > - **1.** Software es el conjunto de instrucciones ejecutables, las estructuras de datos que manipulan, y la documentación que describe su operación y uso — no es solo el código.
> > - **2.** Ej.: el hardware se manufactura en serie y se desgasta físicamente; el software se construye una vez (las copias son gratuitas) y no se desgasta, solo se deteriora por cambios mal gestionados.
> > - **3.** En la etapa de **diseño**, después de los requerimientos y antes de la construcción.
> > - **4.** (a) Software embebido. (b) Software de aplicación.
> > - **5.** El software no sufre fricción ni fatiga de materiales; su calidad empeora cuando se le hacen modificaciones sin control, acumulando complejidad y defectos (entropía del software).

> [!example] 📋 Nivel 2 — Intermedio
>
> **6.** Explica con tus palabras la "curva de costo de Boehm" y por qué justifica diseñar antes de codificar.
>
> **7.** Un compañero de equipo dice: "Hagamos el diagrama UML al final, para que coincida exactamente con el código que ya escribimos." ¿Qué error está cometiendo? Relaciónalo con los errores comunes de esta nota.
>
> **8.** Describe las tres capas de la definición de ingeniería de software del IEEE (proceso, métodos, herramientas) con un ejemplo de cada una en un proyecto propio.
>
> **9.** ¿Por qué un software de línea de producto (ej. un mismo CRM configurado para distintas industrias) depende más del diseño previo que una aplicación de un solo propósito?
>
> **10.** Usando el diagrama de decisión de la nota, justifica si un script personal de limpieza de archivos (uso único, solo tú lo usas) necesita diseño formal previo.
>
> > [!success]- ✅ Respuestas — Nivel 2
> >
> > - **6.** La curva muestra que el costo de corregir un error crece exponencialmente cuanto más tarde se detecta: barato en el diseño (solo rehacer un diagrama), carísimo después de entregado al cliente (requiere parches, pruebas de regresión, posible daño reputacional).
> > - **7.** Está confundiendo "documentar" con "diseñar" (Error 2) — el diagrama dejó de ser una herramienta de pensamiento previo y se volvió un trámite posterior que no influyó en ninguna decisión real.
> > - **8.** Respuesta libre guiada por el ejemplo del tema — proceso: metodología usada (ágil/cascada); métodos: técnica de diseño o prueba aplicada; herramientas: UML, Git, IDE usados.
> > - **9.** Porque los cambios en una base de código compartida por múltiples variantes se propagan a todas ellas — sin una arquitectura clara que aísle lo específico de cada industria, un cambio para un cliente puede romper el producto para otro.
> > - **10.** Según el diagrama: una sola persona lo usa y es desechable (no se mantiene por semanas) → código directo es aceptable, no requiere diseño formal.

> [!example] 📋 Nivel 3 — Avanzado
>
> **11.** Argumenta por qué la "crisis del software" de los años 60 llevó a tratar el desarrollo como ingeniería y no como oficio artesanal. ¿Qué problema concreto resolvía ese cambio de enfoque?
>
> **12.** Un proyecto universitario de 3 personas crece de 5 a 15 clases sin agrupar en 3 semanas. Usando el contenido de esta nota, diagnostica qué está fallando y qué acción tomar.
>
> **13.** Compara el concepto de "deterioro por cambios" del software con el concepto de deuda técnica (investiga brevemente si no te resulta familiar). ¿Son lo mismo o se relacionan?
>
> **14.** Diseña (en prosa, sin UML) un caso hipotético donde sobre-diseñar un proyecto pequeño resultó más costoso que no diseñar en absoluto. Usa el diagrama de decisión de la nota para justificar dónde se desvió la decisión correcta.
>
> **15.** Relaciona las "cuatro vistas del diseño" (datos, arquitectónico, interfaces, componente) con las tres capas de la definición IEEE de ingeniería de software (proceso, métodos, herramientas). ¿En cuál capa encajan las cuatro vistas?
>
> > [!success]- ✅ Respuestas — Nivel 3
> >
> > - **11.** Antes de tratarlo como ingeniería, el desarrollo dependía completamente de la habilidad individual del programador, sin proceso repetible ni forma de estimar costos o detectar errores temprano — de ahí los sobrecostos y retrasos masivos que motivaron la conferencia de la OTAN de 1968.
> > - **12.** Según el Error 1 de esta nota, 15 clases sin agrupar en un proyecto de varias personas es una señal clara de que falta arquitectura — la acción es pausar la construcción y definir subsistemas/agrupaciones antes de seguir agregando clases.
> > - **13.** Se relacionan estrechamente: la deuda técnica es, en esencia, una forma de medir el deterioro acumulado por decisiones de diseño pospuestas o atajos tomados bajo presión — "pagar" la deuda es básicamente rediseñar lo que se dejó sin estructurar.
> > - **14.** Respuesta libre — debe identificar el punto del diagrama de decisión donde se sobreestimó la necesidad de diseño (ej. tratar un script desechable como si fuera un sistema de larga vida).
> > - **15.** Las cuatro vistas del diseño son parte de la capa de **métodos** — son las técnicas concretas que se aplican dentro del proceso de ingeniería de software.

---

## 📋 Resumen Ejecutivo

> [!summary] 📋 Lo Esencial
>
> - El **software** son instrucciones + datos + documentación — no solo código.
> - A diferencia del hardware, el software **no se desgasta físicamente**, pero **se deteriora con cambios mal gestionados** (entropía del software).
> - El **diseño** ocurre entre los requerimientos y la construcción, y define arquitectura, datos, interfaces y componentes.
> - La **curva de costo de Boehm** justifica diseñar temprano: un error cuesta exponencialmente más mientras más tarde se detecta.
> - El esfuerzo de diseño debe ser **proporcional** al proyecto — ni sub-diseñar (caos) ni sobre-diseñar (desperdicio) un proyecto pequeño y desechable.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
>
> - [ ] Defino software usando sus tres caras (instrucciones, datos, documentación).
> - [ ] Explico al menos dos diferencias entre software y hardware.
> - [ ] Ubico la etapa de diseño dentro del proceso general de desarrollo.

> [!note] 🎯 Nivel Intermedio
>
> - [ ] Explico la curva de costo de Boehm y su implicación práctica para diseñar temprano.
> - [ ] Distingo las tres capas de la definición IEEE de ingeniería de software (proceso, métodos, herramientas).
> - [ ] Clasifico un software dado según su tipo de aplicación y explico por qué eso afecta cuánto diseño necesita.

> [!note] 🎯 Nivel Avanzado
>
> - [ ] Diagnostico cuándo un proyecto real necesita más o menos diseño formal, usando el diagrama de decisión.
> - [ ] Relaciono el deterioro del software con el concepto de deuda técnica.
> - [ ] Argumento históricamente por qué el desarrollo de software se convirtió en una disciplina de ingeniería.

---

## 📊 Resumen Visual

> [!note] 🗺️ Diagrama — Resumen Visual
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u1-01-05-mind.svg]]
>
> **Pie de imagen:**
>
> 1. **Software:** instrucciones, datos y documentación.
> 2. **Vs hardware:** no se fabrica en serie, no se desgasta y se deteriora por cambios.
> 3. **Tipos de aplicación:** sistema, aplicación, científico, embebido, línea de producto, web/móvil e IA.
> 4. **Ingeniería de software:** proceso, métodos (con el diseño dentro) y herramientas.
> 5. **Costo de cambio:** curva de Boehm → más barato diseñar temprano.
>
> **Se lee así:** Es el mapa mental de la unidad: *Software* (instrucciones, datos, documentación) frente a *Vs Hardware* (no se fabrica en serie, no se desgasta, se deteriora por cambios); los *tipos de aplicación* (sistema y aplicación, científico y embebido, línea de producto, web móvil e IA); la *ingeniería de software* (proceso, métodos, herramientas) y dentro de los métodos el *diseño* (datos, arquitectónico, interfaces, componente); y cierra con *costo de cambio* → *curva de Boehm* → "más barato temprano".
>
> **Por qué importa:** condensa en un solo mapa los cuatro bloques de la nota y deja visible que el costo de cambio es la bisagra entre todo lo anterior y la Curva de Boehm.
>
> **Ejemplo:** para repasar antes del control de ESPOL, este mapa sirve de índice: si no puedes explicar "curva de Boehm → más barato temprano", todavía no cerraste la unidad.

> [!success] 🔍 Comparación Final
>
> | Aspecto | Sin Diseño | Con Diseño |
> |:---|:---|:---|
> | **Cambios** | ❌ En cascada | ✅ Localizados |
> | **Equipo** | Se pisa | Interfaces claras |
> | **Costo de un error** | Crece exponencialmente con el tiempo | Se corrige barato, en el pizarrón |
> | **Uso Recomendado** | Scripts desechables de una persona | ✅ **Todo proyecto de curso o producción** |

---

## 🚀 Próximos Pasos

> [!quote] 🌟 Continuando
>
> **Has aprendido:**
>
> ✅ Qué es software y por qué se deteriora con cambios, no se desgasta
> ✅ Las cuatro vistas del diseño y dónde vive en el proceso
> ✅ La curva de costo de Boehm como justificación para diseñar temprano
> ✅ Cuándo el diseño formal es proporcional (y cuándo es excesivo)
>
> **Próximo tema:**
>
> | Tema | Qué verás | Por qué importa |
> |:---|:---|:---|
> | **Principios: abstracción, cohesión y acoplamiento** | Independencia funcional y ocultamiento de información | Base de todo diseño OO (Unidad 2) |

---

## 🔁 Repaso SR (flashcards)

#flashcards/diseno-u1

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Software en 3 caras (Pressman)?::Instrucciones + datos + documentación. <!--SR:!2027-02-15,1,250-->
> - ¿Hardware vs software (desgaste)?::Hardware se desgasta físicamente; software no se desgasta, se deteriora por cambios. <!--SR:!2027-02-15,1,250-->
> - ¿Curva de Boehm en 1 línea?::Corregir cuesta 1x en diseño y 100x+ en producción. <!--SR:!2027-02-15,1,250-->
> - ¿4 vistas del diseño?::Datos, arquitectónico, interfaces y componente. <!--SR:!2027-02-15,1,250-->
> - ¿3 capas IEEE?::Proceso (cómo organizas), métodos (técnicas) y herramientas (UML, Git, IDEs). <!--SR:!2027-02-15,1,250-->
> - ¿Tipos de aplicación según Pressman?::Sistema, aplicación, científico/ingeniería, embebido, línea de producto, web/móvil y con IA. <!--SR:!2027-02-15,1,250-->
> - ¿Error 2: documentar vs diseñar?::Hacer el UML después del código como trámite; el diagrama debe preceder y guiar las decisiones. <!--SR:!2027-02-15,1,250-->
> - ¿Error 3: sobre-diseñar?::Aplicar arquitectura o patrones complejos a un script pequeño o desechable; el diseño debe ser proporcional. <!--SR:!2027-02-15,1,250-->
> - ¿Qué decide el diagrama de decisión?::Si el módulo tiene más de un usuario y se mantiene semanas; con más de 7 clases sin agrupar falta arquitectura. <!--SR:!2027-02-15,1,250-->
> - ¿Dónde vive el diseño en las 3 capas IEEE?::En los métodos; se apoya en herramientas (UML, Git, IDE) dentro del proceso. <!--SR:!2027-02-15,1,250-->
> - ¿Origen del término ingeniería de software?::Conferencia de la OTAN de 1968 en Garmisch, ante la crisis del software. <!--SR:!2027-02-15,1,250-->

---

## 🔗 Conexiones

> [!note] 🔗 Conexiones tipadas
>
> - [[02 - Principios de diseño, cohesión y acoplamiento|tipo:ver_también|Principios de diseño, cohesión y acoplamiento: la nota siguiente]]
> - [[../Unidad 0 - Guias y Ejercicios/Material de clase/Caso SIEL - Modelo de Clases/Caso SIEL - Modelo de Clases|tipo:ejemplo|Caso SIEL: del problema al modelo de clases]]
> - [[../Unidad 0 - Guias y Ejercicios/Material de clase/Caso SIEL - Casos de Uso/Caso SIEL - Casos de Uso|tipo:ampliación|Caso SIEL: modelado con casos de uso]]

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - [[../Diseño de Software|tipo:referencia|Mapa de contenido de la materia]]
> - [[02 - Principios de diseño, cohesión y acoplamiento|tipo:ver_también|Siguiente tema: principios, cohesión y acoplamiento]]
> - [[../Bienvenida y Syllabus Diseño de Software|tipo:referencia|Syllabus y organización de la materia]]

---

## 📚 Referencias

> [!quote] 📖 Fuentes
>
> - R. Pressman, B. Maxim, *Software Engineering: A Practitioner's Approach*, 9th ed., McGraw-Hill — caps. 1 (La naturaleza del software) y 8 (Conceptos de diseño).
> - IEEE, *IEEE Standard Glossary of Software Engineering Terminology* — definición de ingeniería de software.
> - P. Naur, B. Randell (eds.), *Software Engineering: Report on a conference sponsored by the NATO Science Committee*, Garmisch, Alemania, 1968 — origen histórico del término "ingeniería de software".
> - Sílabo CCPG1042, Unidad 1: introducción al diseño (5h).

---

**Tags:** #CCPG1042 #unidad1 #software #diseno #diseno-software #crisis-del-software #ingenieria-de-software
