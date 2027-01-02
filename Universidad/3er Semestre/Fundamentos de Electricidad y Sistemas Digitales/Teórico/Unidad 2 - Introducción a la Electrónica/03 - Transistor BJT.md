---
tags: [unidad2, electronica]
dg-publish: true
---

# ⚙️ Transistor BJT — Switch o Amplificador

## 🎯 Introducción

> [!info] ⚙️ ¿Qué es el transistor?
> 
> El **transistor BJT (Bipolar Junction Transistor)** es un elemento semiconductor de tres terminales formado por dos uniones P-N (ver [[02 - El Diodo - Unión P-N]]). Puede operar como **interruptor (switch)** o como **amplificador de señal**.
> 
> |Terminal|Símbolo|Función|
> |:---|:---|:---|
> |**Base (B)**|Control|Controla la corriente de colector|
> |**Colector (C)**|Principal|Por donde entra la corriente principal|
> |**Emisor (E)**|Salida|Por donde sale la corriente total|

---

## 📐 Definiciones Formales: Transistor Bipolar de Unión (BJT)

> [!note] 📐 Definiciones clave
>
> - **Transistor BJT:** dispositivo semiconductor de tres terminales (base, colector y emisor) cuyo flujo de colector se controla con la corriente de base.
> - **Terminales:** la base controla, el colector recibe la corriente principal y el emisor entrega la corriente total.
> - **NPN y PNP:** el NPN tiene capas N-P-N y su flecha de emisor apunta hacia afuera; el PNP tiene capas P-N-P y la flecha apunta hacia adentro.
> - **Relaciones fundamentales:** $I_E = I_C + I_B$ (KCL, siempre) y $I_C = \beta I_B$ solo en zona activa.
> - **Ganancia $\beta$:** relación entre corriente de colector y de base ($\beta=I_C/I_B$), típicamente entre 50 y 300; es adimensional.
> - **Región de corte:** $I_B=0$ e $I_C\approx0$; el transistor se comporta como interruptor abierto ($V_{CE}\approx V_{CC}$).
> - **Región activa:** $I_B>0$ sin saturar; $I_C=\beta I_B$ y $V_{CE}$ es variable; se usa como amplificador.
> - **Región de saturación:** $I_B$ es suficientemente grande; $I_C\approx I_{C(sat)}$ y $V_{CE}\approx0$; se usa como interruptor cerrado.
> - **Criterio de saturación forzada:** el diseñador exige $I_B \ge I_{C(sat)}/\beta_{forzada}$ para garantizar que el BJT conmute sin disipar demasiado.

---

## 🧠 ¿Cómo funciona, en palabras simples?

> [!tip] 🚰 Analogía de la llave de agua
> 
> Imagina una tubería principal con una llave de paso. Girar la llave requiere muy poca fuerza (tu mano), pero controla un chorro de agua mucho más grande que fluye por la tubería.
> 
> El transistor hace exactamente eso, pero con corriente eléctrica:
> 
> - La **Base** es como la llave: una corriente pequeña ($I_B$) es todo lo que necesitas para "abrir" o "cerrar" el paso.
> - El **Colector → Emisor** es la tubería principal: por ahí fluye la corriente grande ($I_C$), que puede ser cientos de veces mayor que $I_B$.
> - Cuánto abras la llave (cuánto $I_B$ metas) determina cuánta agua pasa (cuánto $I_C$ circula) — eso es **amplificar**.
> - Si cierras la llave del todo, no pasa agua (**corte**). Si la abres al máximo, pasa todo lo que la tubería permite (**saturación**).
> 
> > [!tip] 💡 Clave
> >
> > 💡 En una unión (Emisor-Base) el transistor está "abierto" a propósito (como un diodo en directa) para que la corriente entre; en la otra unión (Base-Colector) está "cerrado" a propósito (como un diodo en inversa) para que la corriente no se escape por ahí, sino que sea "succionada" hacia el Colector.

---

## 🔀 Estructura NPN vs PNP

> [!note] 🔀 Dos sabores del mismo dispositivo
> 
> El NPN y el PNP funcionan bajo el mismo principio (una corriente pequeña de base controla una corriente grande), pero con los materiales y las corrientes invertidas entre sí.
> 
> |Aspecto|NPN|PNP|
> |:---|:---|:---|
> |**Estructura**|N — P — N|P — N — P|
> |**Portador mayoritario**|Electrones|Huecos|
> |**Flecha en el símbolo (emisor)**|Apunta hacia afuera de la base|Apunta hacia adentro de la base|
> |**Polaridades típicas para conducir**|$V_C > V_B > V_E$|$V_E > V_B > V_C$|
> |**Uso más común**|El más usado en la práctica|Complementa al NPN en algunos diseños (ej. push-pull)|
> 
> **Cómo leer la flecha del símbolo — el truco fácil:**
> 
> - **NPN:** "**N**ot **P**ointing i**N**" → la flecha **no apunta hacia adentro** (sale de la base).
> - **PNP:** la flecha **sí apunta hacia adentro** (entra hacia la base).

---

## 📐 Relaciones Fundamentales de Corriente

> [!note] 📐 Ecuaciones base
> 
> En números: toda la corriente que entra por el Emisor sale repartida entre Base y Colector. Y mientras el transistor está "amplificando" (región activa), la corriente de Colector es simplemente beta veces la de Base.
> 
> $$\boxed{I_E = I_C + I_B} \quad \text{(siempre — KCL)}$$
> 
> $$\boxed{I_C = beta \cdot I_B} \quad \text{(solo en zona activa)}$$
> 
> Donde beta es la **ganancia de corriente** (típicamente entre 20 y 500).

---

## 🔄 Regiones de Operación

> [!note] 🔄 Corte, Activa y Saturación
> 
> Siguiendo la analogía de la llave: **corte** = llave cerrada (nada pasa), **activa** = llave a medio abrir (tú controlas cuánto pasa), **saturación** = llave abierta al máximo (ya no puedes controlar más, pasa todo lo que la tubería permite).
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-03-01-graph.svg]]
> 
> |Región|Condición|$I_C$|$V_{CE}$|Uso|
> |:---|:---|:---|:---|:---|
> |**Corte**|$I_B = 0$|$\approx 0$|$V_{CC}$|Switch abierto|
> |**Activa**|$I_B > 0$, sin saturar|$beta \cdot I_B$|Variable|Amplificador|
> |**Saturación**|$I_B$ suficientemente grande|$I_{C_{max}}$|$\approx 0$|Switch cerrado|

> [!note] 🖼️ Regiones de Operación
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 20 jun 2026, 21_58_10.png]]
> 
> **Pie de imagen:**
>
> 1. **Estructura:** NPN vs PNP con tres capas y la flecha en el emisor.
> 2. **Funcionamiento:** dopado y unión E-B en directa, B-C en inversa, con $I_B$ controlando $I_C$.
> 3. **Regiones:** corte (interruptor abierto), activa directa (amplificador) y saturación (interruptor cerrado), con sus circuitos equivalentes y el resumen comparativo NPN vs PNP.
> 
> **Por qué importa:** concentra la decisión clave de cada ejercicio — identificar la región antes de aplicar $I_C = \beta \cdot I_B$, $I_C \approx 0$ o $I_{C(sat)}$ — y evita calcular sin verificar primero la región de operación.

---

## 🧮 Metodología para Análisis como Switch

> [!warning] 🧮 Pasos para determinar la región de operación
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-03-02-graph.svg]]
> 
> **Datos típicos del problema:**
> 
> - $V_{BEON}$: tensión base-emisor en conducción ($\approx 0.7\text{ V}$ para Si)
> - $V_{CEsat}$: tensión colector-emisor en saturación ($\approx 0.2\text{ V}$)
> - beta: ganancia de corriente
>

> [!tip] 📌 Regla práctica para forzar saturación
> 
> Para garantizar que el transistor entre en saturación, la corriente de base debe cumplir:
> 
> $$I_B >= \frac{I_{C(sat)}}{beta_{forzada}}$$
> 
> Donde $beta_{forzada}$ es un valor reducido (entre 5 y 10) que introduce un **margen de seguridad**.

---

## ✅ Metas de Aprendizaje
> [!note] Nivel Basico
>
> - [ ] Identifico terminales B, C, E y leo la flecha del simbolo para distinguir NPN vs PNP.
> - [ ] Escribo IE = IC + IB y en activa IC = beta·IB con beta tipico 20-500.
> - [ ] Distingo corte (IB=0, switch abierto), activa (amplificador) y saturacion (VCE 0.2 V, switch cerrado).
>

> [!note] Nivel Intermedio
>
> - [ ] Aplico la metodologia de 5 pasos (asumir activa -> KVL base -> IC -> KVL colector -> verificar VCE).
> - [ ] Calculo ICsat = (VCC-VCEsat)/(RC+RE) y verifico si ICactiva > ICsat para declarar saturacion.
> - [ ] Aplico la regla de saturacion forzada con beta forzada 5-10 para garantizar margen.
>

> [!note] Nivel Avanzado
>
> - [ ] Diseno la RB o VIN minima para forzar saturacion dado VCC, RC, RE y beta.
> - [ ] Justifico por que la union EB debe estar en directa y BC en inversa para amplificar.
> - [ ] Predigo el modo de un BJT en un circuito mixto y uso la analogia de la llave de agua.

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u2

> [!note] 🧠 Repasa con Spaced Repetition
>
> - ¿Cuáles son los tres terminales de un BJT y su función?::Base (controla), colector (corriente principal) y emisor (salida de la corriente total). <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se distinguen NPN y PNP en el símbolo?::La flecha del emisor: en NPN apunta hacia afuera y en PNP hacia adentro. <!--SR:!2027-02-15,1,250-->
> - Escribe las dos relaciones fundamentales de corriente del BJT.::$I_E=I_C+I_B$ siempre; $I_C=\beta I_B$ solo en zona activa. <!--SR:!2027-02-15,1,250-->
> - ¿Cuáles son las tres regiones de operación del BJT?::Corte (interruptor abierto), activa (amplificador) y saturación (interruptor cerrado). <!--SR:!2027-02-15,1,250-->
> - ¿Qué condición garantiza saturación en un BJT?::$I_B \ge I_{C(sat)}/\beta_{forzada}$; así se asegura que $V_{CE}\approx0$. <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se usa un BJT como interruptor?::Se conmuta entre corte (LED/carga apagada) y saturación (carga encendida), nunca en zona activa. <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se usa un BJT como amplificador?::Se polariza en zona activa, donde $I_C=\beta I_B$ y una pequeña señal de base modula una corriente mayor de colector. <!--SR:!2027-02-15,1,250-->

---

## 📝 Ejercicios Propuestos

> [!question] 📋 Nivel 1 — Básico
>
> **1.** Un BJT tiene $\beta=100$ y $I_B=20\,\mu\text{A}$ en zona activa. Calcula $I_C$ e $I_E$.
>
> **2.** ¿Qué portador es mayoritario en un transistor NPN y hacia dónde apunta su flecha de emisor?
>
> **3.** ¿En qué región está el BJT si $I_B=0$ y $V_{CE}\approx V_{CC}$?
>

> [!success]- ✅ Respuestas — Nivel 1 — Básico
>
> **1.** $I_C=\beta I_B = 100\times20\,\mu\text{A}=2\,\text{mA}$; $I_E=I_C+I_B=2.02\,\text{mA}$.
>
> **2.** Electrones; la flecha del emisor apunta hacia afuera de la base.
>
> **3.** En corte: equivale a un interruptor abierto.
>

> [!question] 📋 Nivel 2 — Intermedio
>
> **1.** Para saturar un BJT se necesita $I_{C(sat)}=50\,\text{mA}$ con $\beta_{forzada}=10$. ¿Cuál es la corriente mínima de base?
>
> **2.** Un BJT tiene $I_E=5.05\,\text{mA}$ e $I_B=50\,\mu\text{A}$. Calcula $I_C$ y $\beta$.
>
> **3.** Si $I_B=0$ y la carga está conectada al colector, ¿qué región y estado (abierto/cerrado) corresponde?
>

> [!success]- ✅ Respuestas — Nivel 2 — Intermedio
>
> **1.** $I_B \ge I_{C(sat)}/\beta_{forzada} = 50\,\text{mA}/10 = 5\,\text{mA}$.
>
> **2.** $I_C=I_E-I_B=5.05-0.05=5.00\,\text{mA}$; $\beta=I_C/I_B=5\,\text{mA}/50\,\mu\text{A}=100$.
>
> **3.** Región de corte: interruptor abierto, casi no hay corriente de colector.
>

> [!question] 📋 Nivel 3 — Avanzado
>
> **1.** Diseña la resistencia de base para saturar un BJT con $V_{CC}=12\,\text{V}$, $R_C=100\,\Omega$, $\beta_{forzada}=20$, $V_B=5\,\text{V}$ y $V_{BE}=0.7\,\text{V}$.
>
> **2.** En saturación $V_{CE}=0.2\,\text{V}$ e $I_C=100\,\text{mA}$. ¿Cuánta potencia disipa el transistor?
>
> **3.** Explica por qué un amplificador lineal no debe entrar en corte ni en saturación.
>

> [!success]- ✅ Respuestas — Nivel 3 — Avanzado
>
> **1.** $I_{C(sat)}\approx12/100=120\,\text{mA}$; $I_B\ge120/20=6\,\text{mA}$; $R_B=(5-0.7)/0.006\approx717\,\Omega$ (valor comercial cercano: $680$–$720\,\Omega$).
>
> **2.** $P=V_{CE}I_C=0.2\times0.1=20\,\text{mW}$, muy por debajo de la zona activa.
>
> **3.** Porque en corte y saturación la salida queda recortada en los extremos de la fuente y la señal se deforma; la amplificación lineal requiere permanecer en zona activa.
>

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-03-03-mind.svg]]
> 
> **Se lee así:** el mapa mental resume la nota en una raíz «Transistor BJT»: la analogía de la llave de agua ($I_B$ abre o cierra, $I_C$ fluye controlado), los terminales Base/Colector/Emisor, NPN vs PNP con la flecha del símbolo y las polaridades típicas, las ecuaciones $I_E = I_C + I_B$ e $I_C = \beta \cdot I_B$ en activa, y las tres regiones con su uso (corte, activa, saturación).
> 
> **Por qué importa:** es el índice visual para repasar el BJT completo; la analogía de la llave resuelve dudas rápido y las tres regiones son el criterio que separa un switch de un amplificador.

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] A. Sedra y K. Smith, _Microelectronic Circuits_, 7th ed. New York, USA: Oxford University Press, 2015, pp. 139–220.
>

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - [[02 - El Diodo - Unión P-N|tipo:ver_también|02 - El Diodo - Unión P-N]] — el transistor BJT combina dos uniones P-N.
> - [[01 - Semiconductores y Bandas de Energía|tipo:ver_también|01 - Semiconductores y Bandas de Energía]] — base física de las regiones N y P.
> - Previo: [[02 - El Diodo - Unión P-N|tipo:prerequisito|02 - El Diodo - Unión P-N]] y [[01 - Semiconductores y Bandas de Energía|tipo:prerequisito|01 - Semiconductores y Bandas de Energía]]
> - Siguiente: [[04 - Circuitos de Filtrado y Fuentes Lineales|tipo:ver_también|04 - Circuitos de Filtrado y Fuentes Lineales]] — donde el BJT conmuta
> - Adelante: [[02 - Aplicaciones de los OPAMs - Minimización de Ruido|tipo:ver_también|02 - Aplicaciones de los OPAMs - Minimización de Ruido]]

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[04 - Circuitos de Filtrado y Fuentes Lineales|tipo:ver_también|04 - Circuitos de Filtrado y Fuentes Lineales]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #transistor #BJT #NPN #PNP #switch #amplificador #saturacion #EYAG1037 #FESD #ESPOL #unidad2
