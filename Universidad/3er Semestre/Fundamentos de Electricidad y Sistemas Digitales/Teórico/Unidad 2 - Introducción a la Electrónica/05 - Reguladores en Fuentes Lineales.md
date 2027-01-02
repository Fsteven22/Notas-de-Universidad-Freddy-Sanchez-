---
tags: [unidad2, electronica]
dg-publish: true
---
# 🛡️ Reguladores en Fuentes Lineales

## 🎯 Introducción

> [!info] 💡 ¿Por qué no basta el filtro capacitivo?
> 
> El [[04 - Circuitos de Filtrado y Fuentes Lineales|filtro capacitivo]] deja un voltaje CD con un rizado residual, y ese voltaje además **varía** si cambia la corriente que consume la carga o si fluctúa el voltaje de la red. El **regulador** es la cuarta y última etapa de la fuente lineal: fija la tensión de salida a un valor constante y seguro, sin importar esas variaciones de entrada o de carga.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-05-01-graph.svg]]
> 
> Pueden ser tan sencillos como un diodo Zener, o circuitos integrados dedicados — que son la solución más común en la práctica.

---

## 📐 Definiciones Formales: Reguladores de Tensión Lineales

> [!note] 📐 Definiciones clave
>
> - **Regulador lineal:** circuito serie que mantiene fija la tensión de salida disipando el exceso de potencia $(V_{in}-V_o)I_L$ como calor.
> - **Reguladores fijos 78xx/79xx:** entregan tensiones fijas positivas o negativas; por ejemplo, 7805 da $+5\,\text{V}$ y 7912 da $-12\,\text{V}$.
> - **Reguladores ajustables LM317/LM337:** mantienen una referencia de $1.25\,\text{V}$ entre salida y ajuste; un divisor $R_1,R_2$ fija la salida.
> - **Ecuación del LM317:** $V_O=1.25\cdot\left(1+\dfrac{R_2}{R_1}\right)$; $R_1$ suele ser $240\,\Omega$ y $R_2$ se elige para el voltaje deseado.
> - **Tensión de dropout:** diferencia mínima $V_{in}-V_o$ que necesita el regulador para mantener la regulación (típicamente $2$–$3\,\text{V}$).
> - **Disipación de potencia:** $P\approx(V_{in}-V_o)I_L$ más la pequeña corriente de tierra; si es alta necesita disipador térmico.
> - **Protecciones integradas:** limitación de corriente, apagado térmico y protección contra sobrecarga o área segura de operación.
> - **Rechazo de rizado:** capacidad del regulador para atenuar el rizado que llega del filtro, expresada en dB.

---

## 🔒 Reguladores en Serie Fijos (78xx / 79xx)

> [!note] 🔒 Familia 78xx / 79xx
> 
> Son circuitos integrados de 3 terminales (entrada, tierra, salida) que entregan un voltaje de salida **fijo** predefinido por el número de parte.
> 
> |Familia|Función|Rango típico|
> |:---|:---|:---|
> |**78AXX**|Tensiones positivas|3.3 V a 24 V / 0.1 A a 10 A|
> |**79XXX**|Tensiones negativas|Equivalente en negativo|
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-05-02-graph.svg]]
> 
> - Capacitor de entrada ($C_I$, típico 0.33 µF): estabiliza si el regulador queda alejado del filtro capacitivo principal.
>     
> - Capacitor de salida ($C_O$, típico 0.1 µF): mejora la respuesta transitoria.
>     
> 
> > [!note] 📌 Nota clave
> >
> > 📌 Los dos últimos dígitos del número de parte indican el voltaje de salida (p. ej. 7805 → 5 V, 7812 → 12 V).

---

## 🎚️ Reguladores en Serie Ajustables (LM317 / LM337 / LM137)

> [!note] 🎚️ LM317 (positivo) y LM337 / LM137 (negativo)
> 
> A diferencia de la familia 78xx/79xx, estos reguladores permiten **ajustar** el voltaje de salida mediante un divisor resistivo externo, en vez de tener un valor fijo de fábrica.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-05-03-graph.svg]]
> 
> $$V_O = 1.25 \cdot \left(1 + \frac{R_2}{R_1}\right)$$
> 
> Donde 1.25 V es el voltaje de referencia interno entre la salida y el pin Adjust. El LM317 regula tensiones positivas; el **LM337** y el **LM137** son sus equivalentes para tensiones negativas.
> 
> - $C_{in}$ (típico 0.1 µF) a la entrada.
> - $C_O$ (típico 1.0 µF) a la salida, para estabilidad.
> - $R_1$ suele fijarse en un valor pequeño (p. ej. 240 Ω) y $R_2$ es la resistencia (o potenciómetro) que define el voltaje deseado.
>

> [!success] 📊 Fijos vs. ajustables
> 
> |Característica|78xx/79xx (fijos)|LM317/LM337/LM137 (ajustables)|
> |:---|:---|:---|
> |**Voltaje de salida**|Predefinido por el número de parte|Configurable con R1 y R2|
> |**Componentes externos**|Mínimos (capacitores de desacople)|Divisor resistivo (R1, R2) + capacitores|
> |**Flexibilidad**|Baja (un valor por IC)|Alta (un solo IC sirve para varios voltajes)|
> |**Uso típico**|Voltajes estándar conocidos (5V, 12V, etc.)|Prototipos, fuentes de banco, voltajes no estándar|

> [!note] 🖼️ Reguladores en Serie Ajustables (LM317 / LM337 / LM137)
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 22 jul 2026, 12_37_04.png]]
> 
> **Pie de imagen:**
>
> 1. El póster compara los dos mundos de la nota.
> 2. Fijos de tres terminales (series 78XX positivos y 79XX negativos, pinout TO-220, condiciones de operación con $V_{in} \geq V_{out} + 2$ V) y ajustables tipo LM317 (circuito con $R_1 = 240\ \Omega$, fórmula $V_{out} = 1.25 \cdot (1 + R_2/R_1)$ y un ejemplo numérico de diseño, con LM337/LM350 como equivalentes).
> 
> **Por qué importa:** concentra la tabla comparativa y las condiciones de operación (diferencial mínimo, disipación $P_D = (V_{in} - V_{out}) \cdot I_{out}$) que exige cualquier diseño con reguladores; ignorarlas es el error típico del montaje real.

---

## 📝 Ejercicios Propuestos

> [!example]- ✏️ Ejercicio — Diseño con LM317
> 
> **Dato:** Se requiere un voltaje de salida $V_O = 9\text{ V}$ usando un LM317 con $R_1 = 240\ \Omega$. Calcular $R_2$.
> 
> |Paso|Acción|
> |:---|:---|
> |**1**|Partir de $V_O = 1.25\cdot(1 + R_2/R_1)$|
> |**2**|Despejar: $R_2 = R_1\left(\dfrac{V_O}{1.25} - 1\right)$|
> |**3**|$R_2 = 240\cdot\left(\dfrac{9}{1.25} - 1\right) = 240\times(7.2-1) = 240\times6.2 \approx 1488\ \Omega$|
> |**4**|En la práctica se usaría un potenciómetro cercano a 1.5 kΩ (o una combinación fija + trimmer) para ajuste fino.|

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
> 
> - [ ] Explico qué función cumple el regulador dentro de la fuente lineal.
> - [ ] Distingo un regulador fijo (78xx/79xx) de uno ajustable (LM317/LM337/LM137).
> - [ ] Identifico los terminales típicos de un regulador de 3 pines (entrada, tierra/ajuste, salida).
>

> [!note] 🎯 Nivel Intermedio
> 
> - [ ] Calculo $R_2$ dado $R_1$ y el $V_O$ deseado en un LM317 (o viceversa).
> - [ ] Explico para qué sirven los capacitores de entrada y salida en estos reguladores.
> - [ ] Sé cuándo usar 79xx/LM337/LM137 en vez de 78xx/LM317 (tensiones negativas).
>

> [!note] 🎯 Nivel Avanzado
> 
> - [ ] Comparo el criterio de selección entre un regulador fijo y uno ajustable para un diseño dado.
> - [ ] Relaciono esta etapa con las anteriores (transformador, rectificador, filtro) para diseñar una fuente lineal completa.

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u2

> [!note] 🧠 Repasa con Spaced Repetition
>
> - ¿Qué hace un regulador lineal?::Mantiene constante el voltaje de salida disipando el exceso $(V_{in}-V_o)I_L$ en forma de calor. <!--SR:!2027-02-15,1,250-->
> - ¿Qué significan las familias 78xx y 79xx?::Reguladores fijos: 78xx para tensiones positivas y 79xx para tensiones negativas. <!--SR:!2027-02-15,1,250-->
> - ¿Cuál es la ecuación del LM317?::$V_O=1.25(1+R_2/R_1)$; el integrado mantiene $1.25\,\text{V}$ entre salida y ajuste. <!--SR:!2027-02-15,1,250-->
> - ¿Cuál es un valor típico de $R_1$ en el LM317 y por qué?::$240\,\Omega$, porque garantiza la corriente mínima de carga que exige el regulador. <!--SR:!2027-02-15,1,250-->
> - ¿Qué es el dropout de un regulador lineal?::La diferencia mínima $V_{in}-V_o$ necesaria para que siga regulando ($\approx2$–$3\,\text{V}$ en reguladores clásicos). <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se calcula la potencia disipada por un regulador lineal?::$P\approx(V_{in}-V_o)I_L$; si supera la capacidad del encapsulado exige disipador. <!--SR:!2027-02-15,1,250-->
> - ¿Qué protecciones suele incluir un regulador lineal?::Limitación de corriente, apagado por sobretemperatura y protección de área segura. <!--SR:!2027-02-15,1,250-->

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-05-04-mind.svg]]
> 
> **Se lee así:** el mapa mental resume la nota en una raíz «Reguladores en Fuentes Lineales»: fijos (78AXX positivos, 79XXX negativos) y ajustables (LM317 positivo, LM337/LM137 negativo) con la fórmula de salida $V_O = 1.25 \cdot (1 + R_2/R_1)$, más los componentes externos que cada familia exige ($C_{in}$, $C_{out}$ y divisor $R_1$/$R_2$ en los ajustables).
> 
> **Por qué importa:** es el índice visual para repasar de un vistazo; fijo o ajustable, y dimensionar $R_2$, es la pregunta de diseño que más se repite en los ejercicios.

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] A. Sedra y K. Smith, _Microelectronic Circuits_, 7th ed. New York, USA: Oxford University Press, 2015, pp. 221–260.
> 
> [2] R. L. Boylestad y L. Nashelsky, _Electrónica: Teoría de Circuitos y Dispositivos Electrónicos_, 10th ed. México: Pearson, 2009, pp. 81–130.
> 
> [3] A. R. Hambley, _Electrical Engineering: Principles and Applications_, 7th ed. Hoboken, NJ, USA: Pearson, 2018, pp. 510–540.
>

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - [[04 - Circuitos de Filtrado y Fuentes Lineales|tipo:prerequisito|04 - Circuitos de Filtrado y Fuentes Lineales]] — etapas previas de la fuente lineal (transformador, rectificador, filtro capacitivo) que entregan el voltaje que este regulador estabiliza.
> - [[02 - El Diodo - Unión P-N|tipo:ver_también|02 - El Diodo - Unión P-N]] — el diodo Zener, mencionado como alternativa sencilla de regulación, es una aplicación de la unión PN en polarización inversa.
> - Previo: [[04 - Circuitos de Filtrado y Fuentes Lineales|tipo:prerequisito|04 - Circuitos de Filtrado y Fuentes Lineales]] — rizado que regula
> - Siguiente: [[06 - Ruido Electrónico e Interferencia|tipo:ver_también|06 - Ruido Electrónico e Interferencia]] — lo que filtra
> - Adelante: [[01 - CI no programables|tipo:ver_también|01 - CI no programables]] — el 7805 como CI

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[06 - Ruido Electrónico e Interferencia|tipo:ver_también|06 - Ruido Electrónico e Interferencia]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #reguladores #fuentesLineales #EYAG1037 #FESD #ESPOL #unidad2
