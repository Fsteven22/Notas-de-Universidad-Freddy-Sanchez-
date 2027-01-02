---
dg-publish: true
tags: [EYAG1037, unidad1, electricidad]
---

# 🔧 Elementos Básicos de un Circuito Eléctrico

## 🎯 Introducción

> [!info]- 💡 ¿Qué es un circuito eléctrico?
>
> Un **circuito eléctrico** es una trayectoria cerrada por la que puede fluir corriente eléctrica. Está compuesto por elementos interconectados que generan, transportan, almacenan o disipan energía eléctrica.
>
> **Analogía del mundo real:**
>
> - Un circuito eléctrico es como un sistema de tuberías cerrado: la **fuente** es la bomba, los **conductores** son las tuberías, y los **elementos pasivos** (resistencias, capacitores, inductores) son válvulas, depósitos y serpentines que controlan o almacenan el flujo.
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-01-graph.svg]]
>
> **Condición esencial:** El circuito debe ser **cerrado** para que la corriente fluya. Un circuito abierto interrumpe el flujo.
>
> | Elemento | Función principal | Símbolo |
> |:---|:---|:---|
> | **Fuente** | Provee energía al circuito | 🔋 |
> | **Conductor** | Transporta la corriente | ➖ |
> | **Resistencia** | Disipa energía (calor) | ⊟ |
> | **Capacitor** | Almacena energía en campo eléctrico | ⊣⊢ |
> | **Inductor** | Almacena energía en campo magnético | ⌇ |
> 
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260519225402.png]]
>
> **Pie de imagen:**
>
> 1. **Elementos:** fuente, conductor, resistencia, capacitor e inductor.
> 2. **Símbolos:** aparecen con el símbolo con que se representarán en todos los diagramas de la materia.
>
> **Por qué importa:** reconocer cada símbolo de un vistazo es el prerrequisito de todo lo que sigue: serie, paralelo, teoremas de análisis y, más adelante, semiconductores.

> [!note] 🖼️ Introducción
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260519230346.png]]
>
> **Pie de imagen:**
>
> 1. La figura da la panorámica del tema.
> 2. Qué es un circuito (trayectoria cerrada), qué elementos lo forman y por qué debe cerrarse para que la corriente fluya.
>
> **Por qué importa:** fija el modelo mental antes de entrar al detalle de cada componente.

> [!note] 🖼️ Introducción
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260519225934.png]]
>
> **Pie de imagen:**
>
> 1. Segunda figura de la introducción.
> 2. La misma idea de circuito cerrado en una configuración concreta, para ver cómo se conectan en la práctica.
>
> **Por qué importa:** evita confundir una lista suelta de componentes con un circuito que de verdad conduce.

---

## 📐 Definiciones Formales: Elementos de Circuito y Fuentes

> [!note] 📐 Definiciones clave
>
> - **Circuito eléctrico:** trayectoria cerrada de corriente formada por elementos activos (fuentes) y pasivos (resistencia, capacitor, inductor).
> - **Conductor:** material de baja resistividad que transporta corriente; el cobre ofrece el mejor equilibrio entre costo y conductividad.
> - **Resistencia:** oposición al paso de la corriente, $R=\rho l/A$, en ohmios ($\Omega$); disipa energía como calor, $P=I^2R$.
> - **Capacitor:** almacena energía en campo eléctrico, $C=Q/V=\varepsilon A/d$, en faradios ($\text{F}$); bloquea DC y permite AC.
> - **Inductor:** almacena energía en campo magnético, $V_L=L\,dI/dt$, en henrios ($\text{H}$); se opone a los cambios bruscos de corriente.
> - **Fuente independiente vs. dependiente:** la independiente fija su valor; la dependiente lo controla otra variable del circuito (VCVS, CCVS, VCCS, CCCS).
> - **Elemento activo vs. pasivo:** el activo puede entregar energía y controlar el flujo; el pasivo solo consume o almacena energía.
> - **Elementos de control:** interruptor (abre o cierra de forma permanente), pulsador NA/NC (temporal) y relé (accionado por una bobina).
> - **Simbología EU vs. US:** la resistencia se dibuja en zigzag (US) o rectángulo (EU); el inductor con semicírculos y la tierra con líneas decrecientes.

---

## 🎛️ Fuentes Dependientes (Controladas)

> [!note]- 🔗 Fuentes Controladas por otra Variable del Circuito
>
> Las **fuentes dependientes** (o controladas) son elementos activos cuyo valor de voltaje o corriente de salida **depende de otra tensión o corriente** existente en el circuito. Son esenciales para modelar transistores, amplificadores operacionales y otros dispositivos activos.
>
> > [!example] ✏️ Desarrollo
> >
> > A diferencia de las fuentes independientes (batería, generador), las fuentes dependientes **no tienen valor fijo**: su salida varía proporcionalmente a una variable de control $V_x$ o $I_x$ medida en otro punto del circuito.
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-02-graph.svg]]
>
> **Los cuatro tipos y su simbología:**
>
> | Tipo | Nombre completo | Ecuación | Control | Salida | Símbolo |
> |:---|:---|:---|:---|:---|:---|
> | **VCVS** | Fuente de voltaje controlada por voltaje | $V_s = \mu \cdot V_x$ | $V_x$ (V) | Voltaje | Rombo ◇ con $+/-$ |
> | **CCVS** | Fuente de voltaje controlada por corriente | $V_s = r_m \cdot I_x$ | $I_x$ (A) | Voltaje | Rombo ◇ con $+/-$ |
> | **VCCS** | Fuente de corriente controlada por voltaje | $I_s = g_m \cdot V_x$ | $V_x$ (V) | Corriente | Rombo ◇ con flecha |
> | **CCCS** | Fuente de corriente controlada por corriente | $I_s = \beta \cdot I_x$ | $I_x$ (A) | Corriente | Rombo ◇ con flecha |
>
> > [!example] ✏️ Desarrollo
> >
> > **Simbología:** Las fuentes dependientes se representan con **rombo (◇)** para diferenciarlas de las fuentes independientes (círculo ○).
>
> **Constantes de proporcionalidad:**
>
> | Constante | Tipo | Unidades |
> |:---|:---|:---|
> | $\mu$ (mu) | Ganancia de voltaje (VCVS) | Adimensional (V/V) |
> | $r_m$ | Transresistencia (CCVS) | Ohmios (Ω) |
> | $g_m$ | Transconductancia (VCCS) | Siemens (S = A/V) |
> | $\beta$ | Ganancia de corriente (CCCS) | Adimensional (A/A) |
>
> **Aplicaciones en modelos de dispositivos activos:**
>
> | Dispositivo | Modelo usa | Descripción |
> |:---|:---|:---|
> | **BJT (transistor)** | CCCS | $I_C = \beta \cdot I_B$ |
> | **FET / MOSFET** | VCCS | $I_D = g_m \cdot V_{GS}$ |
> | **Amplificador Op** | VCVS | $V_{out} = A_{ol} \cdot V_{diff}$ |
> | **Transformador** (modelo) | VCVS + CCCS | Relación de transformación $n$ |
>
> **Ejemplo resuelto:**
>
> > [!example] ✏️ Desarrollo
> >
> > Circuito con VCCS: $g_m = 0.02\,\text{S}$, $V_x = 3\,\text{V}$ (voltaje en resistencia de entrada).
> >
> > $$I_s = g_m \cdot V_x = 0.02 \times 3 = 0.06\,\text{A} = 60\,\text{mA}$$
> >
> > La fuente inyecta 60 mA sin importar el voltaje en su terminal de salida.

---
## 🔗 Conductores

> [!note]- 🧵 El Medio de Transporte
>
> Los **conductores** son materiales que permiten el flujo libre de electrones con muy poca oposición. Son el medio por el que la corriente viaja entre los componentes del circuito.
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-03-graph.svg]]
>
> **Materiales conductores más usados:**
>
> | Material | Resistividad (Ω·m) | Ventaja | Uso típico |
> |:---|:---|:---|:---|
> | **Plata** | 1.59 × 10⁻⁸ | Mejor conductor | Contactos de precisión |
> | **Cobre** | 1.72 × 10⁻⁸ | ✅ Equilibrio costo-conductividad | Cables, PCB, motores |
> | **Oro** | 2.44 × 10⁻⁸ | No se oxida | Conectores de alta confiabilidad |
> | **Aluminio** | 2.82 × 10⁻⁸ | Liviano y económico | Líneas de transmisión |
>
> **Tipos de conductores por uso:**
>
> | Tipo | Descripción | Ejemplo |
> |:---|:---|:---|
> | **Sólido** | Un solo hilo rígido | Instalaciones fijas |
> | **Trenzado** | Varios hilos entrelazados | Cables flexibles |
> | **Coaxial** | Conductor central + blindaje | Antenas, RF |
> | **Pista de PCB** | Cobre laminado sobre placa | Circuitos impresos |
>
> > [!example] ✏️ Desarrollo
> >
> > **Calibre AWG:** En América Latina se usa el estándar **AWG (American Wire Gauge)** para medir el diámetro de los conductores. A menor número AWG, mayor diámetro y mayor capacidad de corriente (ej. AWG 12 para circuitos de 20 A en hogares).

> [!note] 🖼️ Conductores
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260519225615.png]]
>
> **Pie de imagen:**
>
> 1. Conductores físicos y su calibre AWG.
> 2. La sección del cable define cuánta corriente admite, y los materiales (plata, cobre, oro, aluminio) se eligen por conductividad y uso.
>
> **Por qué importa:** un calibre mal elegido se sobrecalienta; un material mal elegido encarece o degrada la unión.

---

## 🔌 Resistencias

> [!tip]- 🔩 Disipadores de Energía
>
> La **resistencia** es el elemento pasivo que se opone al paso de la corriente, convirtiendo energía eléctrica en calor (efecto Joule).
>
> $$P = I^2 \cdot R \qquad \text{(Calor disipado)}$$
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-04-graph.svg]]
>
> **Se lee así:** el mapa de las resistencias: fijas (carbón, película metálica, bobinadas) y variables (potenciómetro de 3 terminales, reóstato de 2, termistor NTC/PTC según temperatura).
>
> **Por qué importa:** elegir fija o variable y el tipo correcto depende de la corriente que circula y del ajuste que exige el circuito.
> 
> $$R = \frac{\rho \cdot l}{A}$$
>
> Donde:
> - $R$ = Resistencia (Ohmios, Ω)
> - $\rho$ = Resistividad del material (Ω·m)
> - $l$ = Longitud del conductor (m)
> - $A$ = Área de la sección transversal (m²)
> 
> **Código de colores (4 bandas):**
>
> | Banda | Color | Dígito / Multiplicador | Tolerancia |
> |:---|:---|:---|:---|
> | 1ª–2ª | Negro | 0 | — |
> | 1ª–2ª | Café | 1 | ±1 % |
> | 1ª–2ª | Rojo | 2 | ±2 % |
> | 1ª–2ª | Naranja | 3 | — |
> | 1ª–2ª | Amarillo | 4 | — |
> | 1ª–2ª | Verde | 5 | ±0.5 % |
> | 1ª–2ª | Azul | 6 | ±0.25 % |
> | 1ª–2ª | Violeta | 7 | ±0.1 % |
> | 1ª–2ª | Gris | 8 | — |
> | 1ª–2ª | Blanco | 9 | — |
> | 3ª (mult.) | Dorado | ×0.1 | ±5 % |
> | 3ª (mult.) | Plateado | ×0.01 | ±10 % |
>
> **Ejemplo de lectura:**
>
> > [!example] ✏️ Desarrollo
> >
> > Bandas: **Rojo – Violeta – Naranja – Dorado**
> > → 2 – 7 – ×1 000 – ±5 %
> > → **27 000 Ω = 27 kΩ ±5 %**
>
> **Parámetros importantes:**
>
> | Parámetro | Descripción |
> |:---|:---|
> | **Valor nominal** | Resistencia en ohmios (Ω, kΩ, MΩ) |
> | **Tolerancia** | Variación permitida respecto al valor nominal |
> | **Potencia** | Máxima potencia disipable sin dañarse (¼ W, ½ W, 1 W, 2 W…) |
> | **Coeficiente de temperatura** | Variación de R con la temperatura (ppm/°C) |

> [!note] 🖼️ Potencia vs energía
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260519222726.png]]
> 
> **Pie de imagen:**
>
> 1. La figura compara "Potencia eléctrica vs energía".
> 2. A la izquierda, la **potencia** (vatios, kilovatios) equiparada al caudal del agua que sale del tubo; a la derecha, la **energía** (horas watt, kilowatt horas) equiparada a la cantidad de agua que termina en el balde.
> 
> **Por qué importa:** Separa dos magnitudes que la factura eléctrica confunde a diario — el ritmo de consumo (kW) y lo acumulado (kWh) — evitando el error de dimensionar medidores o planificar cargas creyendo que son lo mismo.

> [!note] 🖼️ ⊟ Resistencias
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260519225108.png]]
>
> **Pie de imagen:**
>
> 1. Resistencias reales y su código de 4 bandas.
> 2. Las dos primeras dan dígitos, la tercera multiplica y la cuarta fija la tolerancia.
>
> **Por qué importa:** leer las bandas de memoria es la verificación más rápida sin multímetro; una banda corrida es un factor 10 o 100 de error.

---

## 🔋 Capacitores

> [!tip]- ⚡ Almacenadores de Carga Eléctrica
>
> El **capacitor** (o condensador) es un elemento pasivo que almacena energía en forma de **campo eléctrico** entre dos placas conductoras separadas por un dieléctrico.
>
> $$C = \frac{Q}{V} = \varepsilon \cdot \frac{A}{d}$$
>
> Donde:
> - $C$ = Capacitancia (Faradios, F)
> - $Q$ = Carga almacenada (C)
> - $V$ = Voltaje entre las placas (V)
> - $\varepsilon$ = Permitividad del dieléctrico
> - $A$ = Área de las placas (m²)
> - $d$ = Distancia entre placas (m)
>
> **Energía almacenada:**
>
> $$E = \frac{1}{2} C V^2$$
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-05-graph.svg]]
>
> **Comparación de tipos:**
>
> | Tipo | Rango | Polaridad | Uso típico |
> |:---|:---|:---|:---|
> | **Cerámico** | 1 pF – 100 nF | No polarizado | Filtros de alta frecuencia, bypass |
> | **Poliéster** | 1 nF – 10 µF | No polarizado | Filtros de audio, temporización |
> | **Electrolítico** | 1 µF – 100 mF | ✅ Polarizado | Fuentes de poder, filtros de ripple |
> | **Tántalo** | 0.1 µF – 1 000 µF | ✅ Polarizado | Electrónica compacta |
>
> **Comportamiento en DC y AC:**
>
> | Señal | Comportamiento | Razón |
> |:---|:---|:---|
> | **DC (estacionario)** | Bloquea la corriente | Las placas se cargan completamente → no fluye corriente |
> | **AC** | Permite el paso | El campo eléctrico varía → corriente de desplazamiento |
>
> > [!warning] ⚠️ Precaución
> >
> > ⚠️ Los capacitores electrolíticos **deben conectarse respetando la polaridad** (+ y −). Invertirlos puede dañarlos o causar cortocircuito.

> [!note] 🖼️ ⊣⊢ Capacitores
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260519225814.png]]
>
> **Pie de imagen:**
>
> 1. **Tipos:** cerámico, poliéster, electrolítico y tántalo en su encapsulamiento real.
> 2. **Polaridad:** marcada en los electrolíticos.
>
> **Por qué importa:** electrolítico y tántalo son polarizados: invertirlos los daña; los no polarizados van a alta frecuencia sin miedo.

---

## ⌇ Inductores

> [!tip]- 🧲 Almacenadores de Energía Magnética
>
> El **inductor** (o bobina) es un elemento pasivo que almacena energía en forma de **campo magnético** cuando circula corriente por sus espiras.
>
> $$V_L = L \cdot \frac{dI}{dt}$$
>
> Donde:
> - $V_L$ = Voltaje en el inductor (V)
> - $L$ = Inductancia (Henrios, H)
> - $\frac{dI}{dt}$ = Tasa de cambio de la corriente (A/s)
>
> **Energía almacenada:**
>
> $$E = \frac{1}{2} L I^2$$
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-06-graph.svg]]
>
> **Comportamiento en DC y AC:**
>
> | Señal | Comportamiento | Razón |
> |:---|:---|:---|
> | **DC (estacionario)** | Se comporta como un conductor (corto circuito) | $\frac{dI}{dt} = 0$ → $V_L = 0$ |
> | **AC** | Opone cambios de corriente | Campo magnético variable induce FEM opuesta |
>
> **Aplicaciones comunes:**
>
> | Aplicación | Descripción |
> |:---|:---|
> | **Filtros** | Bloquea señales de alta frecuencia (choke) |
> | **Transformadores** | Dos inductores acoplados magnéticamente |
> | **Fuentes conmutadas** | Almacena y libera energía en ciclos |
> | **Motores y relés** | Genera campo magnético para movimiento mecánico |

> [!note] 🖼️ Inductores
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260519225956.png]]
>
> **Pie de imagen:**
>
> 1. Bobinas reales.
> 2. Espiras sobre núcleo de aire o ferrita, y cómo almacenan campo magnético mientras circula corriente por ellas.
>
> **Por qué importa:** el $dI/dt$ que manda $V_L$ explica por qué un relé chasquea y por qué las fuentes conmutadas necesitan bobinas de calidad.

---
## 🌍 Simbología EU vs US

> [!note]- 📐 Dos Estándares para los Mismos Elementos
>
> Existen dos sistemas de simbología para circuitos eléctricos. En Ecuador y Europa se usa el estándar **IEC (EU)**, mientras que en libros americanos predomina el estándar **IEEE/ANSI (US)**.
>
> | Elemento | Símbolo US (ANSI) | Símbolo EU (IEC) |
> |:---|:---|:---|
> | **Resistencia** | Zigzag /\/\/\ | Rectángulo □ |
> | **Capacitor** | Dos líneas paralelas ⊣⊢ | Dos líneas paralelas ⊣⊢ (igual) |
> | **Inductor** | Semicírculos en serie ⌇ | Rectángulo □ o espiral |
> | **Fuente de voltaje** | Círculo con +/− | Círculo con +/− (igual) |
> | **Tierra** | Líneas decrecientes ⏚ | Líneas decrecientes ⏚ (igual) |
>
> > [!warning] ⚠️ Precaución
> >
> > ⚠️ En esta materia se usará principalmente la simbología **US (ANSI)** por ser la que aparece en los libros de texto de referencia (Boylestad, Alexander & Sadiku, Hambley).

---

## 🎛️ Elementos de Control

> [!note]- 🔘 Interruptores, Pulsadores y Relés
>
> Los **elementos de control** permiten abrir o cerrar un circuito, ya sea manualmente o de forma automática/eléctrica.
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-07-graph.svg]]
>
> | Elemento | Descripción | Estado por defecto | Acción |
> |:---|:---|:---|:---|
> | **Interruptor** | Abre o cierra el circuito de forma permanente | Depende de posición | Manual |
> | **Pulsador NA** | Normalmente Abierto — cierra mientras se presiona | Abierto (sin corriente) | Al presionar: cierra |
> | **Pulsador NC** | Normalmente Cerrado — abre mientras se presiona | Cerrado (con corriente) | Al presionar: abre |
> | **Relé** | Interruptor controlado por una bobina electromagnética | Abierto (sin bobina energizada) | Al energizar bobina: cierra |
>
> **¿Cómo funciona un relé?**
>
> > [!example] ✏️ Desarrollo
> >
> > Una pequeña corriente de control energiza la **bobina** del relé, generando un campo magnético que atrae un contacto metálico y cierra (o abre) un circuito de mayor potencia. Permite controlar cargas grandes con señales pequeñas.
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-08-graph.svg]]
>
> **Se lee así:** el flujo del relé en cuatro pasos: señal de control pequeña → energiza la bobina → el campo magnético cierra el contacto → el circuito de potencia deja pasar.
>
> **Por qué importa:** es el esquema mental de todo el control industrial: miliamperios gobiernan kilovatios.

> [!note] 🖼️ Elementos de Control
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 30 may 2026, 18_49_08.png]]
>
> **Pie de imagen:**
>
> 1. Los elementos de control en su forma práctica.
> 2. Interruptor, pulsadores NA/NC y el relé como pieza entre control y potencia.
>
> **Por qué importa:** distinguir el estado por defecto (NA/NC, bobina fría) del accionado es la clave para programar automatismos sin quemar nada.

---
## ⚖️ Comparación de los Tres Elementos Pasivos

> [!success]- 📊 Resistencia, Capacitor e Inductor
>
> | Característica | Resistencia (R) | Capacitor (C) | Inductor (L) |
> |:---|:---|:---|:---|
> | **Unidad** | Ohmio (Ω) | Faradio (F) | Henrio (H) |
> | **Almacena energía** | ❌ | ✅ Campo eléctrico | ✅ Campo magnético |
> | **Disipa energía** | ✅ Calor | ❌ | ❌ (ideal) |
> | **En DC estacionario** | Pasa corriente | Bloquea | Cortocircuito |
> | **En AC** | Igual para toda f | Impide baja f | Impide alta f |
> | **Relación V-I** | $V = IR$ | $I = C\frac{dV}{dt}$ | $V = L\frac{dI}{dt}$ |
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-09-graph.svg]]
>
> **Se lee así:** el flujo «Elemento AC»: la señal AC llega a una bifurcación — resistencia disipa $P = I^2R$, capacitor almacena campo eléctrico y lo libera, inductor almacena campo magnético y lo libera.
>
> **Por qué importa:** resume de un vistazo qué hace cada elemento con la energía en AC —la base de impedancia y de filtros.
> 

> [!note] 🖼️ Comparación de los Tres Elementos Pasivos
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 19 may 2026, 23_02_18.png]]
>
> **Pie de imagen:**
>
> 1. La versión visual de la tabla R vs C vs L.
> 2. Unidades, qué almacena cada uno y qué pasa en DC estacionario (bloqueo en C, corto en L).
>
> **Por qué importa:** memorizarla elimina el 80 % de las dudas al analizar filtros y temporizaciones.

---

## 📝 Ejercicios Propuestos

> [!question] 📋 Nivel 1 — Básico
>
> **1.** Un cable de cobre tiene $\rho=1.72\times10^{-8}\,\Omega\cdot\text{m}$, $l=100\,\text{m}$ y $A=2\times10^{-6}\,\text{m}^2$. Calcula su resistencia.
>
> **2.** ¿Qué potencia disipa una resistencia de $100\,\Omega$ cuando circulan $0.5\,\text{A}$?
>
> **3.** Clasifica el tipo de fuente dependiente asociada a: transistor BJT, MOSFET y amplificador operacional.
>

> [!success]- ✅ Respuestas — Nivel 1 — Básico
>
> **1.** $R = \rho l/A = 1.72\times10^{-8}\times100/(2\times10^{-6}) = 0.86\,\Omega$.
>
> **2.** $P = I^2R = 0.5^2\times100 = 25\,\text{W}$.
>
> **3.** BJT → CCCS ($I_C=\beta I_B$); MOSFET → VCCS ($I_D=g_mV_{GS}$); amplificador operacional → VCVS ($V_{out}=A_{ol}V_{diff}$).
>

> [!question] 📋 Nivel 2 — Intermedio
>
> **1.** Un capacitor de $4\,\mu\text{F}$ se carga a $50\,\text{V}$. Calcula la carga almacenada y la energía.
>
> **2.** Un inductor de $10\,\text{mH}$ ve variar su corriente a $20\,\text{A/s}$. ¿Qué voltaje induce?
>
> **3.** Explica por qué un capacitor bloquea la DC y un inductor se comporta como cortocircuito en DC.
>

> [!success]- ✅ Respuestas — Nivel 2 — Intermedio
>
> **1.** $Q = CV = 4\times10^{-6}\times50 = 200\,\mu\text{C}$; $E = \tfrac12 CV^2 = 0.5\times4\times10^{-6}\times2500 = 5\,\text{mJ}$.
>
> **2.** $V_L = L\,dI/dt = 10\times10^{-3}\times20 = 0.2\,\text{V}$.
>
> **3.** En DC las placas del capacitor se cargan por completo y no fluye corriente; en el inductor $dI/dt=0$, por lo que $V_L=0$ y actúa como un conductor.
>

> [!question] 📋 Nivel 3 — Avanzado
>
> **1.** Calcula la energía almacenada por un capacitor de $100\,\mu\text{F}$ cargado a $12\,\text{V}$.
>
> **2.** Una resistencia de $120\,\Omega$ soporta $24\,\text{V}$. Calcula la corriente y la potencia disipada.
>
> **3.** Una fuente dependiente entrega $3I_x$ y su salida está controlada por una corriente. ¿Qué tipo de fuente es y qué representa su ganancia?
>

> [!success]- ✅ Respuestas — Nivel 3 — Avanzado
>
> **1.** $E = \tfrac12 CV^2 = 0.5\times100\times10^{-6}\times12^2 = 7.2\,\text{mJ}$.
>
> **2.** $I = V/R = 24/120 = 0.2\,\text{A}$; $P = VI = 24\times0.2 = 4.8\,\text{W}$.
>
> **3.** Es una fuente CCCS (corriente controlada por corriente); la ganancia $\beta$ es adimensional (A/A).
>

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-03-10-mind.svg]]
>
> **Se lee así:** mapa mental «Elementos de un Circuito»: conductores (cobre/al/AWG/PCB), resistencias (fijas/variables/código/Joule), capacitores (cerámico/electrolítico, bloquea DC), inductores (núcleo aire/ferrita, bloquea AC).
>
> **Por qué importa:** es el índice visual para repasar toda la nota de un vistazo antes del examen.

---

## 📚 Referencias

> [!quote]- 📖 Fuentes consultadas
>
> [1] A. Hermosa Donante, *Electrónica Aplicada*, 1.ª ed. Mexico: Alfaomega Grupo Editor, 2013, pp. 30–75. ISBN-13: 9786077074045.
>
> [2] R. L. Boylestad, *Introductory Circuit Analysis*, 13th ed. Hoboken, NJ, USA: Pearson, 2016, pp. 56–130.
>
> [3] C. K. Alexander y M. N. O. Sadiku, *Fundamentals of Electric Circuits*, 6th ed. New York, USA: McGraw-Hill, 2016, pp. 71–140.
>
> [4] A. R. Hambley, *Electrical Engineering: Principles and Applications*, 7th ed. Hoboken, NJ, USA: Pearson, 2018, pp. 91–160.
>
> [5] T. L. Floyd, *Electronic Devices*, 10th ed. Hoboken, NJ, USA: Pearson, 2017, pp. 1–40.

---

## ✅ Metas de Aprendizaje
> [!note] Nivel Basico
>
> - [ ] Identifico los 5 elementos basicos (fuente, conductor, R, C, L) y su funcion.
> - [ ] Leo el codigo de colores de una resistencia y calculo su valor y tolerancia.
> - [ ] Distingo fuente independiente y dependiente (VCVS, CCVS, VCCS, CCCS).
>

> [!note] Nivel Intermedio
>
> - [ ] Calculo R = rho·l/A y explico el efecto del calibre AWG.
> - [ ] Diferencio capacitores (C=Q/V) e inductores (VL=L·dI/dt) en DC vs AC.
> - [ ] Explico el comportamiento de un rele y pulsador NA/NC.
>

> [!note] Nivel Avanzado
>
> - [ ] Selecciono tipo de capacitor/inductor segun aplicacion y frecuencia.
> - [ ] Modelo un BJT/FET/OpAmp como fuente dependiente (IC=beta·IB).
> - [ ] Comparo simbologia US vs EU y justifico el uso de ANSI.
>

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u1

> [!note] 🧠 Repasa con Spaced Repetition
>
> - ¿Cómo se calcula la resistencia de un conductor?::$R=\rho l/A$, con resistividad $\rho$, longitud $l$ y área $A$; se mide en ohmios ($\Omega$). <!--SR:!2027-02-15,1,250-->
> - ¿Qué energía almacena un capacitor y con qué fórmula?::Energía en campo eléctrico, $E=\tfrac12 CV^2$; su capacidad es $C=Q/V$ en faradios. <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se comporta un capacitor en DC y en AC?::En DC estacionario se carga y bloquea la corriente; en AC permite el paso mediante corriente de desplazamiento. <!--SR:!2027-02-15,1,250-->
> - ¿Qué ecuación relaciona voltaje y corriente en un inductor?::$V_L=L\,dI/dt$; almacena energía $E=\tfrac12 LI^2$ y en DC se comporta como cortocircuito. <!--SR:!2027-02-15,1,250-->
> - ¿Cuáles son los cuatro tipos de fuentes dependientes?::VCVS (tensión controlada por tensión, $\mu$), CCVS (tensión controlada por corriente, $r_m$), VCCS (corriente controlada por tensión, $g_m$) y CCCS (corriente controlada por corriente, $\beta$). <!--SR:!2027-02-15,1,250-->
> - ¿Qué diferencia hay entre un pulsador NA y uno NC?::El NA está abierto en reposo y cierra al pulsar; el NC está cerrado en reposo y abre al pulsar. <!--SR:!2027-02-15,1,250-->
> - ¿Qué distingue la simbología estadounidense de la europea en resistencias e inductores?::US usa zigzag para la resistencia; EU usa rectángulo. El inductor usa semicírculos o rectángulo según la norma. <!--SR:!2027-02-15,1,250-->

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - Previo: [[02 - Principios de Generacion de Energia Electrica|tipo:prerequisito|02 - Principios de Generacion de Energia Electrica]] — fuentes que alimentan estos elementos
> - Siguiente: [[04 - Circuitos en Serie Paralelo y Mixtos|tipo:ver_también|04 - Circuitos en Serie Paralelo y Mixtos]] — como se conectan R, C, L
> - Adelante: [[01 - Semiconductores y Bandas de Energía|tipo:ver_también|01 - Semiconductores y Bandas de Energía]] — de pasivos lineales a no lineales

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[04 - Circuitos en Serie Paralelo y Mixtos|tipo:ver_también|04 - Circuitos en Serie Paralelo y Mixtos]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #circuito #conductor #resistencia #capacitor #inductor #elementos #pasivos #EYAG1037 #FESD #ESPOL #unidad1
