---
dg-publish: true
tags: [recurrencia, relacionesderecurrencia, fibonacci, interescompuesto, torredehanoi, metodoiterativo, MATG1051, unidad4, ESPOL]
---
# 🔁 Relaciones de Recurrencia

## 🎯 Introducción

> [!info] 💡 ¿Por qué son útiles las relaciones de recurrencia?
> 
> Una **[[02 - Relaciones|relación]] de recurrencia** describe una [[04 - Sucesiones y Cadenas|sucesión]] definiendo cada término en [[01 - Funciones|función]] de los términos anteriores. En vez de dar una fórmula directa, se da una "receta" que construye el término $n$ a partir de sus predecesores.
> 
> - Permiten **modelar procesos que evolucionan paso a paso**: interés compuesto, poblaciones, algoritmos recursivos.
> - Son la base matemática detrás del [[04 - Análisis de Algoritmos I - Fundamentos y Funciones Matemáticas|análisis de algoritmos]] recursivos.
> - Toda relación de recurrencia necesita **condiciones iniciales** para quedar completamente determinada.
> 
> **Analogía del mundo real:**
> 
> Una relación de recurrencia es como una receta de cocina que dice "para preparar la porción $n$, toma la porción $n-1$ y agrégale un ingrediente". Sin saber cómo se ve la primera porción (condición inicial), no puedes reconstruir ninguna de las siguientes.
> 
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u4-02-01-graph.svg]]
> 
> |Tema|Idea central|
> |:---|:---|
> |**Definición**|$a_n$ se expresa en función de términos anteriores, más condiciones iniciales|
> |**Fibonacci**|$f_n = f_{n-1} + f_{n-2}$, con $f_0=0,\ f_1=1$|
> |**Interés compuesto**|$A_n = (1{,}12)A_{n-1}$|
> |**Método iterativo**|Sustituir repetidamente hasta detectar el patrón y generalizar|
> |**Torre de Hanoi**|$c_n = 2c_{n-1}+1 \implies c_n = 2^n - 1$|

---

## 🔵 Concepto y Condiciones Iniciales

> [!note] 🔵 Definición — Ecuación de recurrencia
> 
> $$a_n = f(a_{n-1}, a_{n-2}, \dots, a_{n-k})$$
> 
> Una **ecuación de recurrencia** para una sucesión ${a_n}$ es una fórmula que expresa $a_n$ en términos de uno o más de sus antecesores $a_{n-1}, a_{n-2}, \dots$
> 
> Para que la sucesión quede **completamente determinada**, se necesitan las **condiciones iniciales**: valores explícitos para los primeros $k$ términos (ej. $a_0$, $a_1$, …).
> 
> **Se lee así:** cada $a_n$ se obtiene a partir de los $k$ términos anteriores; las condiciones iniciales fijan el punto de partida y hacen que la sucesión quede determinada de forma única.
> 
> ---
> 
> ### 📌 Por qué no basta la recurrencia sola
> 
> **Ejemplo:** La ecuación $a_n = a_{n-1} + 2$ describe infinitas sucesiones distintas dependiendo de $a_0$: si $a_0 = 0$ se obtiene $0,2,4,6,\dots$; si $a_0=1$ se obtiene $1,3,5,7,\dots$ Sin condición inicial, la recurrencia solo describe el _patrón de crecimiento_, no la sucesión exacta.

---

## 🟢 Modelado de Sucesiones Clásicas

> [!tip] 🟢 Construcción de relaciones de recurrencia a partir de un problema
> 
> ### Sucesión de Fibonacci
> 
> Cada término es la suma de los dos anteriores:
> 
> $$f_n = f_{n-1} + f_{n-2}, \qquad f_0 = 0,\ f_1 = 1$$
> 
> |$n$|0|1|2|3|4|5|6|
> |:---|:---|:---|:---|:---|:---|:---|:---|
> |$f_n$|0|1|1|2|3|5|8|
> 
> ---
> 
> ### Interés compuesto
> 
> Si un capital $A_{n-1}$ gana un 12% de interés cada periodo, el nuevo monto es:
> 
> $$A_n = (1{,}12)\cdot A_{n-1}$$
> 
> > El factor $1{,}12$ combina el capital original ($1$) más el interés ganado ($0{,}12$). Este tipo de recurrencia es la base de los modelos de crecimiento exponencial.

---

## 🟡 El Método Iterativo de Resolución

> [!tip] 🟡 De la recurrencia a la fórmula explícita
> 
> El **método iterativo** consiste en sustituir repetidamente la relación en sí misma hasta detectar un patrón generalizable.
> 
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u4-02-02-graph.svg]]
> 
> ### 🧮 Ejemplo resuelto — interés compuesto
> 
> > $$A_n = (1{,}12)A_{n-1} = (1{,}12)^2 A_{n-2} = (1{,}12)^3 A_{n-3} = \cdots$$
> > 
> > Tras $n$ sustituciones se llega a $A_{n-n} = A_0$, por lo que:
> > 
> > $$\boxed{A_n = (1{,}12)^n A_0}$$

---

## 🔴 El Problema de la Torre de Hanoi

> [!note] 🔴 Planteamiento y solución óptima
> 
> **Planteamiento.** Para mover $n$ discos de una varilla a otra (sin apilar un disco grande sobre uno pequeño), se necesita:
> 
> 1. Mover los $n-1$ discos superiores a la varilla auxiliar ($c_{n-1}$ movimientos).
> 2. Mover el disco más grande a la varilla destino ($1$ movimiento).
> 3. Mover los $n-1$ discos de la varilla auxiliar a la varilla destino ($c_{n-1}$ movimientos).
> 
> $$c_n = 2c_{n-1} + 1, \qquad c_0 = 0$$
> 
> ---
> 
> ### 📐 Resolución por método iterativo
> 
> > $$c_n = 2c_{n-1}+1 = 2(2c_{n-2}+1)+1 = 4c_{n-2}+3 = 4(2c_{n-3}+1)+3 = 8c_{n-3}+7$$
> > 
> > Tras $k$ sustituciones: $c_n = 2^k c_{n-k} + (2^k - 1)$.
> > 
> > Con $k = n$ y $c_0 = 0$:
> > 
> > $$\boxed{c_n = 2^n - 1}$$
> 
> ### 🧮 Verificación
> 
> |$n$ (discos)|$c_n$ (movimientos)|
> |:---|:---|
> |1|1|
> |2|3|
> |3|7|
> |4|15|
> |10|1023|

> [!note] 🖼️ Captura — El Problema de la Torre de Hanoi
>
> ![[../Unidad 0 - Guias y Ejercicios/Figuras/ChatGPT Image 18 ago 2026, 20_16_45.png]]
> **Se lee así:** la captura recoge el enunciado visual de la **Torre de Hanoi** que la nota acaba de resolver: $n$ discos en una varilla y la meta de moverlos todos a otra usando una auxiliar, sin apoyar un disco grande sobre uno pequeño.
> **Por qué importa:** de ahí sale la recurrencia $c_n = 2c_{n-1}+1$ — los $n-1$ discos superiores viajan dos veces — y su solución $c_n = 2^n-1$, que la tabla de verificación confirma ($1, 3, 7, 15, 1023$).

---

## 📊 Resumen Visual

> [!note] 🗺️ Diagrama — Resumen Visual
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u4-02-03-graph.svg]]
> **Se lee así:** las cuatro ramas de la nota — **concepto** ($a_n$ en función de sus predecesores, con condiciones iniciales), **sucesiones clásicas** (Fibonacci $f_n = f_{n-1}+f_{n-2}$ e interés compuesto $A_n = 1.12\,A_{n-1}$), **método iterativo** (sustituir, detectar patrón, generalizar) y **Torre de Hanoi** ($c_n = 2c_{n-1}+1 \Rightarrow 2^n-1$).
> **Por qué importa:** el orden es el de la nota: primero se define la recurrencia, luego se estudian casos conocidos y recién ahí se resuelve por iteración.

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] E. Pineda, _Relaciones de recurrencia_, clase MATG1051, ESPOL, 2026.
> 
> [2] K. H. Rosen, _Discrete Mathematics and Its Applications_, 8th ed. New York, USA: McGraw-Hill, 2019, pp. 501–510.
> 
> [3] R. Johnsonbaugh, _Discrete Mathematics_, 8th ed. Hoboken, NJ, USA: Pearson, 2018, pp. 380–388.

---


## ✅ Metas de Aprendizaje

> [!note] Nivel Básico
> 
> - [ ] Defino una relación de recurrencia a partir de un problema.
> - [ ] Escribo los primeros términos dados la recurrencia y condiciones iniciales.
> - [ ] Identifico recurrencias lineales de primer y segundo orden.

> [!note] Nivel Intermedio
> 
> - [ ] Resuelvo recurrencias lineales con constantes por sustitución iterativa.
> - [ ] Construyo la solución homogénea y particular.
> - [ ] Aplico recurrencias a problemas de conteo (torres de Hanoi, Fibonacci).

> [!note] Nivel Avanzado
> 
> - [ ] Resuelvo recurrencias no lineales usando transformaciones.
> - [ ] Aplico el método generador de funciones a recurrencias complejas.
> - [ ] Analizo el comportamiento asintótico de recurrencias.

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
> 
> - Previo: [[03 - Inducción Matemática|tipo:prerequisito|03 - Inducción Matemática]] — inducción para probar recurrencias
> - Siguiente: [[02 - Recurrencia Homogénea|tipo:ver_también|02 - Recurrencia Homogénea]] — solución por ecuaciones características
> - Relacionado: [[03 - Pseudocódigo y Algoritmos|tipo:ver_también|03 - Pseudocódigo y Algoritmos]] — recursión en algoritmos

**Tags:** #recurrencia #relacionesderecurrencia #fibonacci #interescompuesto #torredehanoi #metodoiterativo #MATG1051 #unidad4 #ESPOL
