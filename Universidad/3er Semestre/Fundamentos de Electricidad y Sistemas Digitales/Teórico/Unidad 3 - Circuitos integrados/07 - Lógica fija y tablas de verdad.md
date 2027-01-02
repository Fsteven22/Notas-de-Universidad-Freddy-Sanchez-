---
tags: [unidad3, circuitos-integrados]
dg-publish: true
---
# 🔢 Circuitos Integrados de Lógica Fija y Tablas de Verdad

## 🎯 Introducción

> [!info] 💡 ¿Qué es la lógica fija?
> 
> Un **circuito integrado de lógica fija** implementa una función booleana predeterminada por su fabricación (por ejemplo, una compuerta AND o un decodificador), a diferencia de los dispositivos **programables** (como una FPGA), cuya función se define después de fabricados. Son la base de casi todo sistema digital: desde un simple circuito combinacional hasta la lógica de control de un procesador.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-07-01-graph.svg]]
> 
> **Se lee así:** El diagrama reduce la lógica fija a su esencia: entradas binarias (0 / 1) atraviesan una compuerta o CI de función predeterminada y producen una salida binaria. El bloque central es el chip: la función está fija en el silicio, no se configura después.
> 
> **Por qué importa:** Interiorizar este flujo entrada → función fija → salida evita confundir lógica fija con lógica programable: aquí nadie "graba" nada, la tabla de verdad viene de fábrica.

---

## 📐 Definiciones Formales: Lógica Combinacional y Familias Lógicas

> [!note] 📐 Definiciones clave
>
> - **Lógica combinacional:** circuito en el que la salida depende únicamente de las entradas actuales, sin memoria ni realimentación de estado.
> - **Compuertas lógicas básicas:** AND ($F=A\cdot B$), OR ($F=A+B$) y NOT ($F=\overline{A}$); de ellas derivan NAND, NOR, XOR y XNOR.
> - **Tabla de verdad:** tabla que enumera las $2^n$ combinaciones posibles de $n$ entradas y la salida correspondiente.
> - **Universalidad de NAND y NOR:** con solo compuertas NAND (o solo NOR) se puede implementar cualquier función lógica.
> - **Familias lógicas TTL y CMOS:** TTL usa transistores bipolares y alimentación fija de $5\,\text{V}$; CMOS usa MOSFET, $3$–$15\,\text{V}$ y consume mucho menos.
> - **Niveles lógicos y márgenes de ruido:** $V_{OH}$, $V_{OL}$, $V_{IH}$ y $V_{IL}$ definen los niveles válidos y la inmunidad al ruido entre familias.
> - **Circuitos integrados 74xx:** 7400 (4 NAND de 2 entradas), 7402 (4 NOR), 7404 (6 NOT), 7408 (4 AND), 7432 (4 OR) y 7486 (4 XOR).
> - **Leyes de De Morgan:** $\overline{A\cdot B}=\overline{A}+\overline{B}$ y $\overline{A+B}=\overline{A}\cdot\overline{B}$; permiten convertir entre AND/OR con inversores.

---

## 🔲 Compuertas Lógicas Básicas

> [!info] 🔲 Álgebra de Boole y compuertas
> 
> Cada compuerta implementa una operación booleana. Su comportamiento se describe completamente mediante una **tabla de verdad**, que enumera todas las combinaciones posibles de entrada y la salida correspondiente.
>

> [!note] 📋 Tabla de verdad — Compuertas de 2 entradas
> 
> |A|B|AND|OR|NAND|NOR|XOR|XNOR|
> |:---|:---|:---|:---|:---|:---|:---|:---|
> |0|0|0|0|1|1|0|1|
> |0|1|0|1|1|0|1|0|
> |1|0|0|1|1|0|1|0|
> |1|1|1|1|0|0|0|1|
> 
> - **AND** ($A \cdot B$): salida 1 solo si ambas entradas son 1.
> - **OR** ($A + B$): salida 1 si al menos una entrada es 1.
> - **NAND / NOR**: negación de AND / OR — son **funcionalmente completas** (cualquier función booleana puede construirse solo con NAND, o solo con NOR).
> - **XOR** ($A \oplus B$): salida 1 si las entradas son diferentes.
> - **XNOR**: negación de XOR — salida 1 si las entradas son iguales.
>

> [!note] 🚫 NOT (inversor)
> 
> Única compuerta de una sola entrada: invierte el valor lógico.
> 
> |A|NOT A|
> |:---|:---|
> |0|1|
> |1|0|

---

## ⚙️ Familias Lógicas: TTL vs. CMOS

> [!info] ⚙️ ¿Por qué existen distintas familias?
> 
> Las compuertas se fabrican con distintas tecnologías de transistores, lo que da lugar a **familias lógicas** con diferentes características eléctricas. Las dos más relevantes históricamente son **TTL** (transistores bipolares) y **CMOS** (transistores de efecto de campo).
>

> [!success] 📊 Comparación TTL vs. CMOS
> 
> |Característica|TTL (serie 74xx)|CMOS (serie 40xx / 74HCxx)|
> |:---|:---|:---|
> |**Tecnología**|Transistores bipolares (BJT)|Transistores MOSFET|
> |**Voltaje de alimentación**|5 V (fijo)|3 V a 15 V (flexible)|
> |**Consumo de potencia**|Mayor, incluso en reposo|Muy bajo en reposo|
> |**Velocidad de conmutación**|Alta|Variable según subfamilia|
> |**Inmunidad al ruido**|Moderada|Alta|
> |**Ejemplo de IC**|7400 (NAND), 7408 (AND)|4011 (NAND), 4081 (AND)|

---

## 🔧 Circuitos Integrados de Lógica Fija Comerciales

> [!note] 🔧 Familia 74xx — ejemplos típicos
> 
> |IC|Función|N.º de compuertas|
> |:---|:---|:---|
> |**7400**|4× NAND de 2 entradas|4|
> |**7402**|4× NOR de 2 entradas|4|
> |**7404**|6× NOT (inversor)|6|
> |**7408**|4× AND de 2 entradas|4|
> |**7432**|4× OR de 2 entradas|4|
> |**7486**|4× XOR de 2 entradas|4|
> 
> > [!note] 📌 Nota clave
> >
> > 📌 Estos encapsulados suelen venir en formato DIP de 14 pines, con pines de alimentación ($V_{CC}$, GND) compartidos entre todas las compuertas internas.
>

> [!note] 🧩 Funcionalidad completa con NAND/NOR
> 
> Cualquier función booleana puede implementarse usando **únicamente** compuertas NAND (o únicamente NOR), ya que a partir de ellas se pueden construir NOT, AND, OR y las demás:
> 
> - $NOT\ A = NAND(A, A)$
> - $AND(A,B) = NOT(NAND(A,B))$
> - $OR(A,B) = NAND(NOT\ A, NOT\ B)$
> 
> Esta propiedad es clave en el diseño e implementación económica de circuitos digitales, ya que reduce el número de tipos de CI distintos necesarios.

---

## 📝 Ejercicios Propuestos

> [!example]- ✏️ Ejercicio 1 — Tabla de verdad de una función compuesta
> 
> **Dato:** $S = (A \cdot B) + \overline{C}$, con $A, B, C$ como entradas.
> 
> |A|B|C|$A\cdot B$|$\overline{C}$|$S$|
> |:---|:---|:---|:---|:---|:---|
> |0|0|0|0|1|1|
> |0|0|1|0|0|0|
> |0|1|0|0|1|1|
> |0|1|1|0|0|0|
> |1|0|0|0|1|1|
> |1|0|1|0|0|0|
> |1|1|0|1|1|1|
> |1|1|1|1|0|1|
> 
> > [!note] 📌 Nota clave
> >
> > 📌 $S$ es 1 en 5 de las 8 combinaciones posibles — este tipo de tabla es el punto de partida para simplificar la función con Karnaugh o álgebra de Boole (ver [[../../Fundamentos de Electricidad y Sistemas Digitales|Fundamentos de Electricidad y Sistemas Digitales]]).
>

> [!example]- ✏️ Ejercicio 2 — Circuito construido solo con NAND
> 
> **Dato:** Implementar $S = A + B$ (OR) usando únicamente compuertas NAND.
> 
> |Paso|Acción|
> |:---|:---|
> |**1**|Invertir cada entrada con NAND en modo inversor: $\overline{A} = NAND(A,A)$, $\overline{B} = NAND(B,B)$|
> |**2**|Aplicar una tercera NAND a las entradas invertidas: $S = NAND(\overline{A}, \overline{B})$|
> |**3**|Verificación: $NAND(\overline{A},\overline{B}) = \overline{\overline{A}\cdot\overline{B}} = A + B$ (por la ley de De Morgan) ✅|

> [!note] 🖼️ Ejercicios Prácticos
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 18 ago 2026, 21_08_17.png]]
> 
> **Pie de imagen:**
>
> 1. La imagen trae dos recursos.
> 2. Arriba, los símbolos y tablas de verdad de las siete compuertas básicas (AND, OR, NOT, NAND, NOR, XOR, XNOR) con su convención de colores (1 en verde, 0 en gris); abajo, el circuito NAND-only del Ejercicio 2 que implementa $S = A + B$, con la propagación de valores para $A = 1$, $B = 0$ paso a paso hasta $S = 1$.
> 
> **Por qué importa:** Es la referencia visual para resolver los ejercicios sin memorizar: la tabla de la primera mitad sirve para verificar cualquier función compuesta, y la segunda muestra el patrón exacto (inversores + NAND final) para construir cualquier función solo con NAND.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
> 
> - [ ] Construyo la tabla de verdad de las compuertas básicas (AND, OR, NOT, NAND, NOR, XOR, XNOR).
> - [ ] Identifico la diferencia general entre lógica fija y lógica programable.
> - [ ] Reconozco algunos CI comerciales de la familia 74xx y su función.
>

> [!note] 🎯 Nivel Intermedio
> 
> - [ ] Construyo la tabla de verdad de una función booleana compuesta con varias entradas.
> - [ ] Comparo las familias TTL y CMOS en términos de voltaje, consumo y velocidad.
> - [ ] Explico por qué NAND y NOR son compuertas funcionalmente completas.
>

> [!note] 🎯 Nivel Avanzado
> 
> - [ ] Implemento una función booleana dada usando únicamente compuertas NAND (o NOR).
> - [ ] Selecciono la familia lógica adecuada (TTL vs. CMOS) según requerimientos de consumo, velocidad e inmunidad al ruido.
> - [ ] Relaciono una tabla de verdad con su posible simplificación algebraica como paso previo a Karnaugh (Unidad 4).

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u3

> [!note] 🧠 Repasa con Spaced Repetition
>
> - ¿Qué caracteriza a un circuito de lógica combinacional?::La salida depende solo de las entradas actuales; no tiene memoria ni estado almacenado. <!--SR:!2027-02-15,1,250-->
> - Escribe la operación de AND, OR y NOT.::AND: $F=A\cdot B$ (1 solo si ambas son 1); OR: $F=A+B$ (1 si al menos una es 1); NOT: $F=\overline A$. <!--SR:!2027-02-15,1,250-->
> - ¿Por qué se dice que NAND y NOR son universales?::Porque con cualquiera de ellas, repetida y combinada, se puede implementar cualquier función lógica. <!--SR:!2027-02-15,1,250-->
> - ¿Qué diferencia hay entre TTL y CMOS?::TTL usa BJT y alimentación fija de 5 V con mayor consumo; CMOS usa MOSFET, alimentación flexible de 3–15 V y consumo muy bajo. <!--SR:!2027-02-15,1,250-->
> - ¿Qué es una tabla de verdad?::La enumeración de las $2^n$ combinaciones de entrada de una función y su salida correspondiente. <!--SR:!2027-02-15,1,250-->
> - Escribe las leyes de De Morgan.::$\overline{A\cdot B}=\overline A+\overline B$ y $\overline{A+B}=\overline A\cdot\overline B$. <!--SR:!2027-02-15,1,250-->
> - ¿Qué compuertas integran el 7400 y el 7404?::El 7400 contiene 4 NAND de 2 entradas; el 7404 contiene 6 inversores NOT. <!--SR:!2027-02-15,1,250-->

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-07-02-mind.svg]]
> 
> **Se lee así:** El mapa mental resume la nota en cinco ramas: compuertas básicas (AND, OR, NOT, NAND, NOR, XOR, XNOR), familias lógicas (TTL serie 74xx, CMOS serie 40xx), CI comerciales (7400, 7404, 7408, 7432, 7486), la funcionalidad completa de NAND/NOR y el anticipo de la siguiente unidad (codificación, álgebra de Boole y minimización).
> 
> **Por qué importa:** Es el cierre de la unidad 3 y el puente a la 4: las ramas de compuertas y tablas de verdad son justo lo que la Unidad 4 usará para codificar y minimizar funciones lógicas.

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] M. M. Mano y M. D. Ciletti, _Digital Design_, 6th ed. Boston, USA: Pearson, 2018, pp. 45–90.
> 
> [2] R. L. Boylestad y L. Nashelsky, _Electrónica: Teoría de Circuitos y Dispositivos Electrónicos_, 10th ed. México: Pearson, 2009, pp. 800–830.
> 
> [3] Texas Instruments, _SN74HC00 Quad 2-Input NAND Gate Datasheet_, 2015.
>

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - [[06 - Aplicaciones de Integrados 555 - ADC - PWM|tipo:prerequisito|06 - Aplicaciones de Integrados 555 - ADC - PWM]] — tema previo de la unidad.
> - [[05 - Ejercicios Resueltos y de Oposición|tipo:ejercicio|05 - Ejercicios Resueltos y de Oposición]] y [[04 - Integrador, Derivador y Circuitos No Lineales|tipo:ejercicio|04 - Integrador, Derivador y Circuitos No Lineales]] — bloque de OPAMs que antecede al 555.
> - [[01 - CI no programables|tipo:ver_también|01 - CI no programables]] — fundamento de los CI de lógica fija.
> - Unidad 4 — Fundamentos de sistemas digitales: introduce codificación, álgebra de Bool y minimización de funciones lógicas a partir de estas mismas tablas de verdad.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[01 - Introducción a la Electrónica Digital|tipo:ver_también|01 - Introducción a la Electrónica Digital]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #circuitosIntegrados #logicaFija #tablasVerdad #TTL #CMOS #EYAG1037 #FESD #ESPOL #unidad3
