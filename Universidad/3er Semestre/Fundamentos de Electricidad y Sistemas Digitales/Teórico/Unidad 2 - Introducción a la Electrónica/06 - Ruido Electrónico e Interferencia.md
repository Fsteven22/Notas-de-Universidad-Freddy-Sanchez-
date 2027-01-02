---
tags: [unidad2, electronica]
dg-publish: true
---
# 📡 Ruido Electrónico e Interferencia

## 🎯 Introducción

> [!info] 💡 ¿Por qué importa el ruido en un circuito?
> 
> Toda señal eléctrica real viaja acompañada de perturbaciones no deseadas que se suman a la información útil. A esa suma de perturbaciones se le llama **ruido electrónico** (cuando se origina dentro de los propios componentes) o **interferencia electromagnética — EMI** (cuando proviene de una fuente externa que se acopla al circuito).
> 
> Este tema conecta directamente con lo visto en [[04 - Circuitos de Filtrado y Fuentes Lineales]] (el rizado de una fuente lineal es, en el fondo, un tipo de ruido de baja frecuencia) y sirve de puente hacia las aplicaciones de amplificadores operacionales para minimización de ruido de la Unidad 3.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-06-01-graph.svg]]
> 
> **Se lee así:** el diagrama de flujo separa cualquier perturbación no deseada según su origen — interna al componente (ruido electrónico) o externa al circuito (interferencia EMI/RFI) — y muestra que ambos caminos desembocan en el mismo final: una señal degradada.
> 
> **Por qué importa:** es la clave de clasificación de todo el tema; identificar primero el origen ordena el diagnóstico y evita atacar el síntoma con la técnica de mitigación equivocada.

---

## 📐 Definiciones Formales: Ruido Electrónico e Interferencia

> [!note] 📐 Definiciones clave
>
> - **Ruido electrónico:** fluctuaciones aleatorias de origen interno generadas por los componentes; no puede eliminarse por completo, solo reducirse.
> - **Ruido térmico:** agitación de portadores en las resistencias; $V_n=\sqrt{4kTRB}$ con $k=1.38\times10^{-23}\,\text{J/K}$.
> - **Ruido shot:** aparece al cruzar portadores una unión PN; depende de la corriente continua que circula.
> - **Ruido flicker (1/f):** dominante a baja frecuencia y asociado a defectos superficiales de semiconductores.
> - **Interferencia electromagnética (EMI):** perturbación de origen externo; puede ser conducida, inductiva o radiada.
> - **SNR (relación señal-ruido):** cociente entre la potencia de señal y la de ruido; cuanto mayor, mejor calidad de medida.
> - **Ancho de banda ($B$):** rango de frecuencias del sistema; el ruido térmico crece con $\sqrt{B}$.
> - **Técnicas de mitigación:** filtros de desacople, ferrite beads, cable trenzado, blindaje, optoacopladores y diodos TVS/Zener.

---

## 🌡️ Ruido Electrónico (origen interno)

> [!note] 🌡️ Ruido térmico (Johnson-Nyquist)
> 
> Se genera por la agitación aleatoria de los electrones dentro de cualquier resistencia debido a la temperatura, incluso sin que circule corriente neta. Es inevitable mientras la temperatura sea mayor a 0 K.
> 
> $$V_n = \sqrt{4 \cdot k \cdot T \cdot R \cdot B}$$
> 
> Donde $k$ = constante de Boltzmann ($1.38\times10^{-23}$ J/K), $T$ = temperatura absoluta (K), $R$ = resistencia (Ω), $B$ = ancho de banda (Hz).
> 
> > [!note] 📌 Nota clave
> >
> > 📌 A mayor resistencia, mayor temperatura o mayor ancho de banda de trabajo, mayor ruido térmico — por eso los circuitos de bajo ruido buscan resistencias pequeñas y anchos de banda acotados al mínimo necesario.
>

> [!note] 🎯 Ruido de disparo (Shot noise)
> 
> Aparece en uniones semiconductoras (diodos, transistores) por la naturaleza discreta de los portadores de carga al cruzar una barrera de potencial (como la unión P-N vista en [[02 - El Diodo - Unión P-N]]). Es proporcional a la raíz de la corriente CD que atraviesa el dispositivo.
>

> [!note] 🔀 Ruido flicker (ruido 1/f)
> 
> Predomina a bajas frecuencias y es característico de los semiconductores; su densidad de potencia decrece aproximadamente de forma inversamente proporcional a la frecuencia. Es relevante en instrumentación de precisión donde se trabaja con señales de CD o muy baja frecuencia.
>

> [!success] 📊 Comparación de ruido interno
> 
> |Tipo|Origen|Depende de|Relevante en|
> |:---|:---|:---|:---|
> |**Térmico**|Agitación térmica en resistencias|$T$, $R$, $B$|Cualquier circuito con resistencias|
> |**Shot**|Cruce de portadores en uniones PN|Corriente CD|Diodos, transistores, uniones|
> |**Flicker (1/f)**|Defectos superficiales en semiconductores|Frecuencia (baja)|Instrumentación de precisión, CD|

---

## 🌐 Interferencia Electromagnética (origen externo)

> [!note] 🌐 Modos de acoplamiento de la interferencia
> 
> Una señal de ruido externa (motores, líneas de potencia, radiofrecuencia, conmutación digital) puede acoplarse al circuito de cuatro maneras:
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-06-02-graph.svg]]
> 
> |Modo|Mecanismo|Mitigación típica|
> |:---|:---|:---|
> |**Conducido**|Comparte cables de alimentación o tierra con la fuente de ruido|Filtros de línea, desacople|
> |**Capacitivo**|Acoplamiento por campo eléctrico entre conductores cercanos|Blindaje (shielding), separación física|
> |**Inductivo**|Acoplamiento por campo magnético (bucles de corriente)|Cables trenzados (twisted pair), minimizar área de lazo|
> |**Radiado**|Ondas EM que induce corriente en el circuito a distancia|Blindaje, filtros ferrite|

---

## 🛠️ Técnicas de Mitigación con Semiconductores y Componentes Pasivos

> [!note] 🛠️ Herramientas prácticas de reducción de ruido
> 
> |Técnica|Componente|Qué logra|
> |:---|:---|:---|
> |**Desacople (decoupling)**|Capacitor cerámico cerca de cada IC|Absorbe picos de corriente de conmutación antes de que se propaguen|
> |**Filtro de línea**|LPF pasivo (ver [[04 - Circuitos de Filtrado y Fuentes Lineales]])|Atenúa ruido de alta frecuencia conducido por la alimentación|
> |**Diodo Zener / TVS**|Diodo en polarización inversa|Recorta (clamping) picos de voltaje transitorios que superan un umbral|
> |**Optoacoplador**|LED + fototransistor|Aísla galvánicamente dos circuitos, evitando lazos de tierra comunes|
> |**Ferrite bead / bobina de choque**|Núcleo de ferrita en serie|Atenúa ruido de alta frecuencia sin afectar la CD|
> |**Blindaje (shielding)**|Malla o carcasa conductora conectada a tierra|Bloquea acoplamiento capacitivo e inductivo externo|
> |**Cable trenzado (twisted pair)**|Par de conductores entrelazados|Cancela el acoplamiento inductivo entre ambos conductores|
> 
> > [!note] 📌 Nota clave
> >
> > 📌 Muchas de estas técnicas ya las conoces de unidades anteriores: el diodo Zener regulador de [[05 - Reguladores en Fuentes Lineales]] y el filtro capacitivo de la fuente lineal cumplen, de hecho, una función de reducción de ruido además de su función original.
>

> [!note] 🔁 Adelanto: rechazo de modo común
> 
> Una de las técnicas más potentes contra el ruido —sobre todo el que se acopla igual a dos líneas de señal— es amplificar solo la **diferencia** entre dos entradas y rechazar lo que sea común a ambas (modo común). Esto se logra con un **amplificador diferencial** basado en amplificadores operacionales, tema que se profundiza en la Unidad 3 (Aplicaciones de los OPAMs — Minimización de ruido).

> [!note] 🖼️ Técnicas de Mitigación con Semiconductores y Componentes Pasivos
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 22 jul 2026, 13_11_08.png]]
> 
> **Pie de imagen:**
>
> 1. El póster cubre el tema completo.
> 2. Tipos de ruido interno y modos de acoplamiento EMI con sus fuentes típicas (fuentes conmutadas, motores, iluminación, descargas), efectos sobre la señal, y —su énfasis— ocho técnicas prácticas de mitigación con pasivos y semiconductores: filtrado de alimentación, desacoplo (bypass), filtros RC, supresión con TVS/Zener/MOV, diseño de PCB, blindaje, ferritas y chokes, y puesta a tierra en estrella.
> 
> **Por qué importa:** traduce el diagnóstico a decisiones de diseño concretas — qué capacitor, qué ferrita o qué supresión aplicar — en lugar de una lista suelta de nombres de técnicas.

---

## 📝 Ejercicios Propuestos

> [!example]- ✏️ Ejercicio — Ruido térmico de una resistencia
> 
> **Dato:** Una resistencia $R = 10\text{ k}\Omega$ trabaja a temperatura ambiente $T = 300\text{ K}$, en un circuito con ancho de banda $B = 20\text{ kHz}$.
> 
> |Paso|Acción|
> |:---|:---|
> |**1**|$V_n = \sqrt{4kTRB}$|
> |**2**|$V_n = \sqrt{4 \times 1.38\times10^{-23} \times 300 \times 10000 \times 20000}$|
> |**3**|$V_n \approx \sqrt{3.312\times10^{-12}} \approx 1.82\ \mu V$|
> |**4**|Este es el piso de ruido térmico mínimo que tendrá cualquier medición con esa resistencia y ese ancho de banda, independientemente de qué tan buenos sean los demás componentes.|

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
> 
> - [ ] Distingo ruido electrónico (interno) de interferencia electromagnética (externa).
> - [ ] Nombro los tres tipos principales de ruido interno: térmico, shot y flicker.
> - [ ] Identifico los cuatro modos de acoplamiento de interferencia: conducido, capacitivo, inductivo y radiado.
>

> [!note] 🎯 Nivel Intermedio
> 
> - [ ] Calculo el voltaje de ruido térmico dado $R$, $T$ y $B$.
> - [ ] Relaciono cada técnica de mitigación (desacople, blindaje, twisted pair, optoacoplador, TVS) con el tipo de acoplamiento que combate.
> - [ ] Explico por qué el filtro capacitivo y el regulador Zener, vistos antes, también actúan como mitigadores de ruido.
>

> [!note] 🎯 Nivel Avanzado
> 
> - [ ] Propongo una estrategia de mitigación completa para un circuito expuesto a varios tipos de interferencia simultáneamente.
> - [ ] Explico el concepto de rechazo de modo común como antesala al amplificador diferencial de la Unidad 3.

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u2

> [!note] 🧠 Repasa con Spaced Repetition
>
> - ¿Qué es el ruido electrónico?::Fluctuaciones aleatorias internas de un circuito, como el ruido térmico, shot o flicker. <!--SR:!2027-02-15,1,250-->
> - Escribe la fórmula del ruido térmico.::$V_n=\sqrt{4kTRB}$ con $k=1.38\times10^{-23}\,\text{J/K}$, $T$ en kelvin, $R$ en ohmios y $B$ en hercios. <!--SR:!2027-02-15,1,250-->
> - ¿De qué depende el ruido shot?::Del cruce de portadores por una unión PN y de la corriente continua que circula por ella. <!--SR:!2027-02-15,1,250-->
> - ¿Cuándo domina el ruido flicker o 1/f?::A bajas frecuencias, especialmente en instrumentación de precisión y circuitos de continua. <!--SR:!2027-02-15,1,250-->
> - ¿Qué tipos de acoplamiento tiene la interferencia electromagnética?::Conducido (por cables), inductivo (campo magnético) y radiado (ondas electromagnéticas). <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se mitiga el ruido inductivo en cables?::Con cable trenzado (twisted pair) y minimizando el área de los lazos de corriente. <!--SR:!2027-02-15,1,250-->
> - ¿Qué función cumple un optoacoplador?::Aísla galvánicamente dos circuitos mediante luz, cortando lazos de tierra y el ruido conducido. <!--SR:!2027-02-15,1,250-->

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-06-03-mind.svg]]
> 
> **Se lee así:** el mapa mental resume la nota en una raíz «Ruido e Interferencia»: los tres ruidos internos (térmico Johnson-Nyquist, shot, flicker 1/f), los cuatro modos de acoplamiento externo (conducida, capacitiva, inductiva, radiada), las seis técnicas de mitigación clave y el puente hacia el amplificador diferencial de la Unidad 3.
> 
> **Por qué importa:** es el índice visual para repasar antes del examen; el emparejamiento técnica ↔ tipo de acoplamiento es el núcleo de casi toda pregunta de mitigación.

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] A. Sedra y K. Smith, _Microelectronic Circuits_, 7th ed. New York, USA: Oxford University Press, 2015 — capítulos sobre ruido en dispositivos semiconductores.
> 
> [2] R. L. Boylestad y L. Nashelsky, _Electrónica: Teoría de Circuitos y Dispositivos Electrónicos_, 10th ed. México: Pearson, 2009.
> 
> [3] A. R. Hambley, _Electrical Engineering: Principles and Applications_, 7th ed. Hoboken, NJ, USA: Pearson, 2018 — sección de compatibilidad electromagnética y técnicas de blindaje.
>

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - [[04 - Circuitos de Filtrado y Fuentes Lineales|tipo:ver_también|04 - Circuitos de Filtrado y Fuentes Lineales]] — el filtro capacitivo y los conceptos de LPF/HPF ya vistos son la base de varias técnicas de mitigación de ruido.
> - [[05 - Reguladores en Fuentes Lineales|tipo:ver_también|05 - Reguladores en Fuentes Lineales]] — el diodo Zener regulador reaparece aquí como elemento de recorte de transitorios (TVS).
> - [[02 - El Diodo - Unión P-N|tipo:ver_también|02 - El Diodo - Unión P-N]] — el ruido de disparo (shot noise) se origina en la misma unión P-N estudiada ahí.
> - Siguiente tema (Unidad 3): Aplicaciones de los OPAMs para minimización de ruido — amplificador diferencial y rechazo de modo común.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[01 - CI no programables|tipo:ver_también|01 - CI no programables]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #ruidoElectronico #interferenciaEMI #fuentesLineales #EYAG1037 #FESD #ESPOL #unidad2
