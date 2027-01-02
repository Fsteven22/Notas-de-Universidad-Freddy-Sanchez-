---
dg-publish: true
tags: [matematicas-discretas, conjuntos, sucesiones, cadenas, notacion-suma, MATG1051]
---

# 🔢 Sucesiones y Cadenas

## 🎯 Introducción

> [!info] 💡 ¿Qué son las sucesiones y cadenas?
> 
> Las **sucesiones** son un caso especial de función: asignan a cada entero en un rango dado un elemento de algún conjunto. Las **cadenas** son sucesiones finitas de elementos, con la diferencia de que el orden importa y las repeticiones se permiten.
> 
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u2-05-01-graph.svg]]
> **Se lee así:** la **sucesión** es una función $s : A \to X$ cuyo dominio $A$ son enteros consecutivos; si $A$ es finito la sucesión termina y de ahí sale una **cadena** sobre $X$.

---

## 📋 Sucesiones

> [!note] 📋 Definición 5 — Sucesión
> 
> Sea $X$ un conjunto. Una **sucesión en** $X$ es cualquier función $s : A \to X$, donde $A$ es un conjunto de **enteros consecutivos**.
> 
> - Al elemento $s(n)$ lo denotaremos $s_n$ y lo llamaremos el **$n$-ésimo término** de la sucesión.
> - A $n$ se le llama **índice** de la sucesión.
> - Si $s : A \to X$ es una sucesión, la denotaremos por ${s_n}$ o ${s_n}_{n \in A}$.
>
> **Se lee así:** una sucesión asigna un término a cada índice consecutivo, de modo que $s_n$ indica el término que ocupa la posición $n$.
>
> **Ejemplo:** $s_n=2n$, con $n\geq1$, es la sucesión $2,4,6,\ldots$ sobre $\mathbb{R}$.

> [!note] 📋 Definición 6 — Sucesión finita e infinita
> 
> $${s_n}_{n=k}^{\infty}$$
>
> - Una sucesión es **finita** si su dominio es finito.
> - Una sucesión es **infinita** si su dominio es infinito.
> 
> Si $s$ es una sucesión infinita con índice inicial $k$:
> 
> Una sucesión finita $x$ indexada desde $i$ hasta $j$:
> 
> $${x_n}_{n=i}^{j}$$
> 
> **Ejemplo de notación:** Una sucesión $t$ cuyo dominio es ${-1, 0, 1, 2, 3}$ se denota ${t_n}_{n=-1}^{3}$.
>
> **Se lee así:** una sucesión es infinita cuando sus índices continúan sin fin y es finita cuando terminan en algún último índice.
>
> **Ejemplo:** $2,4,6,\ldots$ es una sucesión infinita, mientras que $2,1,\frac12,\frac14,\frac18,\frac1{16}$ es finita.

---

## 🧮 Ejemplos de Sucesiones

> [!example] 📝 Ejemplo 17 — Sucesiones básicas
> 
> **Sucesión $s$:** $2, 4, 6, \ldots$ con primer índice $1$:
> 
> $$s_1 = 2,\quad s_2 = 4,\quad \ldots,\quad s_n = 2n$$
> 
> **Sucesión $t$:** $a, a, b, a, a$ con primer índice $1$:
> 
> $$t_1 = a,\quad t_2 = a,\quad t_3 = b,\quad t_4 = a,\quad t_5 = a$$

> [!example] 📝 Ejemplo 18 — Sucesión finita
> 
> Sea $x$ la sucesión dada por $x_n = \dfrac{1}{2^n}$, para $-1 \leq n \leq 4$.
> 
> Los elementos de $x$ son:
> 
> $$x_{-1} = 2,\quad x_0 = 1,\quad x_1 = \tfrac{1}{2},\quad x_2 = \tfrac{1}{4},\quad x_3 = \tfrac{1}{8},\quad x_4 = \tfrac{1}{16}$$

---

## 📚 ∑ Suma y Producto de Sucesiones

> [!note] ∑ Definición 9 — Notación de suma y producto
> 
> Sea ${a_i}_{i=m}^{n}$ una sucesión. Se definen:
> 
> **Suma:**
> 
> $$\sum_{i=m}^{n} a_i = a_m + a_{m+1} + \cdots + a_n$$
> 
> **Producto:**
> 
> $$\prod_{i=m}^{n} a_i = a_m \cdot a_{m+1} \cdots a_n$$
> 
> A $m$ se le llama **límite inferior** y a $n$ **límite superior**.
> 
> En general, si $S$ es un conjunto finito de enteros y $a$ es una sucesión:
> 
> $$\sum_{i \in S} a_i \quad \text{denota la suma de } {a_i : i \in S}$$
> 
> $$\prod_{i \in S} a_i \quad \text{denota el producto de } {a_i : i \in S}$$

> [!example] 📝 Ejemplo 21
> 
> Sea $a$ la sucesión definida por $a_n = 2n$, $n \geq 1$:
> 
> $$\sum_{i=1}^{3} a_i = a_1 + a_2 + a_3 = 2 + 4 + 6 = 12$$
> 
> $$\prod_{i=1}^{3} a_i = a_1 \cdot a_2 \cdot a_3 = 2 \cdot 4 \cdot 6 = 48$$

---

## 🧮 Inducción sobre Productos

> [!note] 🧮 Técnica — Inducción con notación $\prod$
> 
> Las demostraciones por inducción sobre **productos** siguen exactamente el mismo esquema que las de sumas, con una diferencia en el paso inductivo:
> 
> $$P_{k+1} = P_k \cdot a_{k+1}$$
> 
> En vez de sumar el término nuevo, se **multiplica**. El resto del esquema es idéntico:
> 
> 1. **Base:** verificar que la fórmula vale para $n = 1$ (o el índice inicial).
> 2. **HI:** asumir que $\displaystyle\prod_{k=i}^{n} a_k = f(n)$.
> 3. **Paso inductivo:** demostrar que $\displaystyle\prod_{k=i}^{n+1} a_k = f(n+1)$, usando que el producto hasta $n+1$ es el producto hasta $n$ multiplicado por $a_{n+1}$.
> 
> > [!tip]- 💡 Diferencia con sumas
> > 
> > Con sumas verificas que el término nuevo **cubre la brecha** entre dos umbrales (en desigualdades) o **completa la fórmula** algebraicamente (en igualdades). Con productos, el término nuevo **escala** el resultado anterior — el razonamiento es análogo pero la manipulación algebraica involucra factorizaciones en vez de sumas.

> [!example] 📝 Ejemplo — $\displaystyle\prod_{k=1}^{n}(1+2k) = \dfrac{(2n+1)!}{2^n n!}$
> 
> **Demostrar** que para toda $n \in \mathbb{N}$:
> 
> $$\prod_{k=1}^{n}(1+2k) = \frac{(2n+1)!}{2^n n!}$$
> 
> **Base ($n = 1$):**
> 
> $$\prod_{k=1}^{1}(1+2k) = 1+2(1) = 3$$
> 
> $$\frac{(2\cdot1+1)!}{2^1 \cdot 1!} = \frac{3!}{2} = \frac{6}{2} = 3 \quad \checkmark$$
> 
> **HI:** Supongamos que para algún $n = m$:
> 
> $$\prod_{k=1}^{m}(1+2k) = \frac{(2m+1)!}{2^m m!}$$
> 
> **Paso inductivo:** Queremos demostrar que vale para $n = m+1$:
> 
> $$\prod_{k=1}^{m+1}(1+2k) = \frac{(2(m+1)+1)!}{2^{m+1}(m+1)!} = \frac{(2m+3)!}{2^{m+1}(m+1)!}$$
> 
> Separamos el último factor del producto:
> 
> $$\prod_{k=1}^{m+1}(1+2k) = \left(\prod_{k=1}^{m}(1+2k)\right) \cdot (1+2(m+1))$$
> 
> Aplicamos la HI:
> 
> $$= \frac{(2m+1)!}{2^m m!} \cdot (2m+3)$$
> 
> Ahora multiplicamos y dividimos por $2(m+1)$ para construir el denominador que necesitamos:
> 
> $$= \frac{(2m+1)!}{2^m m!} \cdot (2m+3) \cdot \frac{2(m+1)}{2(m+1)}$$
> 
> $$= \frac{(2m+1)! \cdot (2m+2) \cdot (2m+3)}{2^{m+1}(m+1)!}$$
> 
> Como $(2m+1)! \cdot (2m+2) \cdot (2m+3) = (2m+3)!$:
> 
> $$= \frac{(2m+3)!}{2^{m+1}(m+1)!} \quad \checkmark \quad \blacksquare$$ 
> 
> > [!tip]- 💡 El truco clave
> > 
> > Cuando el denominador de la meta tiene $2^{m+1}(m+1)!$ pero solo tienes $2^m m!$, **multiplica y divide por el factor faltante** — en este caso $2(m+1)$. Eso construye el denominador correcto sin cambiar el valor, y permite que el numerador absorba los factores nuevos en el factorial.

> [!example] 📝 Ejemplo 22 — Suma geométrica
> 
> La suma geométrica $a + ar + ar^2 + \cdots + ar^n$ se escribe:
> 
> $$\sum_{i=0}^{n} ar^i$$

---

> [!note] 🔄 Mapa — Recurrencia completa
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u2-05-02-graph.svg]]
>
> **Se lee así:** sin iniciales la ecuación no define nada; el orden dice cuántas necesitas.

---

## 🔄 Recurrencias

> [!note] 🔄 Definición — [[01 - Relaciones de Recurrencia|Relación de Recurrencia]]
> 
> Una **relación de recurrencia** para una sucesión $\{s_n\}$ es una ecuación que expresa $s_n$ en términos de uno o más términos anteriores de la misma sucesión.
> 
> Para que la sucesión quede completamente definida se necesitan:
> 
> 1. La **relación de recurrencia** (la ecuación).
> 2. Las **condiciones iniciales** (los primeros términos que no dependen de anteriores).
> 
> **Orden de una recurrencia:** El **orden** de una recurrencia es la diferencia entre el índice mayor y el menor que aparecen. Por ejemplo:
> - $s_n = 3s_{n-1}$ es de **orden 1** — solo depende del término inmediatamente anterior.
> - $s_n = 5s_{n-1} - 6s_{n-2}$ es de **orden 2** — depende de los dos términos anteriores.
>
> **Se lee así:** una relación de recurrencia expresa un término con términos anteriores; junto con las condiciones iniciales, determina de forma única la sucesión.
>
> **Ejemplo:** $s_0=5$, $s_1=14$ y $s_n=5s_{n-1}-6s_{n-2}$ determinan los términos siguientes de la sucesión.

---

> [!note] 📋 Técnica — Cómo trabajar con recurrencias
> 
> Dado $s_n$ definido por una fórmula explícita, hay tres operaciones frecuentes:
> 
> | Operación | Qué hacer |
> |:---|:---|
> | Encontrar $s_i$ | Sustituir $n$ por $i$ en la fórmula |
> | Encontrar $s_{n-1}$ | Sustituir $n$ por $n-1$ en la fórmula |
> | Encontrar $s_{n-2}$ | Sustituir $n$ por $n-2$ en la fórmula |
> 
> Para **verificar** que $\{s_n\}$ satisface una recurrencia, se sustituyen $s_n$, $s_{n-1}$ y $s_{n-2}$ (o los que correspondan) con sus fórmulas explícitas y se simplifica hasta que ambos lados sean iguales.

> [!example] 📝 Ejemplo — Sucesión con recurrencia de orden 2
> 
> Sea la sucesión definida por $s_n = 2^n + 4 \cdot 3^n$, $n \geq 0$.
> 
> **Primeros términos:**
> 
> $$s_0 = 2^0 + 4 \cdot 3^0 = 1 + 4 = 5$$
> 
> $$s_1 = 2^1 + 4 \cdot 3^1 = 2 + 12 = 14$$
> 
> **Fórmulas desplazadas:**
> 
> $$s_{n-1} = 2^{n-1} + 4 \cdot 3^{n-1}$$
> 
> $$s_{n-2} = 2^{n-2} + 4 \cdot 3^{n-2}$$
> 
> **Verificación de $s_n = 5s_{n-1} - 6s_{n-2}$ para $n \geq 2$:**
> 
> Calculamos el lado derecho sustituyendo las fórmulas:
> 
> $$5s_{n-1} - 6s_{n-2} = 5(2^{n-1} + 4 \cdot 3^{n-1}) - 6(2^{n-2} + 4 \cdot 3^{n-2})$$
> 
> Separamos por base:
> 
> $$= \underbrace{5 \cdot 2^{n-1} - 6 \cdot 2^{n-2}}_{\text{términos con } 2} + \underbrace{20 \cdot 3^{n-1} - 24 \cdot 3^{n-2}}_{\text{términos con } 3}$$
> 
> Para los términos con 2, factorizamos $2^{n-2}$:
> 
> $$5 \cdot 2^{n-1} - 6 \cdot 2^{n-2} = 2^{n-2}(5 \cdot 2 - 6) = 2^{n-2} \cdot 4 = 2^n$$
> 
> Para los términos con 3, factorizamos $3^{n-2}$:
> 
> $$20 \cdot 3^{n-1} - 24 \cdot 3^{n-2} = 3^{n-2}(20 \cdot 3 - 24) = 3^{n-2} \cdot 36 = 4 \cdot 3^n$$
> 
> Juntando:
> 
> $$5s_{n-1} - 6s_{n-2} = 2^n + 4 \cdot 3^n = s_n \quad \checkmark \quad \blacksquare$$
> 
> > [!tip]- 💡 El truco clave
> > 
> > Al verificar recurrencias con potencias, **factoriza la potencia de menor exponente** en cada grupo. Esto convierte $2^{n-1}$ y $2^{n-2}$ en $2^n$ multiplicado por una constante, lo que permite simplificar limpiamente.

---

> [!note] 🔤 Mapa — Cadena y operaciones
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u2-05-03-graph.svg]]
>
> **Se lee así:** la subcadena exige contigüidad; sin bloque contiguo no hay subcadena.

---

## 🔤 Cadenas

> [!note] 📋 Definición 10 — Cadena
> 
> Sea $X$ un conjunto. Una **cadena sobre** $X$ es una **sucesión finita** de elementos en $X$.
> 
> **Notación y convenciones:**
> 
> - Si $s_1 = b,\ s_2 = a,\ s_3 = a,\ s_4 = c$, la cadena se denota $baac$.
> - El **orden importa**: la cadena $baac$ es diferente a $abac$.
> - Las **repeticiones** se expresan con superíndices: $bbaaac = b^2a^3c$.
> - La **cadena nula** (sin elementos) se denota $\lambda$.
> - $X^*$ denota el conjunto de **todas** las cadenas sobre $X$.
> - $X^+$ denota el conjunto de las cadenas **no nulas** sobre $X$.
>
> **Se lee así:** una cadena es una sucesión finita de elementos de $X$ en la que el orden importa y se permiten repeticiones.
>
> **Ejemplo:** sobre $X=\{a,b,c\}$, los términos $b,a,a,c$ forman la cadena $baac$.

> [!note] 📋 Longitud y Concatenación
> 
> Sea $\alpha$ una cadena sobre $X$:
> 
> - La **longitud** de $\alpha$, denotada $|\alpha|$, es el número de elementos en $\alpha$.
>     
> - Si $\alpha$ y $\beta$ son cadenas, la cadena $\alpha\beta$ (primero $\alpha$, luego $\beta$) se llama **concatenación** de $\alpha$ y $\beta$.
>     
> - Una cadena $\beta$ es **subcadena** de $\alpha$ si existen cadenas $\gamma$ y $\delta$ tal que $\alpha = \gamma\beta\delta$.
>     
> 
> > [!tip]- 💡 Propiedades de la longitud
> > 
> > - $|\lambda| = 0$
> > - $|\alpha\beta| = |\alpha| + |\beta|$

---

## 🧮 Ejemplos de Cadenas

> [!example] 📝 Ejemplo 23 — Cadena sobre un conjunto
> 
> Sea $X = {a, b, c}$. Si hacemos $s_1 = b,\ s_2 = a,\ s_3 = a,\ s_4 = c$, obtenemos la cadena $baac$.
> 
> **Ejemplos adicionales:**
> 
> - $baac \neq abac$ (el orden importa)
> - $bbaaac = b^2a^3c$ (notación con superíndices)
> - $|baac| = 4$
> - $|b^2a^3c| = 6$
> - Concatenación: si $\alpha = ab$ y $\beta = ca$, entonces $\alpha\beta = abca$ con $|\alpha\beta| = 4$
> - $ca$ es subcadena de $bca$ (con $\gamma = b$ y $\delta = \lambda$)

---

## 📊 Resumen Visual

> [!note] 🗺️ Diagrama — Resumen Visual
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u2-05-04-graph.svg]]
> **Se lee así:** las **sucesiones** se descomponen en finita/infinita y aportan suma $\sum a_i$ y producto $\prod a_i$; las **cadenas** aportan longitud $|\alpha|$, concatenación $\alpha\beta$ y la cadena nula $\lambda$.
> **Por qué importa:** es el mapa de la nota — cada operación cae en una rama, y confundir cadena con sucesión lleva a olvidar que en cadenas el orden y la repetición sí importan.

---

## 📝 Ejercicios Propuestos

> [!question] 📋 Ejercicios
> 
> **1.** Sea $a_n = 3n - 1$, $1 \leq n \leq 5$. Calcula $\displaystyle\sum_{i=1}^{5} a_i$ y $\displaystyle\prod_{i=1}^{4} a_i$.
> 
> **2.** Sea $X = {0, 1}$ (alfabeto binario). Escribe todas las cadenas de longitud 2 en $X$. ¿Cuántas hay de longitud $n$?
> 
> **3.** Sea $\alpha = a^2b$ y $\beta = ba^3$. Calcula $\alpha\beta$, $\beta\alpha$, $|\alpha\beta|$ y verifica que $\alpha\beta \neq \beta\alpha$.
> 
> **4.** Indica si $ab$ es subcadena de $cab$, $aab$, $ba$.

> [!success] ✅ Respuestas
> 
> **1.** $a_1=2,\ a_2=5,\ a_3=8,\ a_4=11,\ a_5=14$. $\sum = 2+5+8+11+14 = 40$. $\prod = 2 \cdot 5 \cdot 8 \cdot 11 = 880$.
> 
> **2.** Cadenas de longitud 2: ${00, 01, 10, 11}$ — hay $4 = 2^2$ cadenas. En general, hay $2^n$ cadenas de longitud $n$.
> 
> **3.** $\alpha\beta = a^2b \cdot ba^3 = a^2b^2a^3$, longitud $|\alpha\beta| = 2+2+3 = 7$. $\beta\alpha = ba^3 \cdot a^2b = ba^5b$, longitud $7$. $a^2b^2a^3 \neq ba^5b$, por lo tanto $\alpha\beta \neq \beta\alpha$. ✅
> 
> **4.**
> 
> - $cab$: ✅ $ab$ es subcadena ($\gamma = c$, $\delta = \lambda$).
> - $aab$: ✅ $ab$ es subcadena ($\gamma = a$, $\delta = \lambda$).
> - $ba$: ❌ $ab$ no es subcadena de $ba$.

---

## ⚠️ Errores Comunes y Principios Lógicos

> [!danger] ❌ Error 1: Recurrencia sin condiciones iniciales (viola **definición completa**)
>
> - ❌ **EL ERROR ESTÁ AQUÍ:** dar solo $s_n = 5s_{n-1} - 6s_{n-2}$ sin $s_0, s_1$ — infinitas sucesiones la cumplen.
> - ✅ Así sí: ecuación + iniciales ($s_0 = 5$, $s_1 = 14$).

> [!danger] ❌ Error 2: No factorizar la menor potencia (viola **técnica de verificación**)
>
> - ❌ **EL ERROR ESTÁ AQUÍ:** expandir $5 \cdot 2^{n-1} - 6 \cdot 2^{n-2}$ término a término y perderse.
> - ✅ Así sí: factoriza $2^{n-2}$ (la menor): $2^{n-2}(10-6) = 2^n$. Verificado con SymPy.

> [!danger] ❌ Error 3: Confundir subcadena con subsecuencia (viola **contigüidad**)
>
> - ❌ **EL ERROR ESTÁ AQUÍ:** decir que $ab$ es subcadena de $ba$.
> - ✅ Así sí: subcadena exige bloque contiguo ($cab, aab$ sí; $ba$ no).

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] K. H. Rosen, _Discrete Mathematics and Its Applications_, 8th ed. New York, USA: McGraw-Hill, 2019, sec. 2.4 «Sequences and Summations», p. 165.
> 
> [2] R. Johnsonbaugh, _Discrete Mathematics_, 8th ed. Hoboken, NJ, USA: Pearson, 2018, sec. 3.2 «Sequences and Strings», p. 129.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
>
> - [ ] Hallo $s_i, s_{n-1}, s_{n-2}$ sustituyendo en la fórmula.
> - [ ] Verifico una recurrencia de orden 2 factorizando la menor potencia.
> - [ ] Decido si $ab$ es subcadena (contigüidad) en casos dados.

> [!note] 🎯 Nivel Intermedio
>
> - [ ] Determino el orden de una recurrencia y sus iniciales mínimas.
> - [ ] Sumo/producto con notación $\sum$/$\prod$ sin perder el índice inicial.

---

## 🔁 Repaso SR (flashcards)

#flashcards/discretas-u2

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Recurrencia completa?::Ecuación + condiciones iniciales (sin iniciales, infinitas soluciones). <!--SR:!2027-02-15,1,250-->
> - ¿Orden de recurrencia?::Diferencia mayor−menor de índices ($s_n = 5s_{n-1} - 6s_{n-2}$ es orden 2). <!--SR:!2027-02-15,1,250-->
> - ¿Truco de verificación?::Factorizar la potencia de menor exponente en cada grupo. <!--SR:!2027-02-15,1,250-->
> - ¿Subcadena vs subsecuencia?::Subcadena = bloque contiguo; $ab$ en $ba$ no vale. <!--SR:!2027-02-15,1,250-->

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../Matemáticas Discretas|tipo:referencia|Matemáticas Discretas]]
> - Anterior: [[03 - Propiedades y Equivalencia|tipo:prerequisito|03 - Propiedades y Equivalencia]] · Guía: [[Guía de Problemas 2 - Ejercicios Resueltos|tipo:ejercicio|Guía de Problemas 2 - Ejercicios Resueltos]]

---

**Tags:** #matematicas-discretas #conjuntos #sucesiones #cadenas #notacion-suma #MATG1051
