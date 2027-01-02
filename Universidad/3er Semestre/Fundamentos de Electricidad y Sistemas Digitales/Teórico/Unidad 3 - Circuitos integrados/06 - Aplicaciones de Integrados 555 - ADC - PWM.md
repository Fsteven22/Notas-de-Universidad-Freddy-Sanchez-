---
tags: [unidad3, circuitos-integrados]
dg-publish: true
---
# ⏱️ Aplicaciones de Integrados 555, ADC y PWM — Acondicionamiento de Señales

## 🎯 Introducción

> [!info] 💡 ¿Qué es el acondicionamiento de señales?
> 
> Muchas señales del mundo real (temperatura, luz, sonido, posición) son **analógicas** y continuas, pero los sistemas digitales solo entienden **unos y ceros**. El **acondicionamiento de señales** es el conjunto de técnicas que adaptan, generan o convierten señales para que puedan ser procesadas, transmitidas o utilizadas por otro circuito.
> 
> En esta sección se cubren tres bloques muy usados en la práctica:
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-06-01-graph.svg]]
> 
> **Se lee así:** El diagrama toma la señal analógica o temporizada y muestra a dónde puede ir: al 555 para temporizar y oscilar, a la modulación PWM para controlar potencia promedio, o al ADC para convertirse en un dato digital que un microcontrolador pueda procesar. Las tres salidas cuelgan del mismo problema de origen.
> 
> **Por qué importa:** Ubica el papel de cada bloque en la cadena de acondicionamiento: el 555 genera tiempos y PWM, el ADC digitaliza — confundirlos lleva a usar un 555 donde hacía falta un conversor (o viceversa).

---

## 📐 Definiciones Formales: Temporizador 555, PWM y ADC

> [!note] 📐 Definiciones clave
>
> - **Circuito integrado 555:** temporizador mixto con dos comparadores internos (umbrales $\tfrac13V_{CC}$ y $\tfrac23V_{CC}$), un flip-flop y un transistor de descarga.
> - **Modo astable:** oscilador libre que genera onda cuadrada; $f=\dfrac{1.44}{(R_1+2R_2)C}$ y $D=\dfrac{R_1+R_2}{R_1+2R_2}$.
> - **Modo monoestable:** genera un solo pulso de duración $t=1.1RC$ por cada disparo en el pin 2 (Trigger).
> - **Modo biestable (Schmitt):** mantiene el estado; Trigger (pin 2) pone la salida en ALTO (SET), Reset (pin 4) la pone en BAJO (RESET) y Threshold (pin 6) se conecta a tierra.
> - **PWM (modulación por ancho de pulso):** varía el tiempo en ALTO respecto al período; $D=t_{on}/T$ y tensión promedio $V_{prom}=D\cdot V_{max}$.
> - **ADC (conversor analógico-digital):** traduce una tensión analógica a un código binario de $n$ bits; $\text{Niveles}=2^n$ y $LSB=V_{ref}/2^n$.
> - **Tipos de ADC:** flash (muy rápido, $2^n-1$ comparadores), aproximaciones sucesivas SAR (rápido y económico), rampa (lento y preciso) y sigma-delta (sobremuestreo y alta resolución).
> - **Criterio de muestreo (Nyquist):** la frecuencia de muestreo debe cumplir $f_s>2f_{max}$ para evitar aliasing al digitalizar una señal.

---

## ⏱️ El Circuito Integrado 555

> [!info] 🔧 ¿Qué es el 555?
> 
> El **555** es un circuito integrado clásico de temporización, formado internamente por dos comparadores, un flip-flop SR y un transistor de descarga. Se alimenta con un rango amplio de voltaje (típicamente 4.5 V a 16 V) y puede operar en tres configuraciones principales: **astable** (oscilador libre), **monoestable** (disparado por pulso único) y **biestable** (flip-flop SR sin temporización).
>

> [!note] 🔁 Modo Astable (oscilador)
> 
> Genera una onda cuadrada continua sin necesidad de señal de disparo externa. Se configura con dos resistencias ($R_1$, $R_2$) y un capacitor ($C$).
> 
> $$f = \frac{1.44}{(R_1 + 2R_2),C}$$
> 
> $$D = \frac{R_1 + R_2}{R_1 + 2R_2}$$
> 
> Donde $D$ es el **ciclo de trabajo (duty cycle)**, siempre mayor a 50 % en la configuración clásica de 3 pines externos (se puede bajar de 50 % agregando un diodo en paralelo con $R_2$).
> 
> - Usos: generación de reloj para lógica digital, parpadeo de LEDs, tonos audibles, base de tiempo para otros circuitos.
>

> [!note] ⚡ Modo Monoestable (disparado)
> 
> Genera un único pulso de duración fija cada vez que recibe un flanco de disparo en el pin _Trigger_. Se configura con una resistencia $R$ y un capacitor $C$.
> 
> $$t = 1.1, R, C$$
> 
> - Usos: temporizadores de retardo, anti-rebote (debounce) de pulsadores, generación de pulsos de ancho controlado a partir de un evento.
>

> [!note] 🔒 Modo Biestable (Flip-Flop SR)
>
> A diferencia de los otros dos modos, el biestable **no usa red RC de temporización** — no hay condensadores ni resistencias que definan tiempos. Su comportamiento depende exclusivamente de dos entradas digitales, y el circuito se comporta como un **flip-flop Set-Reset (latch SR)**: permanece indefinidamente en uno de dos estados estables (salida ALTA o BAJA) hasta que una señal externa lo obliga a cambiar.
>
> |Pin|Función en modo biestable|
> |:---|:---|
> |**Pin 2 (Trigger)**|Entrada **SET**: un pulso en BAJO pone la salida en ALTO|
> |**Pin 4 (Reset)**|Entrada **RESET**: un pulso en BAJO fuerza la salida a BAJO|
> |**Pin 6 (Threshold)**|Conectado directamente a **tierra** — evita que el temporizador cambie de estado por sí solo|
> |**Pin 7 (Discharge)**|No se utiliza; se deja sin conectar|
>
> Ambos pines de control (2 y 4) se mantienen normalmente en ALTO mediante resistencias **pull-up** (típicamente 10 kΩ) hacia $V_{CC}$; el cambio de estado ocurre al llevarlos momentáneamente a BAJO (por ejemplo, con un pulsador a tierra).
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-06-02-graph.svg]]
> 
> **Se lee así:** El diagrama muestra las tres situaciones posibles del 555 biestable: un pulso en BAJO en Trigger pone la salida en ALTO y se enclava, un pulso en BAJO en Reset la pone en BAJO y se enclava, y con ambos pines en ALTO (reposo) la salida conserva su último estado. Es la tabla de verdad del latch SR dibujada como flujo de decisiones.
> 
> **Por qué importa:** Entender que la salida depende del último pulso y no de la duración del mismo evita medir "anchos de pulso" donde solo hay enclavamiento — el error típico al confundir el biestable con el monoestable.
>
> > [!note] 📌 Nota clave
> >
> > 📌 Es, en esencia, una **memoria de 1 bit**: no mide tiempo, solo recuerda cuál de los dos botones se presionó por última vez.
>

> [!success] 📊 Astable vs. Monoestable vs. Biestable
> 
> |Característica|Astable|Monoestable|Biestable|
> |:---|:---|:---|:---|
> |**Salida**|Onda cuadrada continua|Un solo pulso por disparo|Se mantiene ALTA o BAJA indefinidamente|
> |**Componentes clave**|$R_1, R_2, C$|$R, C$|Ninguno de temporización (solo resistencias pull-up en Trigger/Reset)|
> |**Fórmula principal**|$f = 1.44/((R_1+2R_2)C)$|$t = 1.1RC$|No aplica (no hay temporización)|
> |**Disparo externo**|No requerido|Requerido (flanco en _Trigger_)|Requerido en dos pines (_Trigger_ = SET, _Reset_ = RESET)|
> |**Pin Threshold (6)**|Conectado a la red RC|Conectado a la red RC|Conectado directamente a tierra|
> |**Aplicación típica**|Osciladores, generación de PWM|Retardos, antirrebote|Memorias de 1 bit, interruptores ON/OFF, antirrebote por enclavamiento|
>

> [!example]- 🟢 Ejemplo — Demostración del 555 en modo biestable (Tarea Autónoma #2)
>
> **Circuito:** $V_{CC}=+5$ a $+15$ V. Pin 4 (Reset) y Pin 2 (Trigger) cada uno con su propia resistencia pull-up de $10\text{ k}\Omega$ hacia $V_{CC}$, y su propio pulsador hacia tierra. Pin 6 (Threshold) y Pin 5 (Control Voltage) conectados directamente a tierra a través de un capacitor de $0.01\ \mu F$ (filtrado de ruido, sin función de temporización). Pin 7 (Discharge) sin conectar. Salida (Pin 3) hacia un LED con resistencia limitadora de $470\ \Omega$.
>
> **Secuencia observada (según el cronograma de tiempos del informe):**
>
> |Intervalo|Evento|Estado de la salida (Pin 3)|
> |:---|:---|:---|
> |$t=0$ a $1\text{ s}$|Reposo — ambos pulsadores sin presionar (Trigger y Reset en ALTO)|BAJO (LED apagado)|
> |$t\approx1\text{ s}$|Se presiona el pulsador de **Trigger** — Pin 2 cae a BAJO brevemente|Cambia a ALTO|
> |$t=1.5\text{ s}$ a $5\text{ s}$|Trigger vuelve a ALTO; la salida se **enclava** en ALTO (memoria)|ALTO (LED encendido)|
> |$t\approx5\text{ s}$|Se presiona el pulsador de **Reset** — Pin 4 cae a BAJO brevemente|Cambia a BAJO|
> |$t>5.5\text{ s}$|Reset vuelve a ALTO; la salida se enclava en BAJO|BAJO (LED apagado)|
>
> > [!note] 📌 Nota clave
> >
> > 📌 Nótese que la salida **no depende de cuánto dura el pulso** (a diferencia del monoestable, donde $t=1.1RC$ fija la duración exacta): basta un pulso momentáneo en Trigger o Reset para que el estado cambie y se mantenga, sin importar que el pulsador se suelte de inmediato.

---

## 🔁 PWM (Modulación por Ancho de Pulso)

> [!info] 🔁 ¿Qué es el PWM?
> 
> El **PWM (Pulse Width Modulation)** es una técnica que representa un nivel de potencia o voltaje promedio variando el **ancho** de un pulso digital, manteniendo su frecuencia fija. Al filtrarse (por la inercia de un motor, un LED o un filtro pasa bajo), el circuito de carga "percibe" un voltaje promedio proporcional al ciclo de trabajo.
> 
> $$V_{prom} = D \times V_{max}$$
> 
> Donde $D$ es el ciclo de trabajo (0 a 1) y $V_{max}$ es el voltaje del pulso en alto.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-06-03-graph.svg]]
> 
> **Se lee así:** El diagrama muestra cómo nace una señal PWM por comparación: una onda triangular de referencia se compara con el voltaje de control que fija el nivel deseado, y el cruce de ambas define los flancos de la salida. El ancho del pulso resultante es proporcional al nivel de control.
> 
> **Por qué importa:** Es el mecanismo detrás de la fila "comparador + onda triangular" de la tabla siguiente: sin entender el cruce comparador/triangular, el duty cycle parece un truco del microcontrolador y no la consecuencia directa de $V_{prom} = D \times V_{max}$.
> 
> **Formas comunes de generar PWM:**
> 
> |Método|Descripción|
> |:---|:---|
> |**555 astable modificado**|Variando $R_2$ (o con diodo) se ajusta el duty cycle manteniendo la frecuencia|
> |**Comparador + onda triangular**|Se compara una señal de control con una portadora triangular; el cruce define el ancho del pulso|
> |**Microcontrolador**|Módulos de hardware (Timer/PWM) generan la señal digitalmente|
> 
> > [!note] 📌 Nota clave
> >
> > 📌 El PWM es la base de muchas fuentes conmutadas y controladores de motor: en vez de disipar potencia en un elemento resistivo (como en un control lineal), se conmuta a plena carga/apagado, reduciendo drásticamente las pérdidas.

---

## 🔢 ADC (Conversor Analógico-Digital)

> [!info] 🔢 ¿Qué es un ADC?
> 
> Un **ADC (Analog-to-Digital Converter)** transforma una señal analógica continua en un número digital que un sistema digital (microcontrolador, FPGA, etc.) puede procesar. El proceso involucra tres pasos:
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-06-04-graph.svg]]
> 
> **Se lee así:** El diagrama descompone la conversión A/D en sus tres pasos en cadena: la señal analógica se muestrea en instantes discretos, se cuantiza al nivel más cercano y se codifica como una palabra digital de $n$ bits. La salida final es ese número, no una copia de la onda.
> 
> **Por qué importa:** Separar muestreo, cuantización y codificación te dice dónde se pierde información en cada etapa (Nyquist en el muestreo, LSB en la cuantización) — la clave para diagnosticar aliasing o falta de resolución.
>

> [!note] 🎯 Resolución y LSB
> 
> La **resolución** $n$ (en bits) determina cuántos niveles discretos puede representar el conversor:
> 
> $$\text{Niveles} = 2^n$$
> 
> $$LSB = \frac{V_{ref}}{2^n}$$
> 
> Donde $LSB$ (bit menos significativo) es el menor cambio de voltaje que el ADC puede distinguir, y $V_{ref}$ es el voltaje de referencia del conversor.
> 
> > [!note] 📌 Nota clave
> >
> > 📌 A mayor número de bits, mayor precisión, pero también mayor tiempo de conversión y complejidad del circuito.
>

> [!note] ⏱️ Muestreo y Teorema de Nyquist
> 
> Para no perder información de la señal original, la frecuencia de muestreo $f_s$ debe cumplir:
> 
> $$f_s > 2 f_{max}$$
> 
> Donde $f_{max}$ es la componente de mayor frecuencia presente en la señal analógica. Si no se cumple, ocurre **aliasing**: frecuencias altas se "disfrazan" de frecuencias bajas falsas en la señal digitalizada.
>

> [!success] 📊 Tipos comunes de ADC
> 
> |Tipo|Principio|Velocidad|Complejidad|
> |:---|:---|:---|:---|
> |**Flash (paralelo)**|Banco de comparadores simultáneos|Muy alta|Alta (requiere $2^n-1$ comparadores)|
> |**Aproximaciones sucesivas (SAR)**|Búsqueda binaria comparando contra un DAC interno|Media-alta|Media|
> |**Rampa / doble rampa**|Cuenta el tiempo que tarda una rampa en alcanzar la señal|Baja|Baja (pero muy precisa)|
> |**Sigma-Delta**|Sobremuestreo + filtrado digital|Baja-media|Alta precisión, buena para audio/instrumentación|

> [!note] 🖼️ ADC (Conversor Analógico-Digital)
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 22 jul 2026, 13_41_51.png]]
> 
> **Pie de imagen:**
>
> 1. La infografía cubre las tres familias de la nota en un solo póster: el 555 con su pinout, sus bloques internos y sus tres modos, el ADC con sus pasos (muestreo, cuantización, codificación), sus tipos (Flash, SAR, Delta-Sigma, doble rampa) y parámetros (resolución, LSB, rango, interfaces), y el PWM con su ciclo de trabajo $D = T_{ON}/T \times 100\%$ y sus dos formas de generación.
> 2. Cierra con la combinación 555 + ADC + PWM en una cadena de adquisición y control.
> 
> **Por qué importa:** Es el resumen ejecutivo para repasar antes de los ejercicios: ver pinout, fórmulas y aplicaciones juntos evita memorizar el 555, el ADC y el PWM como temas separados cuando en un sistema real trabajan en cadena.

---

## 📝 Ejercicios Propuestos

> [!example]- ✏️ Ejercicio 1 — 555 en modo astable
> 
> **Dato:** $R_1 = 1\text{ k}\Omega$, $R_2 = 10\text{ k}\Omega$, $C = 0.1\ \mu F$.
> 
> |Paso|Acción|
> |:---|:---|
> |**1**|$f = \dfrac{1.44}{(R_1+2R_2)C} = \dfrac{1.44}{(1000+20000)\times 0.1\times10^{-6}} \approx 686\text{ Hz}$|
> |**2**|$D = \dfrac{R_1+R_2}{R_1+2R_2} = \dfrac{1000+10000}{1000+20000} \approx 0.524 ;(52.4%)$|
> |**3**|Conclusión: oscilador de ~686 Hz con duty cycle cercano al 50% , útil como reloj o tono audible|
>

> [!example]- ✏️ Ejercicio 2 — Resolución de un ADC
> 
> **Dato:** ADC de $n = 10$ bits, $V_{ref} = 5\text{ V}$.
> 
> |Paso|Acción|
> |:---|:---|
> |**1**|Niveles $= 2^{10} = 1024$|
> |**2**|$LSB = \dfrac{5}{1024} \approx 4.88\text{ mV}$|
> |**3**|Conclusión: el ADC puede distinguir cambios de voltaje de aproximadamente 4.88 mV; una señal de entrada de 2.5 V se codificaría como el código digital $512$ (a mitad de escala)|
>

> [!example]- ✏️ Ejercicio 3 — Secuencia de estados de un 555 biestable
>
> **Dato:** Un 555 en modo biestable parte con la salida en BAJO. Se presiona Trigger, luego (sin tocar Reset) se vuelve a presionar Trigger, y finalmente se presiona Reset.
>
> |Paso|Acción|Estado de salida resultante|
> |:---|:---|:---|
> |**1**|Estado inicial|BAJO|
> |**2**|Primer pulso en Trigger (SET)|ALTO|
> |**3**|Segundo pulso en Trigger (SET) — la salida ya estaba en ALTO|Permanece ALTO (un SET repetido no cambia nada)|
> |**4**|Pulso en Reset (RESET)|BAJO|
>
> > [!note] 📌 Nota clave
> >
> > 📌 A diferencia de un flip-flop JK, este SR simple **no tiene un comportamiento especial** si ambas entradas se activan a la vez (condición no permitida) — en la práctica basta con no presionar los dos pulsadores simultáneamente.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
> 
> - [ ] Identifico los pines y modos de operación básicos del 555 (astable, monoestable, biestable).
> - [ ] Explico qué representa el ciclo de trabajo (duty cycle) en una señal PWM.
> - [ ] Describo en una frase qué hace un ADC y por qué es necesario entre el mundo analógico y el digital.
> - [ ] Identifico qué pines del 555 funcionan como SET y RESET en modo biestable.
>

> [!note] 🎯 Nivel Intermedio
> 
> - [ ] Calculo $f$ y $D$ de un 555 astable dados $R_1$, $R_2$ y $C$.
> - [ ] Calculo $t$ de un 555 monoestable dados $R$ y $C$.
> - [ ] Calculo la resolución (LSB) de un ADC dado su número de bits y $V_{ref}$.
> - [ ] Explico por qué el modo biestable no necesita red RC de temporización, a diferencia de los otros dos modos.
>

> [!note] 🎯 Nivel Avanzado
> 
> - [ ] Diseño un 555 astable para cumplir una frecuencia y duty cycle objetivo.
> - [ ] Explico el compromiso entre resolución, velocidad y complejidad al elegir un tipo de ADC.
> - [ ] Relaciono el teorema de Nyquist con el fenómeno de aliasing en un sistema de muestreo real.
> - [ ] Predigo el estado de salida de un 555 biestable ante una secuencia arbitraria de pulsos en Trigger y Reset.

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u3

> [!note] 🧠 Repasa con Spaced Repetition
>
> - ¿Qué bloques internos tiene el 555?::Dos comparadores con umbrales $V_{CC}/3$ y $2V_{CC}/3$, un flip-flop RS y un transistor de descarga. <!--SR:!2027-02-15,1,250-->
> - Escribe las fórmulas del 555 en modo astable.::$f=\dfrac{1.44}{(R_1+2R_2)C}$ y $D=\dfrac{R_1+R_2}{R_1+2R_2}$. <!--SR:!2027-02-15,1,250-->
> - ¿Qué duración tiene el pulso de un 555 monoestable?::$t=1.1RC$ por cada disparo en el pin 2 (Trigger). <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se conecta el 555 en modo biestable?::Trigger (pin 2) como SET, Reset (pin 4) como RESET y Threshold (pin 6) a tierra; mantiene su estado como memoria de 1 bit. <!--SR:!2027-02-15,1,250-->
> - ¿Qué es el duty cycle en PWM y qué tensión promedio produce?::$D=t_{on}/T$; la tensión promedio es $V_{prom}=D\cdot V_{max}$. <!--SR:!2027-02-15,1,250-->
> - ¿Cuántos niveles y cuál es el LSB de un ADC de $n$ bits?::Niveles $=2^n$; $LSB=V_{ref}/2^n$ (por ejemplo, 10 bits y 5 V dan 1024 niveles y $4.88\,\text{mV}$). <!--SR:!2027-02-15,1,250-->
> - ¿Qué características tienen los ADC flash y SAR?::Flash: muy rápido pero necesita $2^n-1$ comparadores; SAR: búsqueda binaria con DAC interno, velocidad media-alta y costo moderado. <!--SR:!2027-02-15,1,250-->
> - ¿Qué condición de muestreo exige el teorema de Nyquist?::Muestrear a $f_s>2f_{max}$ para reconstruir la señal sin aliasing. <!--SR:!2027-02-15,1,250-->

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-06-05-mind.svg]]
> 
> **Se lee así:** El mapa mental resume la nota en tres ramas: el temporizador 555 con sus tres modos (astable con $f$ y duty cycle, monoestable con $t = 1.1RC$, biestable como flip-flop SR sin red RC), el PWM con su voltaje promedio y sus formas de generación, y el ADC con muestreo/Nyquist, cuantización/LSB y sus tipos (Flash, SAR, Rampa, Sigma-Delta).
> 
> **Por qué importa:** Es el repaso de un minuto antes de cerrar la unidad: si una rama del mapa no te resulta familiar, esa es la sección a volver a leer antes de pasar al tema de lógica fija.

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] A. Sedra y K. Smith, _Microelectronic Circuits_, 7th ed. New York, USA: Oxford University Press, 2015, pp. 1085–1120.
> 
> [2] R. L. Boylestad y L. Nashelsky, _Electrónica: Teoría de Circuitos y Dispositivos Electrónicos_, 10th ed. México: Pearson, 2009, pp. 750–780.
> 
> [3] Texas Instruments, _NE555 Precision Timers Datasheet_, 2014.
> 
> [4] A. R. Hambley, _Electrical Engineering: Principles and Applications_, 7th ed. Hoboken, NJ, USA: Pearson, 2018, pp. 610–640.
>
> [5] Cajape R., Sánchez F., Terán E., Vega A., _Tarea Autónoma #2 — Demostración 555 Biestable_, EYAG1037, FIEC-ESPOL, I PAO 2026.
>

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - [[02 - Aplicaciones de los OPAMs - Minimización de Ruido|tipo:ejercicio|02 - Aplicaciones de los OPAMs - Minimización de Ruido]] → [[03 - Configuraciones Lineales Básicas del OPAM|tipo:ejercicio|03 - Configuraciones Lineales Básicas del OPAM]] → [[04 - Integrador, Derivador y Circuitos No Lineales|tipo:ejercicio|04 - Integrador, Derivador y Circuitos No Lineales]] → [[05 - Ejercicios Resueltos y de Oposición|tipo:ejercicio|05 - Ejercicios Resueltos y de Oposición]] — bloque completo de OPAMs del PDF EjREsAmpOp.
> - [[01 - CI no programables|tipo:ver_también|01 - CI no programables]] — fundamento de los CI usados aquí.
> - [[07 - Lógica fija y tablas de verdad|tipo:ver_también|07 - Lógica fija y tablas de verdad]] — siguiente tema de la unidad: lógica digital fija (el biestable comparte la idea de "enclavamiento" con los flip-flops que se ven más adelante en Unidad 4).

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[07 - Lógica fija y tablas de verdad|tipo:ver_también|07 - Lógica fija y tablas de verdad]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #circuitosIntegrados #555 #PWM #ADC #modoBiestable #acondicionamientoDeSeñales #EYAG1037 #FESD #ESPOL #unidad3
