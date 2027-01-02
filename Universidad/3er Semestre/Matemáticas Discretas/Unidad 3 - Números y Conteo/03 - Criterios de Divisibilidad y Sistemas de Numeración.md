---
dg-publish: true
tags: [divisibilidad, criterios, binario, hexadecimal, decimal, bases, numeracion, conversion, teoria-de-numeros, MATG1051, unidad3, ESPOL]
---
# 🔣 Criterios de Divisibilidad y Sistemas de Numeración
## 🎯 Introducción

> [!info] 💡 ¿Por qué son útiles estos temas?
> 
> Los **criterios de divisibilidad** permiten determinar si un número es divisible por otro sin realizar la división completa, simplemente analizando sus dígitos. Los **sistemas de numeración** permiten representar el mismo entero en distintas bases, lo cual es fundamental en computación.
> 
> - Los **criterios de divisibilidad** son atajos prácticos basados en propiedades de las potencias de 10.
> - Los **sistemas de numeración** generalizan la idea de representar cantidades usando una base arbitraria.
> - La conexión entre ambos temas es el **Algoritmo de la División**: la conversión de base se hace mediante divisiones sucesivas, y los criterios se demuestran descomponiendo potencias de la base.
> 
> **Analogía del mundo real:**
> 
> Un criterio de divisibilidad es como mirar solo el último dígito de un precio para saber si es divisible entre 2 o 5, sin necesidad de hacer la división. Y un sistema de numeración es como cambiar de moneda: el valor es el mismo, solo cambia la forma de representarlo.
> 
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u3-04-01-graph.svg]]
> 
> |Tema|Idea central|
> |:---|:---|
> |**Criterio del 3 y del 9**|$n$ divisible por $3$ (o $9$) $\iff$ suma de sus dígitos divisible por $3$ (o $9$)|
> |**Sistema binario**|Base $2$, dígitos ${0,1}$, potencias de $2$|
> |**Sistema hexadecimal**|Base $16$, dígitos ${0,\ldots,9,A,\ldots,F}$, potencias de $16$|
> |**Conversión decimal → base $b$**|Divisiones sucesivas entre $b$, los residuos forman la representación|

---

## 🔵 Criterios de Divisibilidad

> [!tip] 🧠 En una frase
> 
> No memorices la demostración con $999a + a + 99b + b + ...$ — solo recuerda **por qué** funciona: $10 = 9+1$, $100 = 99+1$, $1000=999+1$, etc. Es decir, cada potencia de 10 es "un múltiplo de 9, más 1". Entonces cuando descompones $n$ en sus potencias de 10, todos los "múltiplos de 9" desaparecen automáticamente al preguntar por divisibilidad entre 3 o 9, y solo queda la suma de los dígitos. Por eso "sumar los dígitos" es un atajo válido — es la parte que sobra después de quitar todos los múltiplos de 9 escondidos.
> 
> **Truco de examen:** suma los dígitos. Si esa suma es grande, vuelve a sumar sus dígitos (esto se llama "suma digital repetida"). Repite hasta que te quede un solo dígito entre 1 y 9. Si ese dígito es 9 (o 0), el número original es divisible por 9. Si es múltiplo de 3 (3, 6, 9), es divisible por 3.

> [!note] 🔵 Teorema — Criterios para 3 y 9
> 
> **Teorema.** Sea $n \in \mathbb{N}$.
> 
> - La suma de los dígitos de $n$ es divisible para $9$ si y sólo si $n$ es divisible para $9$.
> - La suma de los dígitos de $n$ es divisible para $3$ si y sólo si $n$ es divisible para $3$.
> 
> ---
> 
> ### 📐 Demostración (caso 4 dígitos)
> 
> La prueba general es completamente análoga para cualquier número de dígitos.
> 
> **Caso divisible por 9:**
> 
> > Supongamos $n = \overline{abcd}$ y que $9 \mid a+b+c+d$, entonces existe $k \in \mathbb{Z}$ tal que $a+b+c+d = 9k$. $$n = a \cdot 1000 + b \cdot 100 + c \cdot 10 + d$$ $$= 999a + a + 99b + b + 9c + c + d$$ $$= 9(111a + 11b + c) + (a+b+c+d)$$ $$= 9(111a + 11b + c) + 9k = 9m$$ donde $m = 111a + 11b + c + k \in \mathbb{Z}$. Por tanto $9 \mid n$. $\blacksquare$
> 
> **Caso divisible por 3:**
> 
> > Si $3 \mid a+b+c+d$, existe $k \in \mathbb{Z}$ tal que $a+b+c+d = 3k$. Entonces: $$n = 9(111a + 11b + c) + (a+b+c+d) = 9(111a+11b+c) + 3k$$ $$= 3\bigl[3(111a+11b+c) + k\bigr] = 3m$$ donde $m \in \mathbb{Z}$. Por tanto $3 \mid n$. $\blacksquare$
> 
> ---
> 
> ### 🧮 Ejemplos resueltos
> 
> **Estudiar la divisibilidad de $279$, $3464361$ y $121134054$:**
> 
> > - $2+7+9 = 18$, y $9 \mid 18$ → $9 \mid 279$ ✅
> > - $3+4+6+4+3+6+1 = 27$, y $9 \mid 27$ → $9 \mid 3464361$ ✅
> > - $1+2+1+1+3+4+0+5+4 = 21$, y $3 \mid 21$ pero $9 \nmid 21$ → $3 \mid 121134054$ pero $9 \nmid 121134054$ ⚠️
> 
> ---
> 
> ### 📌 Resumen de criterios comunes
> 
> |Divisor|Criterio|
> |:---|:---|
> |$2$|El último dígito es par ($0,2,4,6,8$)|
> |$3$|La suma de los dígitos es divisible por $3$|
> |$5$|El último dígito es $0$ o $5$|
> |$9$|La suma de los dígitos es divisible por $9$|
> |$10$|El último dígito es $0$|

---

## 🟢 Sistemas de Numeración

> [!tip] 🟢 Bases numéricas y representación posicional
> 
> En el sistema **decimal** (base $10$), cada posición representa una potencia de $10$. Por ejemplo: $$3854 = 3 \cdot 10^3 + 8 \cdot 10^2 + 5 \cdot 10^1 + 4 \cdot 10^0$$
> 
> Este principio se generaliza a cualquier base $b$: cada posición representa una potencia de $b$, y los dígitos permitidos van de $0$ a $b-1$.
> 
> |Sistema|Base|Dígitos permitidos|
> |:---|:---|:---|
> |**Binario**|$2$|${0,\ 1}$|
> |**Decimal**|$10$|${0,\ 1,\ \ldots,\ 9}$|
> |**Hexadecimal**|$16$|${0,\ldots,9,\ A,B,C,D,E,F}$|
> 
> > En hexadecimal, los símbolos $A$ a $F$ representan los valores decimales $10$ a $15$.
> 
> ---
> 
> ### 📐 Representación general en base $b$
> 
> Si un número tiene representación $d_k d_{k-1} \cdots d_1 d_0$ en base $b$, su valor decimal es:
> 
> $$\boxed{n = d_k \cdot b^k + d_{k-1} \cdot b^{k-1} + \cdots + d_1 \cdot b^1 + d_0 \cdot b^0}$$
> 
> Se escribe $n_b$ para indicar que $n$ está en base $b$.

---

## 🟡 Conversión entre Bases

> [!tip] 🟡 De cualquier base a decimal y de decimal a cualquier base
> 
> ### De base $b$ a decimal — evaluación directa
> 
> Se multiplica cada dígito por la potencia de $b$ correspondiente a su posición y se suman.
> 
> **Ejemplo — binario a decimal:**
> 
> > $$101101_2 = 1\cdot2^5 + 0\cdot2^4 + 1\cdot2^3 + 1\cdot2^2 + 0\cdot2^1 + 1\cdot2^0$$ $$= 32 + 0 + 8 + 4 + 0 + 1 = 45_{10}$$
> 
> **Ejemplo — hexadecimal a decimal:**
> 
> > $$\text{DFA}_{16} = 13 \cdot 16^2 + 15 \cdot 16^1 + 10 \cdot 16^0$$ $$= 13 \cdot 256 + 15 \cdot 16 + 10$$ $$= 3328 + 240 + 10 = 3578_{10}$$
> 
> ---
> 
> ### De decimal a base $b$ — divisiones sucesivas
> 
> > [!tip] 🧠 Es el MISMO truco de "divide y anota el residuo" de Euclides
> > 
> > No buscas un MCD, pero el movimiento físico es idéntico: divides, anotas el residuo, y sigues dividiendo el cociente. La diferencia es que aquí **guardas todos los residuos en una lista** (no solo el último), y al final los lees de abajo hacia arriba.
> > 
> > Piensa en cada residuo como "el vuelto que te sobra al cambiar de denominación de moneda" — vas cambiando el número a "monedas" cada vez más grandes (potencias de $b$), y lo que sobra en cada cambio es un dígito de la respuesta.
> 
> Se divide repetidamente el número entre $b$. Los **residuos leídos de abajo hacia arriba** forman la representación en base $b$.
> 
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u3-04-02-graph.svg]]
> 
> **Ejemplo — decimal 146 a binario:**
> 
> > |División|Cociente|Residuo|
> > |:---|:---|:---|
> > |$146 \div 2$|$73$|$0$|
> > |$73 \div 2$|$36$|$1$|
> > |$36 \div 2$|$18$|$0$|
> > |$18 \div 2$|$9$|$0$|
> > |$9 \div 2$|$4$|$1$|
> > |$4 \div 2$|$2$|$0$|
> > |$2 \div 2$|$1$|$0$|
> > |$1 \div 2$|$0$|$1$|
> > 
> > Leyendo residuos de abajo hacia arriba: $146_{10} = 10010010_2$
> > 
> > ✅ Verificación: $1\cdot2^7 + 0\cdot2^6 + 0\cdot2^5 + 1\cdot2^4 + 0\cdot2^3 + 0\cdot2^2 + 1\cdot2^1 + 0\cdot2^0 = 128+16+2 = 146$ ✓

---

## 🔢 Número de Dígitos en Binario

> [!note] 🔢 ¿Cuántos bits necesita un número?
> 
> **Teorema.** Si la representación binaria de un entero positivo $n$ es $1b_{k-1}\cdots b_1 b_0$, entonces: $$2^k \leq n < 2^{k+1}$$ y el número de dígitos (bits) necesarios para representar $n$ es $\lfloor 1 + \log_2 n \rfloor$.
> 
> ---
> 
> ### 📐 Demostración
> 
> > Como el bit más significativo es $1$: $$n = 1\cdot2^k + b_{k-1}\cdot2^{k-1} + \cdots + b_0\cdot2^0 \geq 2^k$$ Y como todos los bits son a lo sumo $1$: $$n \leq 2^k + 2^{k-1} + \cdots + 2^0 = 2^{k+1}-1 < 2^{k+1}$$ Por tanto $2^k \leq n < 2^{k+1}$, lo que implica $k \leq \log_2 n < k+1$. Sumando $1$: $k+1 \leq 1+\log_2 n < k+2$, es decir $\lfloor 1+\log_2 n\rfloor = k+1$ bits. $\blacksquare$
> 
> ---
> 
> ### 📌 Ejemplos
> 
> |$n$|$\lfloor\log_2 n\rfloor$|Bits necesarios|Representación|
> |:---|:---|:---|:---|
> |$7$|$2$|$3$|$111_2$|
> |$8$|$3$|$4$|$1000_2$|
> |$45$|$5$|$6$|$101101_2$|
> |$146$|$7$|$8$|$10010010_2$|

---

## 🔗 Comparación de Métodos de Conversión

> [!success] 📊 ¿Qué método usar según la situación?
> 
> |Conversión|Método|Proceso|
> |:---|:---|:---|
> |Base $b$ → decimal|Evaluación directa|Multiplicar dígitos por potencias de $b$ y sumar|
> |Decimal → base $b$|Divisiones sucesivas|Dividir entre $b$, leer residuos de abajo hacia arriba|
> |Binario → hexadecimal|Agrupar bits de 4 en 4|Cada grupo de 4 bits = 1 dígito hex|
> |Hexadecimal → binario|Expandir cada dígito|Cada dígito hex = 4 bits|
> 
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u3-04-03-graph.svg]]
> **Se lee así:** dos idas y venidas — de base $b$ a decimal se evalúa $\sum d_i \cdot b^i$; de decimal a base $b$ se reparten divisiones sucesivas y los **residuos se leen de abajo hacia arriba**. Entre binario y hexadecimal solo se agrupa o se expande de 4 en 4 bits.

---

## 📊 Resumen Visual

> [!note] 🗺️ Diagrama — Resumen Visual
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u3-04-04-graph.svg]]
> **Se lee así:** el mapa de la nota en cinco ramas — **criterios** (3, 9, 2 y 5, con su demostración por descomposición posicional), **sistemas de numeración** (base $b$ con dígitos $0 \dots b-1$), **conversión a decimal** (evaluar $\sum d_i b^i$), **desde decimal** (divisiones sucesivas) y **número de bits** ($1 + \log_2 n$).

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] E. Pineda, _Elementos de teoría de números_, clase MATG1051, ESPOL, 2025.
> 
> [2] K. H. Rosen, _Discrete Mathematics and Its Applications_, 8th ed. New York, USA: McGraw-Hill, 2019, pp. 253–260.
> 
> [3] R. Johnsonbaugh, _Discrete Mathematics_, 8th ed. Hoboken, NJ, USA: Pearson, 2018, pp. 195–200.

---


## ✅ Metas de Aprendizaje

> [!note] Nivel Básico
> 
> - [ ] Aplico criterios de divisibilidad para 2, 3, 5, 9 y 11.
> - [ ] Convierto números entre decimal, binario, octal y hexadecimal.
> - [ ] Realizo operaciones básicas en sistema binario.

> [!note] Nivel Intermedio
> 
> - [ ] Uso criterios de divisibilidad para simplificar cálculos.
> - [ ] Convierto fracciones decimales a representación binaria.
> - [ ] Analizo ventajas de diferentes bases para computación.

> [!note] Nivel Avanzado
> 
> - [ ] Resuelvo problemas de representación en bases arbitrarias.
> - [ ] Aplico aritmética modular a sistemas de numeración.
> - [ ] Analizo el impacto de la precisión finita en computación.

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
> 
> - Previo: [[02 - MCD, MCM y Algoritmo de Euclides|tipo:prerequisito|02 - MCD, MCM y Algoritmo de Euclides]]
> - Relacionado: [[04 - Principios de Multiplicación y Suma|tipo:ver_también|04 - Principios de Multiplicación y Suma]]
> - Aplicación: [[03 - Pseudocódigo y Algoritmos|tipo:ver_también|03 - Pseudocódigo y Algoritmos]] — representación binaria

**Tags:** #divisibilidad #criterios #binario #hexadecimal #decimal #bases #numeracion #conversion #teoria-de-numeros #MATG1051 #unidad3 #ESPOL
