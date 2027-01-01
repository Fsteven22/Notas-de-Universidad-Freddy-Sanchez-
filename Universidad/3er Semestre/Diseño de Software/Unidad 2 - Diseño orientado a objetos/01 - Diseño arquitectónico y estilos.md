---
dg-publish: true
tags: [CCPG1042, unidad2, arquitectura, estilos, diseno-software]
---

# 🏛️ Diseño Arquitectónico y Estilos

## 🎯 Introducción

> [!info] 💡 ¿Por Qué la Arquitectura se Decide Primero y se Lamenta al Final?
>
> La **arquitectura de software** es la estructura global: qué piezas existen, cómo se comunican y qué restricciones cumplen. Es la decisión más cara de revertir — cambiar de monolito a microservicios a mitad del proyecto cuesta más que todo lo construido hasta ahí.
>
> **Importancia histórica:** en los 90, el auge de internet obligó a separar cliente y servidor (nace la web en capas); en los 2010, la nube y los contenedores volvieron viables los microservicios. Cada era impuso su estilo porque el anterior colapsó bajo su propio peso al escalar.
>
> **Relevancia actual:** tu proyecto de curso, el monolito de una startup y la plataforma de un banco difieren solo en escala — los tres necesitan la misma pregunta respondida el día 1: ¿qué piezas hay y cómo se hablan?
>
> **Analogía del mundo real:** piensa en planificar una ciudad:
>
> - **Sin arquitectura** → Casas donde caigan, sin avenidas: el tráfico (datos) colapsa.
> - **Con arquitectura** → Zonas, avenidas y servicios definidos antes de construir.
> - **Estilo** → El "plano tipo": capas, cliente-servidor, microservicios, monolito.
>
> | Razón | Sin Arquitectura | Con Arquitectura |
> |:---|:---|:---|
> | **Escalar** | Reescribir medio sistema | Agregar nodos/módulos |
> | **Equipo** | Todos tocan todo | Fronteras claras por equipo |
> | **Atributos** | Rendimiento por accidente | Decisiones que garantizan calidad |
> | **Costo del cambio** | Exponencial | Localizado por capa |

> [!note] 🗺️ Diagrama — Introducción
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u2-01-01-graph.svg]]
>
> **Se lee así:** Es un árbol de decisión con una raíz «Requerimientos + atributos» que llega a un rombo «¿Estilo decidido?». La rama «❌ Improvisar» se abre en tres consecuencias («Todo conectado», «Cuello de botella sorpresa», «Reescritura») y la rama «✅ Decidir estilo» en tres resultados («Capas / servicios», «Interfaces entre piezas», «Evolución planificada»).
>
> **Por qué importa:** Convierte el argumento abstracto («la arquitectura se decide al principio») en una cadena causal visible: improvisar no es solo mal gusto, produce tres consecuencias concretas que el equipo va a sufrir.
>
> **Ejemplo:** En el proyecto de reservas de la ESPOL, decidir «Capas / servicios» antes del sprint 1 evitó el «cuello de botella sorpresa» cuando tres personas tocaban la misma tabla de stock.


---

## 📐 Definiciones Formales: Arquitectura de Software

> [!note] 📋 Definiciones clave
>
> | Término | Definición formal |
> |:---|:---|
> | **Arquitectura de software** | Estructura global del sistema: piezas que lo componen, cómo se comunican y qué restricciones cumplen. |
> | **Diseño arquitectural** | Nivel de alto nivel que decide plataforma, despliegue físico, componentes, intercomunicación, atributos no funcionales y concurrencia. |
> | **Diseño detallado** | Refinamiento de la arquitectura a clases, interfaces, relaciones, patrones y estrategias de implementación. |
> | **Estilo arquitectónico** | Familia de soluciones con una estructura reutilizable, como capas, cliente-servidor, flujo de datos o microservicios. |
> | **MVC** | Patrón arquitectónico que separa modelo (datos y lógica), vista (presentación) y controlador (flujo de peticiones). |
> | **Atributo no funcional** | Requisito de calidad como desempeño, seguridad, robustez o escalabilidad que condiciona la arquitectura. |

---

## 🧵 Dos Niveles: Arquitectural vs Detallado (Deck 01b)

> [!note] 📋 Definición — Los Dos Niveles del Diseño
>
> 1. **Arquitectural (alto nivel):** modelos macro de calidad y funciones, separados del bajo nivel. Decide despliegue físico, plataforma tecnológica, componentes estructurales, intercomunicación (protocolos), no funcionales (desempeño, seguridad, robustez, escalabilidad) y concurrencia.
> 2. **Detallado:** refina la arquitectura hasta que está lista para construir: componentes → clases, interfaces implementadas, relaciones especificadas, patrones identificados y aplicados.
>
> | Nivel | Pregunta | Entregable |
> |:---|:---|:---|
> | **Arquitectural** | ¿Qué piezas y cómo se hablan? | Diagrama de componentes + despliegue |
> | **Detallado** | ¿Qué clases e interfaces exactas? | Diagrama de clases + contratos |
>
> **Regla del docente:** no se codifica lo que no pasó por ambos niveles.

> [!note] 📖 El deck de cátedra: los dos niveles en una sola página (01b, pp. 14-19)
> "Dos niveles de diseño de software: 1. Diseño de alto nivel o arquitectural 2. Diseño detallado". El deck separa el **qué se decide** en cada uno con una lista explícita, que es la que se usa en el examen.
>
> **Se lee así:** El deck abre la sección con esa frase de dos niveles y la p. 16 aclara que arquitectura es «un enfoque de macro diseño para crear modelos que ilustren aspectos de calidad y funciones del sistema de software». La p. 17 enumera uno por uno los casilleros de «¿Qué se decide en el diseño arquitectural?»: plataforma tecnológica, despliegue físico del sistema y sus subsistemas, selección de los principales componentes estructurales, intercomunicación, problemas de concurrencia y requerimientos no funcionales.
>
> **Por qué importa:** Es la lista literal que la cátedra usa en el examen: decidir es completar esos seis casilleros, y una respuesta que los mezcle con el diseño detallado se puntúa como incompleta.
>
> **Ejemplo:** En tu proyecto de reservas, el nivel arquitectural decide plataforma, despliegue en tres cajas (web, servicio, BD), componentes, protocolo HTTP, concurrencia y «responde < 2 s»; el nivel detallado decide las clases e interfaces de cada componente.


> [!note] 🖼️ captura 01b-p16 — Dos Niveles: Arquitectural vs Detallado (Deck 01b)
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p16.png]]
>
> **Se lee así:** Lámina 01b, p. 16: presenta los dos niveles del diseño de software —arquitectural (alto nivel) y detallado (bajo nivel)— como pasos separados.
>
> **Por qué importa:** El examen pide separar ambos niveles antes de codificar; mezclarlos produce diseños incompletos.
>
> **Ejemplo:** En el proyecto de reservas se decide primero la arquitectura en capas y después las clases y sus contratos.

> [!note] 💡 Qué decide el diseño arquitectural (deck, p. 17)
>
> **Qué decide el diseño arquitectural (deck, p. 17):** plataforma tecnológica · despliegue físico del sistema y sus subsistemas · estructura de componentes · intercomunicación (protocolos) · atributos no funcionales (desempeño, seguridad, robustez, escalabilidad) · concurrencia.

> [!note] 🖼️ captura 01b-p17 — Dos Niveles: Arquitectural vs Detallado (Deck 01b)
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p17.png]]
>
> **Se lee así:** Lámina 01b, p. 17: el diseño arquitectural fija la plataforma tecnológica, el despliegue físico, la estructura de componentes, la intercomunicación, los atributos no funcionales y la concurrencia.
>
> **Por qué importa:** Es la lista de decisiones de alto nivel que el docente evalúa como casilleros del nivel arquitectural.
>
> **Ejemplo:** Elegir Java con Spring Boot, tres contenedores y HTTP define el nivel arquitectural antes de escribir clases.

> [!note] 💡 Qué se refina en el diseño detallado (deck, p. 19)
>
> **Qué se refina en el diseño detallado (deck, p. 19):** componentes → clases · interfaces a implementar · relaciones entre clases · patrones y estrategias de implementación.

---

## 🧵 Estilos Arquitectónicos (Pressman cap. 10 + Deck 01b)

### 🎭 Catálogo con Criterio

> [!note] 🎨 Anatomía de un Estilo
>
> Todo estilo tiene 4 partes: **componentes** que hacen el trabajo + **conectores** (comunicación/coordinación) + **restricciones** de integración + **modelos semánticos** para entender propiedades.
>
> | Estilo | Idea | Úsalo cuando | Cuidado |
> |:---|:---|:---|:---|
> | **Capas** | UI → lógica → datos, cada capa solo habla con la de abajo | Proyecto de curso clásico, CRUD | No saltarse capas ("atajos") |
> | **Centrada en datos** | Repositorio central que todos consultan/actualizan | Dato compartido intenso | Cuello de botella en el repositorio |
> | **Flujo de datos** | Entrada → etapas de transformación → salida | Compiladores, ETL | Acoplar etapas al dato |
> | **Cliente-servidor** | Front pide, back responde por API | App + API REST | El contrato API es sagrado |
> | **Microservicios** | Servicios pequeños e independientes | Escala y equipos grandes | Operación compleja (overkill en curso) |
> | **Monolito modular** | Un despliegue, módulos internos claros | Proyecto semestral, equipo chico ✅ | Disciplina para no mezclar |
> | **MVC** | Modelo (datos) + Vista (UI) + Controlador (flujo) | App interactiva / web | Vista gorda con lógica de negocio |
>
> **Recomendación para tu proyecto:** monolito modular en capas.

### 📖 Los cinco estilos del deck, con su figura

> [!info] 🖼️ Los estilos del deck 01b (pp. 20-31)
>
> El deck recorre **cinco** estilos, en este orden y con esta figura cada uno. Los cuatro primeros son de Pressman cap. 10; el quinto (orientada a objetos) es el puente hacia las Unidades 2-3.

> [!info] 💡 Los cinco estilos del deck, con su figura
>
> **1 · Arquitectura centrada en datos** — un repositorio de datos al que otros componentes acceden para actualizar, agregar, eliminar o leer. El deck avisa: el repositorio se convierte en cuello de botella.
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p22.png]]
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p23.png]]
>
> **Se lee así:** Láminas 01b, pp. 22-23: la arquitectura centrada en datos muestra un repositorio central al que los componentes leen, agregan, eliminan o actualizan; el deck advierte que puede volverse cuello de botella.
>
> **2 · Arquitectura de flujo de datos** — un dato de entrada se transforma en un dato de salida a través de una serie de componentes de manipulación.
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p25.png]]
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p26.png]]
>
> **Se lee así:** Láminas 01b, pp. 25-26: la arquitectura de flujo de datos transforma un dato de entrada en un dato de salida a través de componentes de manipulación.
>
> **3 · Arquitectura en capas** — varias capas, cada una con operaciones que se acercan progresivamente al conjunto de datos.
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p28.png]]
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p29.png]]
>
> **Se lee así:** Láminas 01b, pp. 28-29: la arquitectura en capas organiza operaciones que se acercan progresivamente al conjunto de datos.
>
> **4 · Arquitectura de llamada y retorno** — estructura de programa modificable y escalable, donde un componente llama a otro y recibe el control de vuelta.
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p30.png]]
>
> **Se lee así:** Lámina 01b, p. 30: la arquitectura de llamada y retorno muestra un componente que llama a otro y recibe de vuelta el control.
>
> **5 · Arquitectura orientada a objetos** — los componentes encapsulan datos y operaciones para manipularlos; cada componente tiene responsibilities.
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Diseno-Basico/dsw-01b-p31.png]]
>
> **Se lee así:** La quinta lámina se titula «Estilos arquitectónicos — 5. Arquitectura orientada a objetos» y trae dos viñetas: los componentes de un sistema encapsulan los datos y las operaciones que se deben aplicar para manipular esos datos, y la comunicación y coordinación entre componentes debe realizarse por medio de paso de mensajes.
>
> **Por qué importa:** Es el puente del deck hacia esta unidad: si la coordinación entre piezas es paso de mensajes, entonces cada componente necesita una interfaz explícita — de ahí los contratos de la nota 02.
>
> **Ejemplo:** En el SIEL, `Candidatura` encapsula sus votos y sus operaciones, y se coordina con `Acta` enviando mensajes en vez de compartir tablas.


### 🎭 MVC: Modelo-Vista-Controlador (Semana 4)

> [!note] 🎨 MVC desacopla interfaz, navegación y comportamiento
>
> Patrón arquitectónico (desde 1988) que separa la app en 3 capas, cada una con una sola responsabilidad:
>
> | Capa | Responsabilidad | Ejemplo |
> |:---|:---|:---|
> | **Modelo** | Objetos de contenido + acceso a datos + funcionalidad específica | `EmployeeRepository`, reglas de nómina |
> | **Vista** | Presentación al usuario final | Pantalla de rol de pagos, PDF |
> | **Controlador** | Recibe la petición, pide al Modelo y actualiza la Vista | `PayrollController` |
>
> **Flujo de una petición web:** usuario → **Controlador** (selecciona vista + pide datos) → **Modelo** (lee BD, calcula) → **Vista** (formatea) → browser. El Controlador coordina; Modelo y Vista no se hablan directo.
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u2-01-02-flow.svg]]
>
> **Conexión SOLID:** MVC es SRP a nivel arquitectura — si cambia la UI solo toca la Vista; si cambia la regla, solo el Modelo. Una Vista con lógica de negocio es el mismo pecado que `Employee` generando PDFs (ver caso [[../Unidad 0 - Guias y Ejercicios/Material de clase/Main.java]] en U1-04).
>
> 📎 Slides de clase: [[../Unidad 0 - Guias y Ejercicios/Diapositivas/04PrincipiosDiseñoAplicadosDesarrollo_MVC-1.pdf|04PrincipiosDiseñoAplicadosDesarrollo_MVC-1.pdf]] (Semana 4, MSc. Jurado / Dr. Mera 2020: SOLID + MVC + lecturas Martin caps. 7–11). Las láminas relevantes están capturadas abajo, página por página.

> [!info] 📖 El deck de MVC en detalle (04p, pp. 44-49)
> El deck explica por qué MVC nació: *"en 1988 se empezó a argumentar que las aplicaciones deben ser construidas usando capas, de manera que los diferentes componentes puedan aislarse y modificarse por separado"*.
>
> **Se lee así:** La lámina 45 del deck 04p arranca con ese dato histórico de 1988 y propone «un diseño de tres capas que desacople interfaz, navegación y comportamiento de la aplicación». Define MVC como «un patrón de diseño arquitectural que desacopla la interfaz de usuario de la funcionalidad de la aplicación y del contenido de información» y añade que «también es un modelo de infraestructura de aplicaciones Web».
>
> **Por qué importa:** Da el «por qué» que el docente pide en el examen: MVC no es una moda de nombres, es la respuesta de 1988 al problema de que la interfaz, la navegación y los datos cambiaran juntos.
>
> **Ejemplo:** En el portal de notas de la ESPOL, cambiar el formulario de «Consultar resultados» no debe tocar `Candidatura`: ese desacople de interfaz, navegación y comportamiento es lo que describe la lámina.


> [!note] 🖼️ captura 04p-p45 — Estilos Arquitectónicos (Pressman cap. 10 + Deck 01b)
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Principios/dsw-04p-p45.png]]
>
> **Se lee así:** Lámina 04p, p. 45: el deck sitúa MVC en 1988 y propone un diseño de tres capas que desacople interfaz, navegación y comportamiento de la aplicación.
>
> **Por qué importa:** Es el punto de partida del bloque MVC y la razón por la que la interfaz no debe contener la lógica de negocio.
>
> **Ejemplo:** Cambiar el formulario de consulta en el portal de notas no toca el modelo que calcula los resultados.

> [!note] 💡 Las tres capas según el deck (p. 46)
>
> **Las tres capas según el deck (p. 46):** el **modelo** contiene objetos de contenido, el acceso a fuentes de información/datos y el procesamiento de la funcionalidad específica; la **vista** maneja la presentación; el **controlador** interpreta las peticiones.

> [!note] 🖼️ captura 04p-p47 — Estilos Arquitectónicos (Pressman cap. 10 + Deck 01b)
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Principios/dsw-04p-p47.png]]
>
> **Se lee así:** Lámina 04p, p. 47: complementa la explicación de MVC con el papel de modelo, vista y controlador dentro de una aplicación.
>
> **Por qué importa:** Fija qué hace cada componente antes de pasar a la secuencia concreta de una petición.
>
> **Ejemplo:** La vista de resultados solo presenta lo que el controlador le entrega desde el modelo.

> [!note] 🖼️ captura 04p-p48 — Estilos Arquitectónicos (Pressman cap. 10 + Deck 01b)
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Principios/dsw-04p-p48.png]]
>
> **Se lee así:** Lámina 04p, p. 48: la figura detalla el flujo de una petición: el controlador recibe los datos, selecciona la vista, interactúa con el modelo y la vista se actualiza.
>
> **Por qué importa:** Traduce MVC en una secuencia concreta de colaboración entre los tres componentes.
>
> **Ejemplo:** Al consultar resultados, el controlador pide los datos al modelo y muestra la respuesta en la vista.

> [!note] 💡 La figura al detalle (p. 48)
>
> **La figura al detalle (p. 48):** las peticiones del usuario o los datos los maneja el **controlador**; el controlador selecciona el objeto vista que se debe mostrar y se lo pasa al modelo; el modelo interactúa con la base de datos y devuelve el resultado.

> [!note] 🖼️ captura 04p-p49 — Estilos Arquitectónicos (Pressman cap. 10 + Deck 01b)
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Principios/dsw-04p-p49.png]]

> [!note] 💡 Ejemplo del deck (p. 49)
>
> **Ejemplo del deck (p. 49):** una arquitectura de **4 capas**, cortesía del Dr. Rami Bahsoon — la variante con más capas que MVC simple, útil para separar además la capa de persistencia.

### 🔍 Vistas Mínimas: Componentes y Despliegue

> [!example] 🧪 Lo que tu Arquitectura Debe Mostrar
>
> 1. **Vista de componentes:** cajas (módulos) + flechas (quién llama a quién).
> 2. **Vista de despliegue:** dónde corre cada caja (cliente, servidor, BD).
> 3. **1 restricción anotada:** "responde <2s", "solo HTTPS", "3 usuarios concurrentes".
>
> **Test:** si un compañero no puede decir dónde agregar "reportes PDF" sin preguntarte, tu arquitectura no comunica.

---

## 🗺️ Diagrama de Decisión: ¿Qué Estilo Elijo?

> [!note] 🗺️ Diagrama — ️ Diagrama de Decisión: ¿Qué Estilo Elijo
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u2-01-03-flow.svg]]

> [!tip] 💡 Lectura del diagrama
>
> Para tu proyecto de curso casi siempre terminas en monolito modular en capas — y está bien: la decisión justificada vale más que el estilo de moda.

---

## ⚠️ Problemas Comunes y Soluciones

> [!danger] ❌ Error 1: Capas que se Saltan (viola **arquitectura en capas**)
>
> **Síntomas:** la UI consulta la BD directo "solo esta vez" y el atajo se vuelve patrón.
>
> **Solución:**
>
> - Regla escrita: "UI → Servicio → Datos, sin excepciones".
> - En code review, el primer comentario es sobre capas, no estilo.

> [!danger] ❌ Error 2: Elegir Estilo por Moda (viola **decisión justificada por contexto**)
>
> **Síntomas:** microservicios para 3 endpoints usados por 10 personas; más YAML que código.
>
> **Solución:** usa el diagrama de decisión — justifica el estilo por equipos, datos y flujo, no por conferencias.

> [!danger] ❌ Error 3: Arquitectura Solo en la Cabeza del Líder (viola **ADR/decisiones escritas**)
>
> **Síntomas:** nadie más sabe dónde va cada cosa; cada pregunta interrumpe al mismo.
>
> **Solución:** 5 cajas + flechas + 1 restricción en el README desde el sprint 1; ADR de 5 líneas por decisión.

---

## 🎯 Mejores Prácticas

> [!tip] 🏆 Checklist Arquitectónico
>
> **1. Nombra tu estilo en 1 línea del README**
>
> Monolito modular en 3 capas: web / servicio / datos.
>
> **2. Dibuja antes del sprint 1**
>
> 5 cajas máximo. Si necesitas 15, agrupa.
>
> **3. Registra decisiones (ADR corto)**
>
> "Elegimos X porque Y; descartamos Z por W." 5 líneas por decisión.
>
> **4. Dibuja despliegue aunque sea local**
>
> Cliente, servidor y BD en cajas separadas aunque corran en tu laptop — el día que se separen ya está pensado.

---

## 📝 Ejercicios Propuestos

> [!example] 📋 Nivel 1 — Básico
>
> **1.** Define arquitectura de software y explica por qué es la decisión más cara de revertir.
>
> **2.** Diferencia diseño arquitectural de diseño detallado: ¿qué decide cada uno y qué entrega?
>
> **3.** Nombra las 4 partes de todo estilo arquitectónico.
>
> **4.** ¿Qué restricción anotarías para un sistema de inscripciones con 500 usuarios concurrentes?
>
> **5.** Clasifica: (a) app móvil + API REST, (b) compilador, (c) ERP con BD central.
>
> > [!success]- ✅ Respuestas — Nivel 1
> >
> > - **1.** Estructura global (piezas, comunicación, restricciones); revertirla implica reescribir lo construido encima.
> > - **2.** Arquitectural: piezas y comunicación (componentes + despliegue). Detallado: clases, interfaces y patrones listos para construir.
> > - **3.** Componentes, conectores, restricciones y modelos semánticos.
> > - **4.** Ej.: "responde <2s con 500 concurrentes" + "solo HTTPS".
> > - **5.** (a) Cliente-servidor. (b) Flujo de datos. (c) Centrada en datos.

> [!example] 📋 Nivel 2 — Intermedio
>
> **6.** Tu equipo de 4 hará un sistema de reservas con panel admin y notificaciones. Elige estilo y justifícalo con el diagrama de decisión.
>
> **7.** Dibuja las vistas de componentes y despliegue de ese sistema (5 cajas máximo + 1 restricción).
>
> **8.** Un compañero propone que la UI lea directo la BD "para ir más rápido". Responde con Error 1 y propón la alternativa.
>
> **9.** Escribe un ADR de 5 líneas para elegir monolito modular sobre microservicios en tu proyecto.
>
> **10.** ¿Dónde pondrías la autenticación en capas y por qué no en la UI?
>
> > [!success]- ✅ Respuestas — Nivel 2
> >
> > - **6.** Monolito modular en capas: equipo chico, sin dato central dominante ni flujo por etapas.
> > - **7.** Cajas: Web + API + Servicio reservas + Notificador + BD; despliegue: cliente, servidor, BD; restricción ej. "confirmación <3s".
> > - **8.** Es el atajo clásico: ahorra 1 hora hoy y crea acoplamiento permanente; la UI habla solo con Servicio.
> > - **9.** "Elegimos monolito modular porque somos 4 sin DevOps dedicado; descartamos microservicios por costo operativo mayor que el beneficio a esta escala."
> > - **10.** En Servicio (capa lógica): la UI solo presenta; si vive en la UI, cada cliente reimplementa seguridad.

> [!example] 📋 Nivel 3 — Avanzado
>
> **11.** Argumenta cuándo una arquitectura centrada en datos se convierte en cuello de botella y qué dos salidas existen (caché vs. partición) con sus costos.
>
> **12.** Tu monolito creció: 2 equipos, despliegues que se pisan. Diseña la ruta de extracción del primer servicio (qué sale primero y por qué, qué contrato congela).
>
> **13.** Compara concurrencia a nivel arquitectónico vs a nivel de código: ¿qué decide cada uno y qué pasa si solo atiendes uno?
>
> **14.** Redacta las decisiones de despliegue físico, plataforma y protocolos de un sistema de votaciones estudiantiles (usa la lista del deck).
>
> **15.** Relaciona "arquitectura como decisiones difíciles de revertir" con el Error 3: ¿cómo evita un ADR que la arquitectura viva en una sola cabeza?
>
> > [!success]- ✅ Respuestas — Nivel 3
> >
> > - **11.** Cuando todo el tráfico cruza el repositorio: caché (riesgo de datos viejos) o partición/sharding (complejidad operativa). Elegir según tolerancia a datos viejos vs presupuesto operativo.
> > - **12.** Sale primero el módulo con menos dependencias entrantes y contrato más estable (ej. notificaciones); se congela su API y el monolito la consume como servicio.
> > - **13.** Arquitectura decide dónde puede haber concurrencia (etapas, réplicas); el código la ejecuta bien (locks, inmutabilidad). Sin la primera, el código pelea contra la topología.
> > - **14.** Respuesta libre guiada: dónde corre cada pieza, plataforma elegida, protocolos entre piezas, no funcionales objetivo.
> > - **15.** El ADR escribe la decisión + alternativas + motivo: cualquiera la lee y la discute sin depender del autor original.

---

## 📋 Resumen Ejecutivo

> [!summary] 📋 Lo Esencial
>
> - La **arquitectura** (piezas + comunicación + restricciones) es lo más caro de revertir.
> - **Dos niveles:** arquitectural (qué piezas) y detallado (qué clases) — no se codifica sin ambos.
> - Todo **estilo** tiene componentes, conectores, restricciones y semántica.
> - Para tu proyecto: **monolito modular en capas** + ADR de 5 líneas por decisión.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
>
> - [ ] Defino arquitectura y diferencio los dos niveles con su entregable.
> - [ ] Nombro las 4 partes de un estilo y 4 estilos con su caso de uso.
> - [ ] Dibujo vistas de componentes y despliegue de un sistema simple.

> [!note] 🎯 Nivel Intermedio
>
> - [ ] Elijo estilo con el diagrama de decisión y lo justifico por escrito.
> - [ ] Detecto atajos entre capas y los corrijo con la regla UI→Servicio→Datos.
> - [ ] Redacto un ADR corto que otro pueda entender sin mí.

> [!note] 🎯 Nivel Avanzado
>
> - [ ] Diagnostico cuellos de botella de una arquitectura centrada en datos.
> - [ ] Diseño una ruta de extracción de microservicio desde un monolito.
> - [ ] Decido despliegue, plataforma y protocolos de un caso nuevo.

---

## 📊 Resumen Visual

> [!note] 🗺️ Diagrama — Resumen Visual
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dsw-u2-01-04-mind.svg]]
>
> **Se lee así:** Es un mapa mental con la raíz «Arquitectura» y cuatro ramas: «Niveles» (Arquitectural, Detallado), «Estilos» (Capas, Datos y flujo, Servicios), «Vistas» (Componentes, Despliegue) y «Reglas» (Sin atajos, ADR escrito).
>
> **Por qué importa:** Funciona como índice de la unidad: si puedes recitar las cuatro ramas y sus hojas, tienes el esqueleto completo de lo que el docente evalúa.
>
> **Ejemplo:** Tu proyecto de curso debe mostrar en su resumen dos niveles dibujados, un estilo elegido, dos vistas (componentes y despliegue) y dos reglas: cero atajos entre capas y un ADR escrito.


> [!success] 🔍 Comparación Final
>
> | Aspecto | Improvisada | Decidida |
> |:---|:---|:---|
> | **Escalar** | ❌ Reescribir | ✅ Agregar piezas |
> | **Equipo** | Colisiones | Fronteras claras |
> | **Decisiones** | En una cabeza | En ADRs |
> | **Uso Recomendado** | Prototipo desechable | ✅ **Todo proyecto** |

---

## 🚀 Próximos Pasos

> [!quote] 🌟 Continuando
>
> **Has aprendido:**
>
> ✅ Arquitectura como decisión cara + dos niveles del deck
> ✅ Estilos con anatomía de 4 partes y diagrama de decisión
> ✅ Vistas mínimas, ADRs y errores numerados
>
> **Próximo tema:**
>
> | Tema | Qué verás | Por qué importa |
> |:---|:---|:---|
> | **Diseño por componentes** | Interfaces, contratos, reutilización | Baja la arquitectura a piezas construibles |

---

## 🔁 Repaso SR (flashcards)

#flashcards/diseno-u2

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Lo más caro de revertir?::La arquitectura (piezas + comunicación + restricciones). <!--SR:!2027-02-15,1,250-->
> - ¿Dos niveles del diseño?::Arquitectural (qué piezas) y detallado (qué clases) — no se codifica sin ambos. <!--SR:!2027-02-15,1,250-->
> - ¿4 partes de todo estilo?::Componentes + conectores + restricciones + semántica. <!--SR:!2027-02-15,1,250-->
> - ¿Estilo para tu proyecto?::Monolito modular en capas + ADR de 5 líneas por decisión. <!--SR:!2027-02-15,1,250-->
> - ¿MVC en 3 capas?::Modelo (datos) + Vista (UI) + Controlador (flujo). <!--SR:!2027-02-15,1,250-->

---

## 🔗 Conexiones

> [!note] 🔗 Conexiones tipadas
>
> - [[../Unidad 1 - Introducción al diseño/02 - Principios de diseño, cohesión y acoplamiento|tipo:prerequisito|Cohesión y acoplamiento explican por qué importa la arquitectura]]
> - [[../Unidad 2 - Diseño orientado a objetos/02 - Diseño por componentes e interfaces|tipo:ampliación|El componente como pieza arquitectónica con contrato]]
> - [[../Unidad 3 - Patrones de diseño/03 - Factory, Adapter, Facade, Singleton y Template Method|tipo:ver_también|Facade y Adapter conectan capas y subsistemas]]
> - [[../Unidad 4 - Refactorización/01 - Qué y cuándo refactorizar, smells|tipo:ver_también|Refactorizar también abarca decisiones de estructura]]

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../Diseño de Software|tipo:referencia|Diseño de Software]]
> - Siguiente: [[02 - Diseño por componentes e interfaces|tipo:ver_también]]
> - Syllabus: [[../Bienvenida y Syllabus Diseño de Software|tipo:referencia|Bienvenida y Syllabus Diseño de Software]]

---

## 📚 Referencias

> [!quote] 📖 Fuentes
>
> - Deck docente `01bDisenoSoftware.pdf`: dos niveles, qué decide cada uno, estilos.
> - Slides Semana 4 `Unidad 0 - Guias y Ejercicios/Diapositivas/04PrincipiosDiseñoAplicadosDesarrollo_MVC-1.pdf` (MSc. Jurado / Dr. Mera): SOLID + MVC.
> - R. Pressman, B. Maxim, *Software Engineering: A Practitioner's Approach*, 9th ed., cap. 10.
> - Sílabo CCPG1042, Unidad 2: diseño orientado a objetos (7h).

---

**Tags:** #CCPG1042 #unidad2 #arquitectura #estilos #diseno-software
