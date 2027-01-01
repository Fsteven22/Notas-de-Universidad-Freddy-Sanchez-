---
dg-publish: true
tags: [CCPG1042, unidad3, patrones, principios, diseno-software]
---

# 🧬 Qué es un Patrón de Diseño: GoF, Familias y Cuándo Aplicarlo

## 🎯 Introducción

> [!info] 💡 ¿Por Qué los Expertos Diseñan Parecido sin Copiarse?
>
> Un **patrón de diseño** es una solución probada a un problema recurrente, con nombre, contexto y consecuencias. No es código copiable: es una *idea* que adaptas. Shalloway lo resume: el verdadero poder de los objetos no es la herencia, es **encapsular comportamientos**.
>
> **Importancia histórica:** Christopher Alexander documentó patrones primero en arquitectura civil (*A Pattern Language*, 1977): soluciones a problemas de diseño de espacios que se repetían. La pandilla de los cuatro (Gamma, Helm, Johnson, Vlissides) importó la idea al software en 1994 con *Design Patterns* — 23 patrones que hoy son vocabulario estándar en cualquier entrevista técnica seria.
>
> **Relevancia actual:** decir "usé un Observer" comunica 3 clases en 1 palabra. No saber patrones te deja reinventando soluciones que otros ya probaron (y ya les dolieron).
>
> **Analogía del mundo real:** piensa en recetas de cocina:
>
> - **Sin patrón** → Cada cocinero inventa cómo freír un huevo (algunos lo queman).
> - **Con patrón** → "Salteado": técnica con nombre, pasos y casos donde funciona.
> - **Adaptar, no copiar** → Ajustas tiempos a tu cocina, como ajustas el patrón a tu dominio.
>
> | Razón | Reinventar | Usar Patrones |
> |:---|:---|:---|
> | **Calidad** | Descubres los errores en producción | Errores ya descubiertos por otros |
> | **Comunicación** | Explicas 5 clases una por una | Nombra el patrón y listo |
> | **Flexibilidad** | Cambios rompen todo | Lo que varía está encapsulado |
> | **Aprendizaje** | Años de cicatrices | Cicatrices ajenas, gratis |

> [!note] 🗺️ Diagrama — Introducción
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u3-01-01-graph.svg]]
>
> **Se lee así:** el diagrama es un árbol de decisión con una sola bifurcación. Arriba está
> **problema recurrente** y la pregunta **¿existe patrón?**. Si la respuesta es no, la rama ❌
> lleva a **invento propio**, y sus consecuencias son **prueba y error**, **deuda oculta** y
> que **nadie lo entiende**. Si la respuesta es sí, la rama ✅ lleva a **adapto patrón**, con
> **solución probada**, **nombre compartido** y **consecuencias conocidas**.
>
> **Por qué importa:** un patrón no es una receta que se copia, es una decisión que se justifica
> frente a la alternativa de inventar. Preguntar «¿existe patrón?» antes de abrir el IDE es
> justo lo que separa un diseño con nombre compartido de un invento propio que después nadie
> entiende.
>
> **Ejemplo:** en el SIEL trabajado en clase, antes de inventar una forma propia de registrar el
> resultado de un acta, se revisa si ese problema ya tiene un patrón conocido que aporte nombre
> compartido.

> [!info] 🖼️ Figura
>
> de un problema recurrente a un patrón — inventar algo propio o adaptar una solución probada con nombre compartido.

---

## 📐 Definiciones Formales: Patrones de Diseño y GoF

> [!note] 📋 Definiciones clave
>
> | Término | Definición formal |
> |:---|:---|
> | **Patrón de diseño** | Solución probada a un problema recurrente de diseño, con nombre, contexto y consecuencias. |
> | **GoF (Gang of Four)** | Grupo formado por Gamma, Helm, Johnson y Vlissides, autores del catálogo de 23 patrones de 1994. |
> | **Patrón creacional** | Patrón que resuelve la creación de objetos y oculta la clase concreta instanciada. |
> | **Patrón estructural** | Patrón que resuelve cómo componer clases y objetos para formar estructuras mayores. |
> | **Patrón de comportamiento** | Patrón que asigna responsabilidades y organiza la comunicación entre objetos. |
> | **Consecuencias del patrón** | Ventajas y costos de aplicarlo, incluidos los trade-offs que el diseñador debe evaluar. |
> | **Cuándo no aplicar un patrón** | Cuando no hay problema recurrente o el patrón añade complejidad sin beneficio demostrable. |

---

## 🧵 Anatomía de un Patrón y sus Familias

### 🎭 Nombre, Problema, Solución, Consecuencias

> [!note] 📋 Definición — Qué Trae Todo Patrón (GoF)
>
> 1. **Nombre:** vocabulario (Strategy, Observer...) — lo que dices en el daily.
> 2. **Problema + contexto:** ¿cuándo aplica y cuándo NO?
> 3. **Solución:** estructura (diagrama) + roles de cada clase.
> 4. **Consecuencias:** qué ganas y qué precio pagas (complejidad, clases extra).
>
> | Familia | Responde a | Ejemplos de este curso |
> |:---|:---|:---|
> | **Creacionales** | ¿Quién crea los objetos? | Factory, Singleton |
> | **Estructurales** | ¿Cómo se componen? | Adapter, Decorator, Facade, Composite |
> | **Comportamiento** | ¿Cómo interactúan? | Strategy, Observer, Template Method |

### 🔍 Los Dos Principios que lo Explican Todo (Shalloway)

> [!example] 🧪 Encapsula lo que Varía + Diseña a Interfaces
>
> **Principio 1 — Encapsula lo que varía:** si algo cambia (algoritmo, formato, tarifa), mételo en su propia clase detrás de una interfaz.
>
> **Principio 2 — Diseña a interfaces, no a implementaciones:** el cliente conoce el contrato, nunca la clase concreta.
>
> ```java title="Calculadora.java" lang="java"
> // ❌ SIN PATRÓN: el cambio rompe todo (if por cada tipo)
> class Calculadora {
>     double enviar(String tipo, double monto) {
>         if (tipo.equals("email")) { /* ... */ }
>         else if (tipo.equals("sms")) { /* ... */ }
>         else if (tipo.equals("push")) { /* ... */ } // cada canal nuevo = editar aquí
>         return 0;
>     }
> }
> // ---
> // ✅ CON PRINCIPIO: lo que varía (canal) vive en su clase
> interface Canal { void enviar(String msg); }
> class Notificador {
>     private Canal canal; // programado a interfaz
>     Notificador(Canal c) { this.canal = c; }
>     void notificar(String msg) { canal.enviar(msg); }
> }
> // Nuevo canal = nueva clase, cero edición (abierto/cerrado)
> ```
>
> **Ese ejemplo ya es medio Strategy:** el resto de la unidad le pone nombre a cada variante.

---

## 🗺️ Diagrama de Decisión: ¿Necesito un Patrón?

> [!note] 🗺️ Diagrama — ️ Diagrama de Decisión: ¿Necesito un Patrón
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u3-01-02-flow.svg]]
>
> **Se lee así:** es un flujo de dos preguntas encadenadas. La primera es **¿lo has visto antes?**:
> si la respuesta es **no, es único**, el diagrama va a **diseño directo sin patrón**; si es
> **sí, recurrente**, pasa a la segunda pregunta, **¿qué varía?**. De esa segunda pregunta salen
> cinco salidas: **algoritmo intercambiable → Strategy**, **responsabilidades apilables →
> Decorator**, **varios deben enterarse → Observer**, **creación acoplada → Factory** e
> **incompatibilidad → Adapter**.
>
> **Por qué importa:** el diagrama separa dos preguntas que se mezclan al buscar un patrón. No
> todo problema recurrente necesita patrón —si es único, la alternativa es diseño directo— y no
> todo problema recurrente se resuelve con el mismo patrón: depende de **qué** es lo que varía.
>
> **Ejemplo:** en el proyecto de curso de ESPOL, el aviso de «cupo lleno» tiene que llegar a más
> de un destino: eso es **varios deben enterarse → Observer**, y no dos `if` de aviso repartidos
> por el código.

> [!info] 🖼️ Figura
>
> «¿qué varía?» — algoritmo intercambiable → Strategy, responsabilidades apilables → Decorator, varios deben enterarse → Observer, creación acoplada → Factory, incompatibilidad → Adapter.

> [!tip] 💡 Lectura del diagrama
>
> Si no sabes qué varía, aún no necesitas el patrón — necesitas entender mejor el problema (ver Unidad 4: refactoriza al doler).

---

## ⚠️ Problemas Comunes y Soluciones

> [!danger] ❌ Error 1: Patternitis, Patrón para Todo (viola **YAGNI/patrón con dolor real**)
>
> **Síntomas:** Singleton para cada clase, Factory de Factories; el proyecto simple parece framework:
>
> ```java title="SumadorUnico.java" lang="java"
> // ❌ EL ERROR ESTÁ AQUÍ: patrón sin variación que lo pida
> interface SumadorUnico { int sumar(int a, int b); } // 1 sola implementación posible
> class SumadorConcreto implements SumadorUnico {
>     public int sumar(int a, int b) { return a + b; }
> }
> ```
>
> **Solución:**
>
> - Regla: sin variación real, sin patrón (YAGNI).
> - Primero código simple + tests; el patrón llega cuando duele (ver Unidad 4).

> [!danger] ❌ Error 2: Copiar el Patrón sin su Contexto (viola **problema + consecuencias**)
>
> **Síntomas:** aplican Observer donde bastaba una llamada directa; el "desacople" agrega 5 clases para un flujo lineal.
>
> **Solución:** lee siempre consecuencias antes de aplicar; si el costo supera al dolor actual, espera.

> [!danger] ❌ Error 3: Patrón sin Nombre Compartido (viola **vocabulario común**)
>
> **Síntomas:** implementan Strategy pero lo llaman `ManejadorCasos` — nadie reconoce el patrón en review.
>
> **Solución:** nombra con el patrón (`PagoTarjetaStrategy`); el nombre documenta la intención.

---

## 🎯 Mejores Prácticas

> [!tip] 🏆 Checklist de Patrones
>
> **1. Nombra el problema antes que el patrón**
>
> "Necesito intercambiar algoritmos" → Strategy. Nunca al revés.
>
> **2. Dibuja roles, no clases concretas**
>
> Contexto → Estrategia → Concretas. Si no encaja, no es ese patrón.
>
> **3. Anota consecuencias en el ADR**
>
> "+ flexible ante nuevos canales; − 3 clases más."
>
> **4. Un patrón por dolor real**
>
> Cada patrón de tu proyecto debe señalar el dolor que cura.

---

## 📝 Ejercicios Propuestos

> [!example] 📋 Nivel 1 — Básico
>
> **1.** Define patrón de diseño y nombra sus 4 partes (GoF).
>
> **2.** Clasifica en familia: Factory, Adapter, Strategy, Singleton, Observer.
>
> **3.** Explica con tus palabras "encapsula lo que varía" usando el ejemplo del Notificador.
>
> **4.** ¿Por qué un patrón no es código copiable?
>
> **5.** ¿Qué quiso decir Shalloway con que el poder de los objetos no es la herencia?
>
> > [!success]- ✅ Respuestas — Nivel 1
> >
> > - **1.** Solución probada a problema recurrente: nombre, problema+contexto, solución, consecuencias.
> > - **2.** Factory: creacional. Adapter: estructural. Strategy: comportamiento. Singleton: creacional. Observer: comportamiento.
> > - **3.** El canal cambia → vive en su clase tras `Canal`; agregar uno no edita `Notificador`.
> > - **4.** Porque es una idea adaptable a un contexto, no un fragmento portable.
> > - **5.** Que la flexibilidad real viene de componer comportamientos encapsulados (interfaces), no de heredar.

> [!example] 📋 Nivel 2 — Intermedio
>
> **6.** Tu módulo de envíos tiene `if` por cada transportadora (3 y creciendo). ¿Qué patrón aplica y cómo quedaría la estructura?
>
> **7.** Un reporte necesita título, tabla y gráfico opcionales en cualquier combinación. ¿Strategy o Decorator? Justifica.
>
> **8.** Explica Alexander→GoF en 3 líneas: ¿qué tomó prestado el software de la arquitectura civil?
>
> **9.** ¿Cuándo NO usar Observer aunque "haya varios interesados"? Da un caso concreto.
>
> **10.** Dibuja los roles de Strategy para "métodos de pago" sin escribir código.
>
> > [!success]- ✅ Respuestas — Nivel 2
> >
> > - **6.** Strategy: interfaz `Envío` + una clase por transportadora; el `if` desaparece del cliente.
> > - **7.** Decorator: combinaciones opcionales que se apilan (título+tabla, tabla+gráfico...); Strategy es para alternativas excluyentes.
> > - **8.** La idea de soluciones con nombre a problemas recurrentes, con contexto y consecuencias documentadas.
> > - **9.** Cuando los interesados son fijos y pocos (ej. 2 fijos): llamada directa es más simple que la infraestructura de suscripción.
> > - **10.** Contexto → Estrategia → Concretas (PagoTarjeta, PayPal...); el cliente solo conoce la interfaz.

> [!example] 📋 Nivel 3 — Avanzado
>
> **11.** Argumenta por qué "patrón sin variación real" es deuda y no diseño, usando YAGNI y costo de cambio.
>
> **12.** Diseña (prosa + roles) cómo combinarías Strategy + Factory en un sistema de descuentos por tipo de cliente.
>
> **13.** Un equipo discute si Decorator o herencia para 4 combinaciones de café. Resuélvelo con números (¿cuántas clases en cada opción?).
>
> **14.** ¿Cómo documentarías en un ADR la adopción de Observer (consecuencias incluidas)?
>
> **15.** Relaciona "encapsula lo que varía" con OCP (U1-04): ¿son el mismo principio con distinto nombre?
>
> > [!success]- ✅ Respuestas — Nivel 3
> >
> > - **11.** Agrega clases e indirección sin beneficio medible; cada cambio futuro paga ese costo. YAGNI: págalo cuando duela.
> > - **12.** Factory crea la Strategy según tipo de cliente; el cliente recibe interfaz lista. Roles: Creador, Estrategia, Concretas.
> > - **13.** Herencia: 2^4 = 16 clases potenciales; Decorator: 1 base + 4 decoradores combinables.
> > - **14.** Contexto, decisión, alternativas descartadas, consecuencias (+desacople, −N clases, orden de notificación no garantizado).
> > - **15.** Primo hermanos: OCP dice "extiende sin editar" y encapsular lo variable es cómo se logra en la práctica.

---

## 📋 Resumen Ejecutivo

> [!summary] 📋 Lo Esencial
>
> - Un **patrón** = nombre + problema + solución + consecuencias (Alexander 1977 → GoF 1994).
> - **Encapsula lo que varía** + diseña a **interfaces**: los 2 principios que explican casi todo.
> - Sin variación real no hay patrón (YAGNI); el nombre compartido es documentación.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
>
> - [ ] Defino patrón con sus 4 partes y clasifico por familia.
> - [ ] Explico los 2 principios de Shalloway con ejemplo.
> - [ ] Distingo adaptar un patrón de copiar código.

> [!note] 🎯 Nivel Intermedio
>
> - [ ] Elijo Strategy vs Decorator vs Observer según el dolor.
> - [ ] Dibujo roles antes de codear el patrón.
> - [ ] Documento consecuencias en un ADR.

> [!note] 🎯 Nivel Avanzado
>
> - [ ] Combino patrones (Factory+Strategy) con justificación.
> - [ ] Calculo el costo de herencia vs composición en casos reales.
> - [ ] Decido con YAGNI cuándo NO aplicar un patrón.

---

## 📊 Resumen Visual

> [!note] 🗺️ Diagrama — Resumen Visual
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u3-01-03-mind.svg]]
>
> **Se lee así:** es un mapa mental con una raíz, **Patrones**, y tres ramas. **Anatomía**
> desglosa lo que trae todo patrón: **nombre**, **contexto** y **consecuencias**. **Familias**
> los clasifica en **creacional**, **estructural** y **comportamiento**. **Principios** recoge
> los dos mensajes de Shalloway: **encapsular lo que varía** y **diseñar a interfaces**.
>
> **Por qué importa:** el mapa condensa el contrato de la unidad en tres preguntas: cómo se
> nombra, en qué contexto aplica y a qué familia pertenece. Con eso un patrón se elige por
> categoría y no por gusto, y se puede justificar el precio que se paga por usarlo.
>
> **Ejemplo:** en el SIEL trabajado en clase, crear el objeto `Inscripcion` es un problema
> **creacional** (entra un Factory), mientras que avisar al JRV y a la candidatura que el conteo
> ya está listo es **comportamiento** (entra un Observer).

> [!info] 🖼️ Figura
>
> mapa mental de la nota — anatomía de un patrón, las tres familias (creacional, estructural y de comportamiento) y los dos principios (encapsular lo que varía, encapsular a las interfaces).

> [!success] 🔍 Comparación Final
>
> | Aspecto | Improvisar | Patrón Adaptado |
> |:---|:---|:---|
> | **Riesgo** | ❌ Desconocido | ✅ Documentado |
> | **Equipo** | Explicación larga | 1 nombre basta |
> | **Decisión** | Adivinada | Con diagrama propio |
> | **Uso Recomendado** | Problema único | ✅ **Problema recurrente** |

---

## 🚀 Próximos Pasos

> [!quote] 🌟 Continuando
>
> **Has aprendido:**
>
> ✅ Anatomía GoF + historia Alexander→1994
> ✅ Los 2 principios con código antes/después
> ✅ Diagrama de decisión propio + 3 errores numerados
>
> **Próximo tema:**
>
> | Tema | Qué verás | Por qué importa |
> |:---|:---|:---|
> | **Patrones esenciales I** | Strategy, Decorator, Observer con Java | Los 3 que más verás en exámenes y proyecto |

---

## 🔁 Repaso SR (flashcards)

#flashcards/diseno-u3

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Patrón en 4 partes?::Nombre + problema + solución + consecuencias. <!--SR:!2027-02-15,1,250-->
> - ¿Origen de "patrón"?::Alexander 1977 (arquitectura) → GoF 1994 (software). <!--SR:!2027-02-15,1,250-->
> - ¿2 principios que explican casi todo?::Encapsula lo que varía + diseña a interfaces. <!--SR:!2027-02-15,1,250-->
> - ¿Sin variación real?::No hay patrón (YAGNI). <!--SR:!2027-02-15,1,250-->
> - ¿El nombre compartido para qué sirve?::Es documentación entre desarrolladores. <!--SR:!2027-02-15,1,250-->

---

## 🔗 Conexiones

> [!note] 🔗 Conexiones tipadas
>
> - [[../Unidad 1 - Introducción al diseño/04 - Principios SOLID|tipo:prerequisito|Los patrones aplican y preservan los principios SOLID]]
> - [[../Unidad 2 - Diseño orientado a objetos/03 - UML clases, objetos y relaciones|tipo:prerequisito|Notación para dibujar la estructura de un patrón]]
> - [[../Unidad 3 - Patrones de diseño/02 - Strategy, Decorator y Observer|tipo:ampliación|Tres patrones del catálogo explicados en detalle]]
> - [[../Unidad 3 - Patrones de diseño/03 - Factory, Adapter, Facade, Singleton y Template Method|tipo:ampliación|Patrones creacionales y estructurales del curso]]
> - [[../Unidad 4 - Refactorización/01 - Qué y cuándo refactorizar, smells|tipo:ver_también|Los smells indican cuándo un patrón puede ayudar]]

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../Diseño de Software|tipo:referencia|Diseño de Software]]
> - Siguiente: [[02 - Strategy, Decorator y Observer|tipo:ver_también]]
> - Syllabus: [[../Bienvenida y Syllabus Diseño de Software|tipo:referencia|Bienvenida y Syllabus Diseño de Software]]

---

## 📚 Referencias

> [!quote] 📖 Fuentes
>
> - A. Shalloway, J. Trott, *Design Patterns Explained*: principios y Strategy.
> - E. Gamma et al., *Design Patterns (GoF)*, 1994: catálogo y familias.
> - C. Alexander, *A Pattern Language*, 1977 — origen de la idea.
> - Sílabo CCPG1042, Unidad 3: patrones de diseño (7h).

---

**Tags:** #CCPG1042 #unidad3 #patrones #principios #diseno-software
