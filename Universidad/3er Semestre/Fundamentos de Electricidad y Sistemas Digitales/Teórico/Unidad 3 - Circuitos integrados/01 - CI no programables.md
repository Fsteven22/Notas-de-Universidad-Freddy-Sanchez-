---
tags: [unidad3, circuitos-integrados]
dg-publish: true
---
# 🧩 Introducción a los Circuitos Integrados No Programables

## 🎯 Introducción

> [!info] 💡 ¿Qué es un circuito integrado?
> 
> Un **circuito integrado (CI o IC)** es un conjunto de componentes electrónicos —transistores, diodos, resistencias, capacitores— fabricados sobre una sola pastilla (chip) de material semiconductor, generalmente silicio. En vez de armar un circuito conectando componentes discretos uno por uno (como en las unidades anteriores con diodos y BJTs sueltos), el CI empaqueta toda esa funcionalidad en un solo encapsulado con unos pocos terminales externos.
> 
> Este tema cierra el círculo de lo visto en la Unidad 2: los diodos ([[02 - El Diodo - Unión P-N]]), transistores BJT ([[03 - Transistor BJT]]) y los circuitos de filtrado/regulación ([[04 - Circuitos de Filtrado y Fuentes Lineales]], [[05 - Reguladores en Fuentes Lineales]]) que estudiaste como componentes o etapas discretas, en la práctica suelen venir **ya integrados** dentro de un solo chip (por ejemplo, el propio regulador 7805 que viste es en sí mismo un circuito integrado).
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-01-01-graph.svg]]
> 
> **Se lee así:** El diagrama muestra el salto de los componentes discretos (diodos, transistores, resistencias y capacitores sueltos) al circuito integrado mediante la miniaturización: el mismo comportamiento eléctrico terminado empaquetado en un solo chip. La flecha resalta que no cambia la función, cambia el formato.
> 
> **Por qué importa:** Entender que el CI es "lo mismo, en pequeño" evita tratarlo como una tecnología mágica: lo que ya sabes de diodos y BJTs sigue aplicando, solo que fabricado sobre una misma pastilla de silicio.

---

## 📐 Definiciones Formales: Circuitos Integrados No Programables

> [!note] 📐 Definiciones clave
>
> - **Circuito integrado (CI):** circuito electrónico completo fabricado sobre una oblea semiconductora que reúne transistores, resistencias y capacitores en un solo chip.
> - **Ventajas de la integración:** menor tamaño, menor costo en alto volumen, alta consistencia entre unidades, menor consumo y menos parásitos que el cableado discreto.
> - **CI analógico, digital y mixto:** el analógico procesa señales continuas (OPAM, reguladores), el digital señales binarias (compuertas, microcontroladores) y el mixto combina ambos (ADC/DAC, 555).
> - **Escalas de integración:** SSI (decenas de transistores, compuertas), MSI (cientos, contadores), LSI (miles, memorias) y VLSI (millones o más, microprocesadores).
> - **CI no programable:** su función queda fija desde la fabricación; el diseñador solo ajusta parámetros con componentes externos (LM358, NE555, 74HC08).
> - **CI programable:** su comportamiento se define después de fabricado mediante software o configuración (microcontroladores, FPGA, CPLD).
> - **Encapsulados comunes:** DIP (dos filas de pines para protoboard o socket), SOIC/SMD (montaje superficial compacto) y TO-220/TO-92 (potencia con disipador).
> - **Pinout:** asignación y numeración de pines de un chip, identificada por la muesca o el punto de orientación.

---

## 📐 Ventajas de la Integración

> [!success] 📊 Discreto vs. Integrado
> 
> |Característica|Circuito discreto|Circuito integrado|
> |:---|:---|:---|
> |**Tamaño**|Grande (componentes individuales)|Muy reducido|
> |**Costo por unidad (alto volumen)**|Alto|Bajo|
> |**Consistencia entre unidades**|Variable (tolerancias distintas)|Alta (mismo proceso de fabricación)|
> |**Consumo de potencia**|Mayor|Menor|
> |**Facilidad de reparación**|Componente por componente|Se reemplaza el chip completo|
> |**Velocidad/parásitos**|Mayor inductancia/capacitancia parásita por cableado|Menor, por la cercanía física de los elementos|

---

## 🗂️ Clasificación de los Circuitos Integrados

> [!note] 🗂️ Por tipo de señal que procesan
> 
> |Tipo|Procesa|Ejemplos|
> |:---|:---|:---|
> |**Analógicos**|Señales continuas|Amplificadores operacionales, comparadores, reguladores de voltaje|
> |**Digitales**|Señales binarias (0/1)|Compuertas lógicas, flip-flops, microcontroladores|
> |**Mixtos (mixed-signal)**|Ambas, en el mismo chip|Convertidores ADC/DAC, temporizador 555 (tiene etapas analógicas y salida digital)|
>

> [!note] 🗂️ Por escala de integración
> 
> Según la cantidad de transistores equivalentes dentro del chip:
> 
> |Escala|Sigla|Orden de transistores|Ejemplo típico|
> |:---|:---|:---|:---|
> |Integración a pequeña escala|**SSI**|Decenas|Compuertas lógicas simples (74xx básicas)|
> |Integración a media escala|**MSI**|Cientos|Contadores, decodificadores|
> |Integración a gran escala|**LSI**|Miles|Memorias pequeñas, ALUs simples|
> |Integración a muy gran escala|**VLSI**|Millones o más|Microcontroladores, microprocesadores|
>

> [!note] 🗂️ Por programabilidad — la clasificación clave de esta unidad
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-01-02-graph.svg]]
> 
> **Se lee así:** El diagrama bifurca los circuitos integrados en dos ramas según quién define su función: los no programables traen la función fija de fábrica (solo se ajustan con componentes externos) y los programables la reciben del usuario mediante software o configuración. Es la clasificación clave de esta unidad, de la que cuelga todo lo demás.
> 
> **Por qué importa:** Si confundes ambas ramas, aplicarías criterios de microcontrolador (reprogramar, cargar firmware) a un chip de función fija como el LM741 o el 555, que solo admite ajuste con pasivos.
> 
> |Tipo|Definición|Ejemplos|
> |:---|:---|:---|
> |**No programables**|Su función queda fija desde la fabricación; el diseñador solo elige componentes externos (resistencias, capacitores) para ajustar parámetros, pero no puede cambiar la lógica interna|Amplificadores operacionales (LM741, LM358), comparadores, reguladores (7805, LM317 — ya vistos), temporizador 555, compuertas lógicas de la familia 74xx/40xx, ADC/DAC de función fija|
> |**Programables**|Su comportamiento se define después de fabricado, mediante software o configuración cargada por el usuario|Microcontroladores, FPGAs, CPLDs, memorias programables|
> 
> > [!note] 📌 Nota clave
> >
> > 📌 Esta unidad se enfoca exclusivamente en los **no programables**: su lógica interna es inmodificable, pero siguen siendo enormemente versátiles porque su comportamiento externo se puede ajustar con componentes pasivos — exactamente como ya viste con el LM317, donde $R_1$ y $R_2$ definen el voltaje de salida sin alterar el chip en sí.

---

## 📦 Encapsulados Comunes

> [!note] 📦 Cómo se presenta físicamente un CI
> 
> |Encapsulado|Descripción|Uso típico|
> |:---|:---|:---|
> |**DIP (Dual In-line Package)**|Dos filas paralelas de pines, para montaje en protoboard o socket|Prototipado, laboratorio (555, op-amps clásicos)|
> |**SOIC / SMD**|Montaje superficial, mucho más pequeño|Producción en serie, PCBs compactas|
> |**TO-220 / TO-92**|Con pines robustos, a veces con disipador|Reguladores de potencia (7805, LM317), transistores de potencia|

---

## 🔭 Vista Previa: Qué Viene en Esta Unidad

> [!note] 🔭 Los CI no programables que se estudiarán a continuación
> 
> |Próxima nota|CI protagonista|Función|
> |:---|:---|:---|
> |**02 — Aplicaciones de los OPAMs**|Amplificador operacional|Minimización de ruido (amplificador diferencial, seguidor de tensión, filtros activos)|
> |**03 — Configuraciones Lineales Básicas del OPAM**|Amplificador operacional|Inversor, no inversor, sumadores, eliminación de DC, convertidores V-I/I-V|
> |**04 — Integrador, Derivador y No Lineales**|Amplificador operacional|Integrador, derivador, comparadores, rectificadores, log/antilog|
> |**05 — Ejercicios Resueltos y de Oposición**|Amplificador operacional|Análisis nodal, Thevenin y problemas de oposición|
> |**06 — Aplicaciones de 555 / ADC / PWM**|Temporizador 555, convertidores ADC, generación de PWM|Acondicionamiento de señales|
> |**07 — Lógica fija**|Compuertas lógicas (familias 74xx/40xx)|Circuitos combinacionales y tablas de verdad|

> [!note] 🖼️ Vista Previa: Qué Viene en Esta Unidad
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 22 jul 2026, 13_19_52.png]]
> 
> **Pie de imagen:**
>
> 1. La infografía resume en un solo vistazo de qué trata el tema: qué es un CI no programable, sus ventajas principales, su clasificación (por nivel de integración SSI→VLSI y por función), los encapsulados más comunes (DIP, SOIC, TO-220, entre otros) y sus aplicaciones típicas.
> 2. Es un mapa visual del contenido de la unidad, más que un diagrama de circuito.
> 
> **Por qué importa:** Sirve como repaso rápido antes de entrar en detalle: si algo de la infografía no te cuadra, es la señal de que esa parte conviene repasarla con las secciones siguientes antes de avanzar.

---

## 📝 Ejercicios Propuestos

> [!example]- ✏️ Ejercicio — Clasificar circuitos integrados
> 
> **Dato:** Clasifica los siguientes CI como programables o no programables, e indica si son analógicos, digitales o mixtos: (a) LM358, (b) Arduino Uno (ATmega328P), (c) NE555, (d) 74HC08 (compuertas AND).
> 
> |CI|Programable / No programable|Tipo de señal|
> |:---|:---|:---|
> |**(a) LM358**|No programable|Analógico (amplificador operacional doble)|
> |**(b) ATmega328P**|Programable|Digital (microcontrolador)|
> |**(c) NE555**|No programable|Mixto (comparadores analógicos internos, salida digital)|
> |**(d) 74HC08**|No programable|Digital (compuertas AND fijas)|

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
> 
> - [ ] Explico qué es un circuito integrado y su ventaja frente a un circuito discreto.
> - [ ] Distingo un CI programable de uno no programable con un ejemplo de cada uno.
> - [ ] Reconozco los encapsulados DIP, SOIC y TO-220.
>

> [!note] 🎯 Nivel Intermedio
> 
> - [ ] Clasifico un CI dado como analógico, digital o mixto.
> - [ ] Ubico un CI dentro de la escala de integración (SSI, MSI, LSI, VLSI).
> - [ ] Explico por qué el LM317 (visto en fuentes lineales) es un ejemplo de CI no programable ajustable.
>

> [!note] 🎯 Nivel Avanzado
> 
> - [ ] Justifico la elección entre un CI no programable de función fija y uno programable para un diseño dado, según flexibilidad y costo.
> - [ ] Anticipo qué tipo de CI no programable (OPAM, 555, lógica fija) conviene para un requerimiento específico de acondicionamiento de señal.

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u3

> [!note] 🧠 Repasa con Spaced Repetition
>
> - ¿Qué es un circuito integrado?::Un circuito electrónico completo fabricado sobre un chip semiconductor que integra transistores, resistencias y capacitores. <!--SR:!2027-02-15,1,250-->
> - ¿Cuáles son las ventajas de integrar un circuito?::Menor tamaño y costo en volumen, alta consistencia, menor consumo y menos parásitos. <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se clasifican los CI por tipo de señal?::Analógicos (señales continuas), digitales (binarias) y mixtos (ambas). <!--SR:!2027-02-15,1,250-->
> - ¿Qué significan SSI, MSI, LSI y VLSI?::Escalas de integración: decenas (SSI), cientos (MSI), miles (LSI) y millones o más (VLSI) de elementos por chip. <!--SR:!2027-02-15,1,250-->
> - ¿Qué diferencia hay entre un CI programable y uno no programable?::El programable define su función después de fabricado (microcontrolador, FPGA); el no programable tiene función fija (LM358, 555, 74HC08). <!--SR:!2027-02-15,1,250-->
> - ¿Para qué se usa un encapsulado DIP y uno SOIC?::DIP para protoboard, socket y laboratorio; SOIC/SMD para producción en serie y PCB compactas. <!--SR:!2027-02-15,1,250-->
> - ¿Qué es el pinout de un CI?::La asignación y numeración de sus pines, orientada por la muesca o el punto marcado en el encapsulado. <!--SR:!2027-02-15,1,250-->

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-01-03-mind.svg]]
> 
> **Se lee así:** El mapa mental organiza todo lo visto en la nota en torno a la raíz "Circuitos Integrados No Programables": qué es un CI y sus ventajas, las tres clasificaciones (señal, escala SSI–VLSI y programabilidad), los encapsulados (DIP, SOIC, TO-220) y los ejemplos no programables (OPAMs, 555, reguladores 78xx/LM317, compuertas lógicas fijas).
> 
> **Por qué importa:** Es el repaso de un minuto antes de cerrar la nota: si puedes reconstruir mentalmente esas cuatro ramas sin mirar, tienes el tema dominado; si no, sabes exactamente qué sección releer.

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] A. Sedra y K. Smith, _Microelectronic Circuits_, 7th ed. New York, USA: Oxford University Press, 2015.
> 
> [2] R. L. Boylestad y L. Nashelsky, _Electrónica: Teoría de Circuitos y Dispositivos Electrónicos_, 10th ed. México: Pearson, 2009.
> 
> [3] A. R. Hambley, _Electrical Engineering: Principles and Applications_, 7th ed. Hoboken, NJ, USA: Pearson, 2018.
>

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - [[05 - Reguladores en Fuentes Lineales|tipo:ver_también|05 - Reguladores en Fuentes Lineales]] — el 78xx/79xx y el LM317 son, en sí mismos, ejemplos de CI no programables ya estudiados.
> - [[02 - El Diodo - Unión P-N|tipo:ver_también|02 - El Diodo - Unión P-N]] y [[03 - Transistor BJT|tipo:ver_también|03 - Transistor BJT]] — los componentes discretos que un CI integra internamente en un solo chip.
> - Siguiente nota (Unidad 3, punto 2): Aplicaciones de los OPAMs para minimización de ruido.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[02 - Aplicaciones de los OPAMs - Minimización de Ruido|tipo:ver_también|02 - Aplicaciones de los OPAMs - Minimización de Ruido]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #circuitosIntegrados #CInoProgramable #EYAG1037 #FESD #ESPOL #unidad3
