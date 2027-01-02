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
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/03_-_Transistor_BJT_01.svg]]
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
> **Se lee así:** el póster desarrolla la estructura física NPN vs PNP (tres capas y la flecha en el emisor), el dopado y funcionamiento básico (unión E-B en directa, B-C en inversa, $I_B$ controlando $I_C$), y las tres regiones de operación — corte (interruptor abierto), activa directa (amplificador) y saturación (interruptor cerrado) — con sus circuitos equivalentes y el resumen comparativo NPN vs PNP.
> 
> **Por qué importa:** concentra la decisión clave de cada ejercicio — identificar la región antes de aplicar $I_C = \beta \cdot I_B$, $I_C \approx 0$ o $I_{C(sat)}$ — y evita calcular sin verificar primero la región de operación.

---

## 🧮 Metodología para Análisis como Switch

> [!warning] 🧮 Pasos para determinar la región de operación
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/03_-_Transistor_BJT_02.svg]]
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

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/03_-_Transistor_BJT_03.svg]]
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