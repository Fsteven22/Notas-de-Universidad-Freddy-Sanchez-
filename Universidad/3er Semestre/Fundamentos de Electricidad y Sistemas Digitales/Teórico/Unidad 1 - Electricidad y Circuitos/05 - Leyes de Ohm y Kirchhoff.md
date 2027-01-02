---
dg-publish: true
tags: [EYAG1037, unidad1, electricidad]
---

# ⚡ Leyes de Ohm y Kirchhoff

## 🎯 Introducción

> [!info]- 💡 ¿Por qué son fundamentales estas leyes?
> 
> Las **leyes de Ohm y Kirchhoff** son los pilares del análisis de circuitos eléctricos. Con ellas es posible determinar voltajes, corrientes y potencias en cualquier circuito, desde el más simple hasta el más complejo.
> 
> - La **Ley de Ohm** describe la relación entre voltaje, corriente y resistencia en un elemento.
> - Las **Leyes de Kirchhoff** extienden ese análisis a circuitos completos, aplicando conservación de energía y carga eléctrica.
> 
> **Analogía del mundo real:**
> 
> - La Ley de Ohm es como la relación entre presión, caudal y fricción en una tubería: a mayor presión (voltaje) y menor fricción (resistencia), mayor caudal (corriente).
> - KCL es como un cruce de tuberías: el agua que entra debe ser igual al agua que sale.
> - KVL es como una ruta circular de montaña: si subes 1000 m, al volver al punto de inicio habrás bajado exactamente 1000 m.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-01-graph.svg]]
> 
> **Se lee así:** Diagrama de flujo que organiza la unidad en dos ramas a partir de "Análisis de Circuitos": la Ley de Ohm (relación V, I, R en un elemento individual) y las Leyes de Kirchhoff (KCL en nodos, con conservación de la carga; KVL en mallas, con conservación de la energía). Es el índice conceptual que la tabla de abajo detalla.
> 
> **Por qué importa:** Fija el reparto de responsabilidades entre las leyes: Ohm describe cada elemento y Kirchhoff describe el circuito completo. Evita esperar que KCL o KVL reemplacen a la Ley de Ohm, o viceversa.
> 
> |Ley|Postulado|Aplica a|
> |:---|:---|:---|
> |**Ley de Ohm**|$V = I \cdot R$|Un elemento individual|
> |**KCL**|$\sum I = 0$ en un nodo|Nodos del circuito|
> |**KVL**|$\sum V = 0$ en una malla|Mallas del circuito|

---

## 📐 Definiciones Formales: Ley de Ohm y Leyes de Kirchhoff

> [!note] 📐 Definiciones clave
>
> - **Ley de Ohm:** $V=IR$; relaciona voltaje, corriente y resistencia en un elemento lineal, con $V$ en voltios, $I$ en amperios y $R$ en ohmios.
> - **Elemento lineal vs. no lineal:** el lineal cumple $V=IR$ en todo su rango; el no lineal no lo cumple (diodos, transistores, termistores).
> - **Nodo y rama:** nodo es el punto de unión de dos o más elementos; rama es el camino conductor entre dos nodos.
> - **KCL (Ley de Corriente de Kirchhoff):** $\sum I=0$ en un nodo; la corriente que entra es igual a la que sale (conservación de la carga).
> - **KVL (Ley de Voltaje de Kirchhoff):** $\sum V=0$ alrededor de una malla; la suma algebraica de caídas y subidas de voltaje es cero.
> - **Malla y lazo:** el lazo es cualquier trayectoria cerrada; la malla es un lazo que no contiene otro lazo en su interior.
> - **Método matricial de mallas:** $[R][I]=[V]$; $R_{kk}$ es la suma positiva de resistencias propias y $R_{kj}$ la resistencia compartida con signo negativo.
> - **Método matricial de nodos:** $[G][V]=[I]$ con conductancias $G=1/R$; $G_{kk}$ es positivo y $G_{kj}$ negativo.
> - **Interconexión de fuentes:** fuentes de voltaje en serie se suman según su polaridad; fuentes de corriente en paralelo se suman según su sentido.

---

## 🔵 Ley de Ohm

> [!note]- 🔵 La relación fundamental entre V, I y R
> 
> La **Ley de Ohm** establece que el voltaje entre los terminales de un conductor es directamente proporcional a la corriente que circula por él, siendo la resistencia la constante de proporcionalidad.
> 
> Fue formulada por el físico alemán **Georg Simon Ohm** en 1827.
> 
> $$\boxed{V = I \cdot R}$$
> 
> Donde:
> 
> - $V$ = Diferencia de potencial o voltaje (Voltios, V)
> - $I$ = Corriente eléctrica (Amperios, A)
> - $R$ = Resistencia eléctrica (Ohmios, Ω)
> 
> ### 🔄 Formas derivadas
> 
> A partir de la expresión principal se obtienen las tres formas de uso:
> 
> $$I = \frac{V}{R} \qquad\qquad R = \frac{V}{I}$$
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-02-graph.svg]]
> 
> ### 📐 Relación gráfica: curva V-I
> 
> Para un resistor lineal (obedece la Ley de Ohm), la curva V en función de I es una **línea recta** que pasa por el origen. La pendiente de dicha recta es la resistencia $R$.
> 
> |Comportamiento|Descripción|
> |:---|:---|
> |**Elemento lineal**|Cumple $V = IR$ para todo rango de operación|
> |**Elemento no lineal**|No cumple $V = IR$ (diodos, transistores, termistores)|
> |**Pendiente mayor**|Mayor resistencia → línea más inclinada|
> 
> ### ⚙️ Condiciones de validez
> 
> > [!warning] ⚠️ Precaución
> >
> > ⚠️ La Ley de Ohm aplica únicamente bajo las siguientes condiciones:
> > 
> > - El material tiene **comportamiento lineal** (resistencia constante).
> > - La **temperatura es constante** (la resistividad varía con la temperatura).
> > - La frecuencia de la señal no altera significativamente las propiedades del material.
> 
> ### 🧮 Ejemplos resueltos
> 
> **Ejemplo 1 — Calcular corriente:**
> 
> > [!example] ✏️ Desarrollo
> >
> > Un resistor de $R = 470\ \Omega$ tiene una diferencia de potencial de $V = 9.4\text{ V}$.
> > 
> > $$I = \frac{V}{R} = \frac{9.4}{470} = 0.02\text{ A} = 20\text{ mA}$$
> 
> **Ejemplo 2 — Calcular resistencia:**
> 
> > [!example] ✏️ Desarrollo
> >
> > Por un conductor fluyen $I = 50\text{ mA}$ con una caída de $V = 2.5\text{ V}$.
> > 
> > $$R = \frac{V}{I} = \frac{2.5}{0.05} = 50\ \Omega$$
> 
> **Ejemplo 3 — Calcular voltaje:**
> 
> > [!example] ✏️ Desarrollo
> >
> > Una corriente de $I = 3\text{ A}$ circula por $R = 15\ \Omega$.
> > 
> > $$V = I \cdot R = 3 \times 15 = 45\text{ V}$$

> [!note] 🖼️ Ley de Ohm
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 19 may 2026, 23_07_06.png]]
> 
> **Pie de imagen:**
>
> 1. Infografía de la Ley de Ohm: el triángulo V–I–R (voltaje arriba, corriente y resistencia abajo) con la regla de "cubrir la variable que buscas", la fórmula principal $V = I \cdot R$, las unidades y las tres formas derivadas ($V = IR$, $I = V/R$, $R = V/I$).
> 2. Incluye un ejemplo práctico (12 V sobre 4 Ω → 3 A) y la idea clave de que, a mayor voltaje, mayor corriente; a mayor resistencia, menor corriente.
> 
> **Por qué importa:** Es el recurso para despejar cualquiera de las tres variables sin memorizar tres fórmulas separadas. Evita el error más común al principio: invertir la división al despejar I o R.

---

## 🟢 KCL — Ley de Corriente de Kirchhoff

> [!tip]- 🟢 Conservación de carga eléctrica en los nodos
> 
> La **Primera Ley de Kirchhoff (KCL)** se basa en el principio de conservación de la carga eléctrica: la carga no se crea ni se destruye en un nodo.
> 
> Fue enunciada por **Gustav Robert Kirchhoff** en 1845.
> 
> > [!quote] 💬 Cita
> >
> > _"La suma algebraica de todas las corrientes que confluyen en un nodo es igual a cero."_
> 
> $$\boxed{\sum_{k=1}^{n} I_k = 0}$$
> 
> **Convención de signos:**
> 
> |Dirección|Signo asignado|
> |:---|:---|
> |Corriente que **entra** al nodo|+ (positivo)|
> |Corriente que **sale** del nodo|− (negativo)|
> 
> > [!example] ✏️ Desarrollo
> >
> > También puede enunciarse como: $\sum I_{entrada} = \sum I_{salida}$
> 
> ### 📌 Identificación de nodos
> 
> Un **nodo** es cualquier punto de conexión entre dos o más elementos. Un **nodo principal** conecta tres o más elementos.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-03-graph.svg]]
> 
> **Se lee así:** Esquema mínimo de un nodo A con dos corrientes entrantes (I1, I2) y tres salientes (I3, I4, I5), dibujadas como flechas que llegan al mismo punto y que parten de él. Es la representación gráfica de la ecuación $I_1 + I_2 - I_3 - I_4 - I_5 = 0$ que se enuncia justo debajo.
> 
> **Por qué importa:** Ver las flechas entrantes y salientes deja claro qué signo lleva cada término. Evita equivocar el signo de una corriente al plantear KCL en un nodo con varias ramas.
> 
> > [!example] ✏️ Desarrollo
> >
> > KCL en el nodo A: $I_1 + I_2 - I_3 - I_4 - I_5 = 0$
> > 
> > Equivalentemente: $I_1 + I_2 = I_3 + I_4 + I_5$
> 
> ### 🧮 Ejemplo resuelto
> 
> > [!example] ✏️ Desarrollo
> >
> > En un nodo se conoce que $I_1 = 5\text{ A}$ (entra), $I_2 = 3\text{ A}$ (entra), $I_3 = 2\text{ A}$ (sale) e $I_4 =\ ?$ (sale).
> > 
> > Aplicando KCL: $$I_1 + I_2 - I_3 - I_4 = 0$$ $$5 + 3 - 2 - I_4 = 0$$ $$I_4 = 6\text{ A}$$
> > 
> > ✅ Verificación: $5 + 3 = 2 + 6 = 8\text{ A}$ ✓
> 
> ### 🔗 Aplicación en circuitos en paralelo
> 
> En una conexión en paralelo, KCL determina cómo se divide la corriente entre las ramas:
> 
> $$I_{total} = I_1 + I_2 + \cdots + I_n = V_s \left(\frac{1}{R_1} + \frac{1}{R_2} + \cdots + \frac{1}{R_n}\right)$$
> 
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 31 may 2026, 23_42_42.png]]
> 
> **Pie de imagen:**
>
> 1. Infografía de KCL: la plantea como conservación de la carga (la suma algebraica de corrientes en un nodo es cero; lo que entra debe salir), muestra un nodo con flechas entrantes y salientes y la equivalencia $\sum I_{entrantes} = \sum I_{salientes}$, y lista los pasos para aplicarla (identificar el nodo, asignar direcciones, entra + / sale −, escribir $\sum I = 0$ y resolver).
> 2. Trae ejemplos resueltos, incluido uno sobre un circuito paralelo (12 V, 2/3/6 Ω → 6/4/2 A; $I_T$ = 12 A).
> 
> **Por qué importa:** Reúne en un solo panel el concepto, la convención de signos y la verificación con un caso numérico. Evita el doble error de contar mal las ramas o de asignar el mismo signo a corrientes que entran y a corrientes que salen.

---

## 🟡 KVL — Ley de Voltaje de Kirchhoff

> [!tip]- 🟡 Conservación de energía en las mallas
> 
> La **Segunda Ley de Kirchhoff (KVL)** se fundamenta en la conservación de energía: la energía ganada al recorrer fuentes debe ser igual a la energía cedida en los elementos pasivos.
> 
> > [!quote] 💬 Cita
> >
> > _"La suma algebraica de todos los voltajes a lo largo de una malla cerrada es igual a cero."_
> 
> $$\boxed{\sum_{k=1}^{n} V_k = 0}$$
> 
> ### 📌 Definición de malla y lazo
> 
> |Término|Definición|
> |:---|:---|
> |**Lazo**|Cualquier trayectoria cerrada en el circuito|
> |**Malla**|Lazo que no contiene ningún otro lazo en su interior (lazo independiente)|
> 
> ### ⚖️ Convención de signos para KVL
> 
> Se elige un sentido de recorrido (horario o antihorario) y se asigna signo según:
> 
> |Elemento|Condición|Signo|
> |:---|:---|:---|
> |**Fuente de voltaje**|Se recorre de − a + (ganancia de energía)|+|
> |**Fuente de voltaje**|Se recorre de + a − (pérdida de energía)|−|
> |**Resistencia**|La corriente asumida va en el mismo sentido del recorrido|−|
> |**Resistencia**|La corriente asumida va en sentido contrario al recorrido|+|
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-04-graph.svg]]
> 
> **Se lee así:** Diagrama de una única malla recorrida en un mismo sentido: la fuente Vs (de − a +) y las resistencias R1, R2, R3 en serie, con las señales $+V_s$, $-V_{R1}$, $-V_{R2}$ y $-V_{R3}$ sobre cada tramo del recorrido, cerrando el lazo de vuelta a la fuente. Es el circuito que ilustra la ecuación $+V_s - V_{R1} - V_{R2} - V_{R3} = 0$ que aparece justo debajo.
> 
> **Por qué importa:** Muestra la convención de signos en contexto: fuente positiva cuando se recorre de − a + y caídas negativas en las resistencias recorridas en el sentido de la corriente. Evita el error de mezclar signos al plantear KVL en una malla.
> 
> > [!example] ✏️ Desarrollo
> >
> > KVL: $+V_s - V_{R1} - V_{R2} - V_{R3} = 0$
> > 
> > $V_s = V_{R1} + V_{R2} + V_{R3}$
> 
> ### 🧮 Ejemplo resuelto — una malla
> 
> > [!example] ✏️ Desarrollo
> >
> > Dado: $V_s = 18\text{ V}$, $R_1 = 2\ \Omega$, $R_2 = 4\ \Omega$, $R_3 = 3\ \Omega$ en serie. Encontrar $I$ y los voltajes.
> > 
> > Aplicando KVL (recorrido horario): $$+18 - 2I - 4I - 3I = 0$$ $$18 = 9I$$ $$I = 2\text{ A}$$
> > 
> > Voltajes: $$V_{R1} = 2 \times 2 = 4\text{ V}$$ $$V_{R2} = 2 \times 4 = 8\text{ V}$$ $$V_{R3} = 2 \times 3 = 6\text{ V}$$
> > 
> > ✅ Verificación KVL: $4 + 8 + 6 = 18\text{ V}$ ✓

> [!note] 🖼️ KVL — Ley de Voltaje de Kirchhoff
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 31 may 2026, 23_46_11.png]]
> 
> **Pie de imagen:**
>
> 1. Infografía de KVL: la enuncia como conservación de la energía (en un lazo cerrado la suma algebraica de voltajes es cero; las elevaciones igualan a las caídas), define las convenciones de signo para resistencias y fuentes según el sentido de recorrido, y lista los pasos para aplicarla (seleccionar la malla, elegir el sentido, asignar polaridades, sumar algebraicamente y escribir $\sum V = 0$).
> 2. Incluye ejemplos resueltos, uno de una sola malla (20 V, 2/3/5 Ω → I = 2 A) verificado como 4+6+10 = 20 V.
> 
> **Por qué importa:** Condensa el método completo junto con su verificación, de modo que KVL se pueda aplicar mecánicamente en cualquier malla. Evita olvidar el signo de una caída o invertir una fuente al recorrerla de + a −.

---

## 🔢 Análisis de Circuitos con Múltiples Mallas

> [!tip]- 🔢 Método de corrientes de malla
> 
> Para circuitos con múltiples mallas, se asigna una **corriente de malla** a cada malla independiente y se aplica KVL en cada una. Esto genera un sistema de ecuaciones que se resuelve simultáneamente.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-05-graph.svg]]
> 
> **Procedimiento:**
> 
> 1. Identificar las mallas independientes del circuito.
> 2. Asignar una corriente de malla ($I_1$, $I_2$, …) a cada malla, generalmente en sentido horario.
> 3. Aplicar KVL en cada malla, expresando los voltajes en términos de las corrientes de malla.
> 4. Resolver el sistema de ecuaciones resultante.
> 5. Si una corriente resulta negativa, su sentido real es el opuesto al asumido.
> 
> **Ejemplo resuelto — dos mallas:**
> 
> > [!example] ✏️ Desarrollo
> >
> > Dado: $V_{s1} = 12\text{ V}$, $V_{s2} = 6\text{ V}$, $R_1 = 2\ \Omega$, $R_2 = 4\ \Omega$ (compartida), $R_3 = 3\ \Omega$.
> > 
> > KVL Malla 1 (corriente $I_1$): $$+12 - 2I_1 - 4(I_1 - I_2) = 0 \implies 12 = 6I_1 - 4I_2 \quad (1)$$
> > 
> > KVL Malla 2 (corriente $I_2$): $$-6 - 3I_2 - 4(I_2 - I_1) = 0 \implies -6 = -4I_1 + 7I_2 \quad (2)$$
> > 
> > Resolviendo el sistema: $$I_1 = \frac{60}{26} \approx 2.31\text{ A} \qquad I_2 = \frac{12}{26} \approx 0.46\text{ A}$$

> [!note] 🖼️ Análisis de Circuitos con Múltiples Mallas
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 31 may 2026, 23_56_09.png]]
> 
> **Pie de imagen:**
>
> 1. Infografía del método de corrientes de malla con un ejemplo de tres mallas: define la malla independiente ($m = b - n + 1$), asigna corrientes de malla en sentido horario, aplica KVL a cada una expresando las ramas compartidas como diferencia ($I_{rama} = I_i - I_j$) y resuelve el sistema con su verificación ($I_1$ = 3.00 A, $I_2$ = 2.00 A, $I_3$ = 3.33 A).
> 2. La nota desarrolla el caso de dos mallas; la figura muestra el mismo procedimiento escalado a tres.
> 
> **Por qué importa:** Presenta el algoritmo completo (numerar mallas, plantear, resolver y convertir a corrientes de rama) con un caso más grande que el de la nota. Evita tratar las corrientes de las ramas compartidas como independientes, el error central de este método.

---

## 🧮 Forma Matricial — Método Directo por Inspección

> [!tip]- 🧮 Armar el sistema de ecuaciones directamente desde el circuito
> 
> El **método matricial por inspección** permite construir el sistema de ecuaciones de mallas o nodos **sin escribir KVL/KCL explícitamente** en cada paso. Es el enfoque más rápido en exámenes cuando el circuito tiene dos o más mallas/nodos.
> 
> ### 📐 Forma matricial para Mallas: $[R]\cdot[I] = [V]$
> 
> Dado un circuito de $n$ mallas, el sistema tiene la forma:
> 
> $$\begin{bmatrix} R_{11} & R_{12} & \cdots \ R_{21} & R_{22} & \cdots \ \vdots & & \ddots \end{bmatrix} \begin{bmatrix} I_1 \ I_2 \ \vdots \end{bmatrix} = \begin{bmatrix} V_1 \ V_2 \ \vdots \end{bmatrix}$$
> 
> **Reglas de llenado de $[R]$ — inspección directa:**
> 
> |Entrada|Regla|Signo|
> |:---|:---|:---|
> |**Término propio** $R_{kk}$|Suma de **todas** las resistencias en la malla $k$|**Positivo**|
> |**Término mutuo** $R_{kj}$|Resistencia(s) **compartida(s)** entre la malla $k$ y la malla $j$|**Negativo** (corrientes opuestas)|
> 
> **Reglas para el vector $[V]$ (lado derecho):**
> 
> - $V_k$ = suma algebraica de las fuentes de voltaje en la malla $k$.
> - Signo **positivo** si la fuente se recorre de $-$ a $+$ (sube voltaje); **negativo** si se recorre de $+$ a $-$.
> 
> **Ejemplo — dos mallas:**
> 
> > [!example] ✏️ Desarrollo
> >
> > Dado: $V_{s1} = 12\text{ V}$, $V_{s2} = 6\text{ V}$, $R_1 = 2\ \Omega$, $R_2 = 4\ \Omega$ (compartida), $R_3 = 3\ \Omega$.
> > 
> > Por inspección directa:
> > 
> > $$R_{11} = R_1 + R_2 = 2 + 4 = 6\ \Omega$$ $$R_{22} = R_2 + R_3 = 4 + 3 = 7\ \Omega$$ $$R_{12} = R_{21} = -R_2 = -4\ \Omega$$
> > 
> > Sistema matricial:
> > 
> > $$\begin{bmatrix} 6 & -4 \ -4 & 7 \end{bmatrix} \begin{bmatrix} I_1 \ I_2 \end{bmatrix} = \begin{bmatrix} 12 \ -6 \end{bmatrix}$$
> > 
> > Determinante: $\Delta = (6)(7) - (-4)(-4) = 42 - 16 = 26$
> > 
> > $$I_1 = \frac{(12)(7) - (-6)(-4)}{26} = \frac{84 - 24}{26} = \frac{60}{26} \approx 2.31\text{ A}$$ $$I_2 = \frac{(6)(-6) - (-4)(12)}{26} = \frac{-36 + 48}{26} = \frac{12}{26} \approx 0.46\text{ A}$$
> 
> ---
> 
> ### 📐 Forma matricial para Nodos: $[G]\cdot[V] = [I_f]$
> 
> Dado un circuito de $n$ nodos principales (sin contar el nodo de referencia), el sistema tiene la forma:
> 
> $$\begin{bmatrix} G_{11} & G_{12} & \cdots \ G_{21} & G_{22} & \cdots \ \vdots & & \ddots \end{bmatrix} \begin{bmatrix} V_1 \ V_2 \ \vdots \end{bmatrix} = \begin{bmatrix} I_{f1} \ I_{f2} \ \vdots \end{bmatrix}$$
> 
> Donde $G = 1/R$ es la **conductancia** (Siemens, S).
> 
> **Reglas de llenado de $[G]$ — inspección directa:**
> 
> |Entrada|Regla|Signo|
> |:---|:---|:---|
> |**Término propio** $G_{kk}$|Suma de **todas** las conductancias conectadas al nodo $k$|**Positivo**|
> |**Término mutuo** $G_{kj}$|Conductancia(s) **compartida(s)** entre el nodo $k$ y el nodo $j$|**Negativo**|
> 
> **Reglas para el vector $[I_f]$ (lado derecho):**
> 
> - $I_{fk}$ = suma algebraica de las fuentes de corriente que **entran** al nodo $k$.
> - Signo **positivo** si la fuente entra al nodo; **negativo** si sale.
> 
> **Ejemplo — dos nodos:**
> 
> > [!example] ✏️ Desarrollo
> >
> > Dado: $I_{s1} = 3\text{ A}$ (entra al nodo 1), $I_{s2} = 1\text{ A}$ (entra al nodo 2), $R_1 = 2\ \Omega$, $R_2 = 4\ \Omega$, $R_3 = 8\ \Omega$ (entre nodo 1 y nodo 2).
> > 
> > Conductancias: $G_1 = 0.5\text{ S}$, $G_2 = 0.25\text{ S}$, $G_3 = 0.125\text{ S}$
> > 
> > Por inspección directa:
> > 
> > $$G_{11} = G_1 + G_3 = 0.5 + 0.125 = 0.625\text{ S}$$ $$G_{22} = G_2 + G_3 = 0.25 + 0.125 = 0.375\text{ S}$$ $$G_{12} = G_{21} = -G_3 = -0.125\text{ S}$$
> > 
> > Sistema matricial:
> > 
> > $$\begin{bmatrix} 0.625 & -0.125 \ -0.125 & 0.375 \end{bmatrix} \begin{bmatrix} V_1 \ V_2 \end{bmatrix} = \begin{bmatrix} 3 \ 1 \end{bmatrix}$$
> 
> ### ⚡ Ventaja en exámenes
> 
> > [!example] ✏️ Desarrollo
> >
> > Una vez memorizado el patrón, construir la matriz toma **menos de un minuto** por circuito. No se necesita recorrer mallas ni escribir KVL/KCL paso a paso — el sistema completo surge directamente de la topología del circuito.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-06-graph.svg]]
> 
> **Se lee así:** Diagrama de flujo del armado de la matriz por inspección: identificar mallas o nodos → llenar la diagonal con los términos propios (suma de las resistencias o conductancias asociadas, signo positivo) → llenar fuera de la diagonal con los términos mutuos (resistencia o conductancia compartida, signo negativo) → llenar el vector de fuentes con el signo según el sentido → resolver por regla de Cramer o sustitución.
> 
> **Por qué importa:** Convierte las reglas de llenado de la sección en una secuencia de cuatro pasos mecánica. Evita los dos errores típicos: olvidar el signo negativo de los términos mutuos y equivocar el signo del vector de fuentes.

---

## 🔵 Análisis de Nodos (Método de Tensiones de Nodo)

> [!note]- 🔵 Método de tensiones de nodo
> 
> El **método de tensiones de nodo** aplica KCL en cada nodo principal para obtener un sistema de ecuaciones. Es complementario al método de mallas.
> 
> **Procedimiento:**
> 
> 1. Seleccionar un nodo de **referencia** (tierra, $V = 0$).
> 2. Asignar una tensión de nodo ($V_1$, $V_2$, …) a cada nodo principal restante.
> 3. Aplicar KCL en cada nodo, expresando las corrientes en función de las tensiones nodales.
> 4. Resolver el sistema de ecuaciones resultante.
> 
> **Expresión de corrientes usando Ley de Ohm:**
> 
> La corriente que fluye del nodo $A$ al nodo $B$ a través de $R$ es:
> 
> $$I_{A \to B} = \frac{V_A - V_B}{R}$$
> 
> **Ejemplo resuelto:**
> 
> > [!example] ✏️ Desarrollo
> >
> > Dado: $I_s = 4\text{ A}$ (fuente de corriente), $R_1 = 6\ \Omega$, $R_2 = 3\ \Omega$. Nodo de referencia: tierra. Encontrar $V_1$.
> > 
> > KCL en el nodo $V_1$: $$I_s = \frac{V_1}{R_1} + \frac{V_1}{R_2}$$ $$4 = \frac{V_1}{6} + \frac{V_1}{3} = \frac{V_1}{6} + \frac{2V_1}{6} = \frac{3V_1}{6} = \frac{V_1}{2}$$ $$V_1 = 8\text{ V}$$
> > 
> > ✅ Verificación: $\dfrac{8}{6} + \dfrac{8}{3} = 1.33 + 2.67 = 4\text{ A}$ ✓

---

## 🔋 Interconexión de Fuentes

> [!note]- 🔋 Reglas para fuentes en serie y en paralelo
> 
> Antes de aplicar KVL o KCL a un circuito, es frecuente simplificar grupos de fuentes del mismo tipo. Las reglas son directas y permiten reducir el circuito antes de plantear el sistema de ecuaciones.
> 
> ### ⚡ Fuentes de voltaje en serie
> 
> Cuando varias fuentes de voltaje están conectadas en **serie**, se combinan algebraicamente en una sola fuente equivalente:
> 
> $$V_{eq} = V_1 + V_2 + \cdots + V_n$$
> 
> El signo de cada término depende de la **orientación** de la fuente respecto al sentido de recorrido:
> 
> |Orientación|Contribución|
> |:---|:---|
> |Polo $+$ apunta hacia adelante en el recorrido|$+V_k$|
> |Polo $+$ apunta en contra del recorrido|$-V_k$|
> 
> **Criterio de evaluación analítica:**
> 
> > [!example] ✏️ Desarrollo
> >
> > Dadas fuentes $V_1$, $V_2$, $V_3$ en serie, se evalúa la suma algebraica $V_3 + V_1 - V_2$:
> > 
> > - Si el resultado es **positivo** → la fuente equivalente tiene ese voltaje en el sentido asumido.
> > - Si el resultado es **negativo** → la fuente equivalente actúa en sentido contrario.
> > - Si el resultado es **cero** → las fuentes se cancelan completamente (cortocircuito equivalente).
> 
> **Ejemplo:**
> 
> > [!example] ✏️ Desarrollo
> >
> > $V_1 = 10\text{ V}$, $V_2 = 4\text{ V}$ (opuesta), $V_3 = 6\text{ V}$. $$V_{eq} = V_3 + V_1 - V_2 = 6 + 10 - 4 = +12\text{ V}$$ El circuito se reduce a una sola fuente de $12\text{ V}$.
> 
> > [!warning] ⚠️ Precaución
> >
> > ⚠️ Dos fuentes de voltaje **no pueden conectarse en paralelo** a menos que tengan exactamente el mismo voltaje; de lo contrario, violan KVL (se produciría corriente infinita).
> 
> ---
> 
> ### ⚡ Fuentes de corriente en paralelo
> 
> Cuando varias fuentes de corriente están conectadas en **paralelo**, se combinan algebraicamente en una sola fuente equivalente:
> 
> $$I_{eq} = I_1 + I_2 + \cdots + I_n$$
> 
> El signo de cada término depende de la **dirección** de la flecha de la fuente respecto a un nodo de referencia:
> 
> |Dirección|Contribución|
> |:---|:---|
> |Corriente que **entra** al nodo de referencia|$+I_k$|
> |Corriente que **sale** del nodo de referencia|$-I_k$|
> 
> **Ejemplo:**
> 
> > [!example] ✏️ Desarrollo
> >
> > $I_1 = 6\text{ A}$ (entra), $I_2 = 2\text{ A}$ (sale), $I_3 = 4\text{ A}$ (entra). $$I_{eq} = I_1 - I_2 + I_3 = 6 - 2 + 4 = +8\text{ A}$$ El circuito se reduce a una sola fuente de $8\text{ A}$ entrando al nodo.
> 
> > [!warning] ⚠️ Precaución
> >
> > ⚠️ Dos fuentes de corriente **no pueden conectarse en serie** a menos que entreguen exactamente la misma corriente; de lo contrario, violan KCL.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-07-graph.svg]]
> 
> **Se lee así:** Diagrama con dos entradas y una salida común: "Fuentes en SERIE → sumar voltajes ($V_{eq} = \sum V_k$)" y "Fuentes en PARALELO → sumar corrientes ($I_{eq} = \sum I_k$)" convergen en "Fuente equivalente única". Es el resumen gráfico de las dos reglas de la sección, válidas sumando algebraicamente según la orientación o el sentido de cada fuente.
> 
> **Por qué importa:** Deja claras las dos únicas combinaciones válidas antes de simplificar un circuito con varias fuentes. Evita conectar fuentes de voltaje en paralelo o fuentes de corriente en serie con valores distintos, lo que viola KVL o KCL.

---

## ⚖️ Comparación de Métodos de Análisis

> [!success]- 📊 ¿Cuándo usar cada método?
> 
> |Método|Base|Incógnitas|Ideal cuando…|
> |:---|:---|:---|:---|
> |**Ley de Ohm directa**|$V = IR$|$V$, $I$ o $R$|Circuito con un solo elemento o rama|
> |**Mallas (KVL)**|$\sum V = 0$|Corrientes de malla|Hay pocas mallas y muchos nodos|
> |**Nodos (KCL)**|$\sum I = 0$|Tensiones de nodo|Hay pocos nodos y muchas mallas|
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-08-graph.svg]]
> 
> > [!tip] 💡 Clave
> >
> > 💡 Ambos métodos producen el mismo resultado. La elección depende de la estructura del circuito y la cantidad de incógnitas que genera cada enfoque.

---

## 🔗 Integración: Ohm + Kirchhoff

> [!success]- 🔗 Usando las tres leyes en conjunto
> 
> En la práctica, las tres leyes se aplican de manera conjunta e iterativa para resolver cualquier circuito:
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-09-graph.svg]]
> 
> **Resumen de fórmulas esenciales:**
> 
> |Cantidad|Fórmula|Unidad|
> |:---|:---|:---|
> |Voltaje|$V = I \cdot R$|Voltio (V)|
> |Corriente|$I = V / R$|Amperio (A)|
> |Resistencia|$R = V / I$|Ohmio (Ω)|
> |KCL|$\sum I_{entrada} = \sum I_{salida}$|Amperio (A)|
> |KVL|$\sum V_{fuentes} = \sum V_{caídas}$|Voltio (V)|
> |Potencia|$P = V \cdot I = I^2 R = V^2/R$|Vatio (W)|
> |Energía|$W = P \cdot t$|Julio (J)|

---

## 📝 Ejercicios Propuestos

> [!question] 📋 Nivel 1 — Básico
>
> **1.** Una resistencia de $15\,\Omega$ lleva una corriente de $2\,\text{A}$. ¿Qué voltaje tiene?
>
> **2.** A un nodo entran $5\,\text{A}$ y $2\,\text{A}$, y sale una sola rama. ¿Cuánto sale por ella?
>
> **3.** En una malla hay una fuente de $12\,\text{V}$ y caídas de $4\,\text{V}$ y $3\,\text{V}$. ¿Cuánto cae en la resistencia restante?
>

> [!success]- ✅ Respuestas · Nivel 1 — Básico
>
> **1.** $V = IR = 2\times15 = 30\,\text{V}$.
>
> **2.** Por KCL: $I_{salida} = 5 + 2 = 7\,\text{A}$.
>
> **3.** Por KVL: $V_R = 12 - 4 - 3 = 5\,\text{V}$.
>

> [!question] 📋 Nivel 2 — Intermedio
>
> **1.** Tres resistencias de $10$, $20$ y $30\,\Omega$ en serie se conectan a $120\,\text{V}$. Calcula la corriente y las caídas.
>
> **2.** Resistencias de $6\,\Omega$ y $3\,\Omega$ en paralelo reciben $12\,\text{V}$. Calcula $R_{eq}$ y las corrientes.
>
> **3.** Una malla tiene fuentes de $24\,\text{V}$ y $8\,\text{V}$ opuestas, con resistencias de $4\,\Omega$ y $6\,\Omega$ en serie. Calcula la corriente.
>

> [!success]- ✅ Respuestas · Nivel 2 — Intermedio
>
> **1.** $R_{eq}=10+20+30=60\,\Omega$; $I=120/60=2\,\text{A}$; caídas: $20\,\text{V}$, $40\,\text{V}$ y $60\,\text{V}$.
>
> **2.** $R_{eq}=6\parallel3=2\,\Omega$; $I_{total}=12/2=6\,\text{A}$; $I_6=12/6=2\,\text{A}$ y $I_3=12/3=4\,\text{A}$.
>
> **3.** $V_{neta}=24-8=16\,\text{V}$; $I=16/(4+6)=1.6\,\text{A}$.
>

> [!question] 📋 Nivel 3 — Avanzado
>
> **1.** Resuelve el sistema de mallas $\begin{bmatrix}10 & -6\\-6 & 8\end{bmatrix}\begin{bmatrix}I_1\\I_2\end{bmatrix}=\begin{bmatrix}20\\0\end{bmatrix}$.
>
> **2.** Un nodo recibe $5\,\text{A}$ de una fuente y tiene resistencias de $2\,\Omega$ y $3\,\Omega$ a tierra. Halla el voltaje del nodo.
>
> **3.** Verifica el balance de potencia del ejercicio anterior.
>

> [!success]- ✅ Respuestas · Nivel 3 — Avanzado
>
> **1.** Determinante $= 80-36 = 44$; $I_1 = 160/44 \approx 3.64\,\text{A}$ e $I_2 = 120/44 \approx 2.73\,\text{A}$.
>
> **2.** KCL: $5 = V/2 + V/3 = V(5/6)$; $V = 6\,\text{V}$.
>
> **3.** La fuente entrega $5\times6=30\,\text{W}$; $R_2$ disipa $(6/2)^2\times2=18\,\text{W}$ y $R_3$ disipa $(6/3)^2\times3=12\,\text{W}$; total $30\,\text{W}$, el balance cierra.
>

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u1-05-10-mind.svg]]
> 
> **Se lee así:** Mapa mental con raíz "Ohm y Kirchhoff" y seis ramas: Ley de Ohm ($V = IR$, elemento lineal, tres formas, curva V–I), KCL (nodos, $\sum I = 0$, conservación de la carga, paralelo), KVL (mallas, $\sum V = 0$, conservación de la energía, serie), Métodos de análisis (corrientes de malla, tensiones de nodo, sistema de ecuaciones), Forma Matricial ($[R]\cdot[I] = [V]$, $[G]\cdot[V] = [I]$, propio positivo, mutuo negativo) e Interconexión de Fuentes (voltaje en serie y corriente en paralelo se suman algebraicamente, con sus restricciones).
> 
> **Por qué importa:** Es el mapa de repaso de toda la unidad: cubre las tres leyes, los dos métodos y la simplificación de fuentes. Evita confundir qué ley o qué método conviene según la estructura del circuito.

---

## 📚 Referencias

> [!quote]- 📖 Fuentes consultadas
> 
> [1] C. K. Alexander y M. N. O. Sadiku, _Fundamentals of Electric Circuits_, 6th ed. New York, USA: McGraw-Hill, 2016, pp. 29–100.
> 
> [2] R. L. Boylestad, _Introductory Circuit Analysis_, 13th ed. Hoboken, NJ, USA: Pearson, 2016, pp. 56–180.
> 
> [3] A. R. Hambley, _Electrical Engineering: Principles and Applications_, 7th ed. Hoboken, NJ, USA: Pearson, 2018, pp. 33–90.
> 
> [4] J. W. Nilsson y S. A. Riedel, _Electric Circuits_, 11th ed. Hoboken, NJ, USA: Pearson, 2019, pp. 22–110.
> 
> [5] A. Hermosa Donante, _Electrónica Aplicada_, 1.ª ed. Mexico: Alfaomega Grupo Editor, 2013, pp. 30–75. ISBN-13: 9786077074045.

---

## ✅ Metas de Aprendizaje
> [!note] Nivel Basico
>
> - [ ] Escribo V=IR y sus formas I=V/R, R=V/I y distingo elemento lineal vs no lineal.
> - [ ] Enuncio KCL sum Ik=0 y KVL sum Vk=0 con su convencion de signos.
> - [ ] Identifico nodos, mallas y lazos en un circuito.
>

> [!note] Nivel Intermedio
>
> - [ ] Resuelvo circuito de 2 mallas con KVL y 2 nodos con KCL paso a paso.
> - [ ] Aplico forma matricial R·I=V y G·V=If.
> - [ ] Combino fuentes de voltaje en serie y de corriente en paralelo.
>

> [!note] Nivel Avanzado
>
> - [ ] Elijo entre mallas vs nodos segun incognitas y resuelvo por inspeccion.
> - [ ] Interpreto curva V-I y determino R por pendiente.
> - [ ] Integro Ohm+KCL+KVL para hallar corrientes y voltajes completos.
>

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u1

> [!note] 🧠 Repasa con Spaced Repetition
>
> - Enuncia la Ley de Ohm y sus unidades.::$V=IR$; $V$ en voltios, $I$ en amperios y $R$ en ohmios. <!--SR:!2027-02-15,1,250-->
> - ¿Qué dice la KCL?::La suma algebraica de corrientes en un nodo es cero: $\sum I=0$; lo que entra es igual a lo que sale. <!--SR:!2027-02-15,1,250-->
> - ¿Qué dice la KVL?::La suma algebraica de voltajes alrededor de una malla cerrada es cero: $\sum V=0$. <!--SR:!2027-02-15,1,250-->
> - ¿Qué es una malla en análisis de circuitos?::Un lazo cerrado que no contiene ningún otro lazo en su interior (lazo independiente). <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se llena la matriz de mallas?::$R_{kk}$ positivo con todas las resistencias de la malla $k$; $R_{kj}$ negativo con la resistencia compartida entre las mallas $k$ y $j$. <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se llena la matriz de nodos?::Con conductancias $G=1/R$: $G_{kk}$ positivo con las conductancias del nodo $k$; $G_{kj}$ negativo con la conductancia compartida entre nodos. <!--SR:!2027-02-15,1,250-->
> - Escribe las fórmulas de potencia y energía eléctrica.::$P=VI=I^2R=V^2/R$; $W=P\cdot t$ en julios. <!--SR:!2027-02-15,1,250-->

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - Previo: [[04 - Circuitos en Serie Paralelo y Mixtos|tipo:prerequisito|04 - Circuitos en Serie Paralelo y Mixtos]] — donde aplicas KVL/KCL
> - Siguiente: [[06 - Teoremas de Analisis de Circuitos|tipo:ver_también|06 - Teoremas de Analisis de Circuitos]] — atajos que derivan de estas leyes
> - Adelante: [[03 - Transistor BJT|tipo:ver_también|03 - Transistor BJT]] — donde estas leyes se usan en polarizacion

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[06 - Teoremas de Analisis de Circuitos|tipo:ver_también|06 - Teoremas de Analisis de Circuitos]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #ohm #kirchhoff #KCL #KVL #nodos #mallas #análisis #corriente #voltaje #resistencia #matrices #conductancia #fuentes #EYAG1037 #FESD #ESPOL #unidad1
