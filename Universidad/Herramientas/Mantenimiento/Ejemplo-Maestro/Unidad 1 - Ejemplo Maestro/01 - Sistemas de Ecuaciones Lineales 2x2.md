---
dg-publish: true
tags: [MATG1049, algebra-lineal, unidad1, sel, ejemplo-maestro]
version: "2.0.0"
changelog:
  - v: "2.0.0"
    date: "2027-02-15"
    changes: "Contenido ampliado: matrices, determinantes, métodos, lámina PDF y más ejercicios/tarjetas; nuevas reglas R15–R33 ejercitadas."
  - v: "1.0.0"
    date: "2027-02-15"
    changes: "Versión inicial del ejemplo maestro universal R1–R33."
quality:
  read_time_min: 28
  difficulty: 3
  completeness: 1.00
  prerequisites:
    - Álgebra elemental
    - Geometría analítica básica
---

# 📐 Sistemas de Ecuaciones Lineales 2×2 — Ejemplo Maestro

> [!info] 📋 Ficha de la nota
>
> - **Tema:** interpretación geométrica, clasificación y métodos de resolución de sistemas de ecuaciones lineales 2×2.
> - **Uso:** nota de ejemplo que cumple las reglas R1–R33 de `FORMATO-MAESTRO.md`.
> - **Módulos activos:** `M-TEORIA`, `M-MATEMATICAS`, `M-MERMAID`, `M-DATOS-VISUALES`.
> - **Assets:** 2 diagramas Mermaid (`.mmd` → `.svg`), 1 gráfica de función (`.py` → `.svg`) y 1 captura PNG de una lámina PDF.

---

## 🎯 Introducción

> [!note] 💡 ¿Por qué estudiar un sistema 2×2?
>
> Un sistema de dos ecuaciones lineales con dos incógnitas modela dos restricciones simultáneas sobre las mismas variables. Su solución puede ser un punto, una recta completa o el conjunto vacío; la geometría de las rectas permite anticipar cuál de los tres casos ocurre antes de resolverlo algebraicamente.
>
> **Ejemplo:** si un boleto de adulto cuesta \$5 y uno de niño \$3, vender 200 boletos y recaudar \$760 conduce a un sistema 2×2 con una única solución: 80 adultos y 120 niños.
>
> **Nota:** todo sistema 2×2 puede escribirse en forma matricial $A\mathbf{x}=\mathbf{b}$; esta notación conecta la geometría de las rectas con el determinante y con los métodos de resolución.

---

## 📋 Definiciones Formales

> [!info] 📘 Definición — Sistema de ecuaciones lineales 2×2
>
> Un sistema de ecuaciones lineales 2×2 se escribe como:
>
> $$
> \begin{cases}
> a_1 x + b_1 y = c_1 \\
> a_2 x + b_2 y = c_2
> \end{cases}
> $$
>
> Cada ecuación representa una recta en el plano cartesiano $\mathbb{R}^2$. La solución del sistema es el conjunto de puntos $(x,y)$ que satisface ambas ecuaciones a la vez, es decir, la intersección de las dos rectas.

> [!note] 🧩 Clasificación según el número de soluciones
>
> | Tipo | Condición geométrica | Soluciones | Ejemplo |
> |:---|:---|:---:|:---|
> | Compatible determinado | Rectas secantes | 1 | $x+y=4,\;x-y=2$ |
> | Compatible indeterminado | Rectas coincidentes | Infinitas | $x+y=4,\;2x+2y=8$ |
> | Incompatible | Rectas paralelas | 0 | $x+y=4,\;x+y=7$ |

> [!info] 🧮 Forma matricial y determinante
>
> El sistema se escribe en forma matricial como:
>
> $$
> \begin{pmatrix} a_1 & b_1 \\ a_2 & b_2 \end{pmatrix}
> \begin{pmatrix} x \\ y \end{pmatrix}
> =
> \begin{pmatrix} c_1 \\ c_2 \end{pmatrix}
> $$
>
> El determinante de la matriz de coeficientes es:
>
> $$
> \Delta = \begin{vmatrix} a_1 & b_1 \\ a_2 & b_2 \end{vmatrix} = a_1 b_2 - a_2 b_1
> $$
>
> **Propiedad:** si $\Delta \neq 0$, las rectas tienen pendientes distintas y se cortan en un único punto. Si $\Delta = 0$, las rectas son paralelas o coincidentes.

> [!note] 🧭 Criterio del determinante
>
> | Condición | Coeficientes | Tipo de sistema | Soluciones |
> |:---|:---|:---|:---:|
> | $\Delta \neq 0$ | Filas no proporcionales | Compatible determinado | 1 |
> | $\Delta = 0$ y $(a_1,b_1,c_1)$ proporcional a $(a_2,b_2,c_2)$ | Incluye los términos independientes | Compatible indeterminado | Infinitas |
> | $\Delta = 0$ y términos independientes no proporcionales | Solo los coeficientes son proporcionales | Incompatible | 0 |

> [!tip] 🔑 Idea clave
>
> Dos rectas no paralelas siempre se cortan en un único punto. Si son paralelas y distintas, nunca se cortan; si son la misma recta, comparten infinitos puntos. El determinante detecta el paralelismo; los términos independientes distinguen entre rectas coincidentes y paralelas distintas.

> [!warning] ⚠️ Errores frecuentes
>
> - **Confundir $\Delta = 0$ con «sin solución»:** un determinante nulo también puede producir infinitas soluciones cuando las ecuaciones son proporcionales.
> - **Dividir por cero:** la fórmula de Cramer solo se usa si $\Delta \neq 0$.
> - **Multiplicar solo una parte de la ecuación:** al aplicar el método de reducción, toda la ecuación debe multiplicarse por el mismo factor.
> - **No verificar:** una solución hallada debe sustituirse en **ambas** ecuaciones del sistema original.

---

## 🧮 Métodos de Resolución

> [!info] 📐 Método de sustitución
>
> 1. Despejar una variable de una de las ecuaciones.
> 2. Sustituir la expresión en la otra ecuación.
> 3. Resolver la ecuación de una incógnita.
> 4. Reemplazar el valor obtenido para hallar la otra incógnita.
> 5. Verificar la solución en ambas ecuaciones.
>
> **Ejemplo:** resolver $x + y = 4$, $x - y = 2$. De la primera ecuación, $y = 4 - x$. Sustituyendo en la segunda: $x - (4 - x) = 2$, entonces $2x = 6$, $x = 3$. Luego $y = 4 - 3 = 1$. La solución es $(3, 1)$.
>
> **Verificación:** $3 + 1 = 4$ y $3 - 1 = 2$; ambas ecuaciones se cumplen.

> [!info] 📐 Método de reducción (eliminación)
>
> 1. Multiplicar una o ambas ecuaciones por constantes para que los coeficientes de una variable sean opuestos.
> 2. Sumar las ecuaciones para eliminar esa variable.
> 3. Resolver la ecuación de una incógnita.
> 4. Sustituir el valor en una ecuación original.
> 5. Verificar el resultado en ambas ecuaciones.
>
> **Ejemplo:** con $x + y = 4$ y $x - y = 2$, sumando directamente se elimina $y$: $2x = 6$, $x = 3$. Sustituyendo en la primera ecuación, $3 + y = 4$, y así $y = 1$.

> [!info] 📊 Diagrama — Pasos de la eliminación
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/algebra-u1-01-04-flow.svg]]
>
> **Pie de imagen:**
>
> 1. **Escribir el sistema 2×2:** ordenar las dos ecuaciones con sus incógnitas alineadas.
> 2. **Elegir la variable a eliminar:** elegir $x$ o $y$ según qué coeficientes sean más fáciles de igualar.
> 3. **Multiplicar una o ambas ecuaciones:** buscar coeficientes opuestos para la variable elegida.
> 4. **Sumar o restar para eliminar:** al reducir se obtiene una ecuación con una sola incógnita.
> 5. **Resolver la incógnita restante:** despejar el valor de esa variable.
> 6. **Sustituir en la otra ecuación:** reemplazar el valor hallado para obtener la segunda incógnita.
> 7. **Verificar en ambas ecuaciones:** comprobar que el par ordenado satisface el sistema original.

> [!info] 📐 Regla de Cramer (determinantes)
>
> Si $\Delta \neq 0$, la solución única es:
>
> $$
> x = \frac{\Delta_x}{\Delta}, \qquad y = \frac{\Delta_y}{\Delta}
> $$
>
> con $\Delta_x = c_1 b_2 - c_2 b_1$ y $\Delta_y = a_1 c_2 - a_2 c_1$.
>
> **Ejemplo:** resolver $2x + 3y = 12$, $x - y = 1$. Aquí $\Delta = 2(-1) - 3(1) = -5$, $\Delta_x = 12(-1) - 3(1) = -15$ y $\Delta_y = 2(1) - 1(12) = -10$. Entonces $x = (-15)/(-5) = 3$ y $y = (-10)/(-5) = 2$.
>
> **Verificación:** $2(3) + 3(2) = 12$ y $3 - 2 = 1$; la solución $(3,2)$ es correcta.

> [!note] ⚖️ Comparación de métodos
>
> | Método | Cuándo conviene | Fortaleza | Limitación |
> |:---|:---|:---|:---|
> | Sustitución | Una variable tiene coeficiente 1 o -1 | Directo y fácil de seguir | Puede generar fracciones |
> | Reducción | Coeficientes fáciles de igualar | Elimina una variable con rapidez | Requiere elegir bien el factor |
> | Regla de Cramer | $\Delta \neq 0$ y se quieren fórmulas | Da $x$ e $y$ de forma simétrica | No decide los casos con $\Delta = 0$ |

---

## 🗺️ Diagramas y Gráficas

> [!info] 📊 Diagrama — Clasificación de sistemas 2×2
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/algebra-u1-01-01-flow.svg]]
>
> **Pie de imagen:**
>
> 1. **Sistema 2×2:** dos ecuaciones lineales con dos incógnitas.
> 2. **¿Tiene solución?:** decide si ambas rectas se cortan o si son paralelas distintas.
> 3. **Incompatible:** rectas paralelas, sin ningún punto en común.
> 4. **¿Una o infinitas?:** cuando al menos hay una solución, distingue el punto único de la recta completa.
> 5. **Compatible determinado:** rectas secantes, con una única solución.
> 6. **Compatible indeterminado:** rectas coincidentes, con infinitas soluciones.

> [!info] 📈 Gráfica de función — Intersección de dos rectas
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/algebra-u1-01-02-func.svg]]
>
> **Pie de imagen:**
>
> 1. **Recta azul ($y = 4 - x$):** primera ecuación, $x + y = 4$.
> 2. **Recta verde ($y = x - 2$):** segunda ecuación, $x - y = 2$.
> 3. **Punto rojo $(3, 1)$:** intersección de ambas rectas y solución única del sistema.

> [!info] 🖼️ Lámina de clase — Clasificación y método
>
> ![[../Unidad 0 - Guias y Ejercicios/Archivos/Ejemplo/algebra-u1-01-03-slide-p01.png]]
>
> **Pie de imagen:**
>
> 1. **Forma general:** $a_1x+b_1y=c_1$ y $a_2x+b_2y=c_2$.
> 2. **Solución:** intersección de ambas rectas en el plano.
> 3. **Criterio del determinante:** $\Delta = a_1b_2-a_2b_1$; si $\Delta \neq 0$ hay solución única.
> 4. **Compatible determinado:** rectas secantes, una solución.
> 5. **Compatible indeterminado:** rectas coincidentes, infinitas soluciones.
> 6. **Incompatible:** rectas paralelas, ninguna solución.
>
> **Fuente:** `ejemplo-clase.pdf`, p. 1.

---

## 🌍 Aplicación

> [!example] 🎟️ Venta de boletos
>
> Un teatro vende boletos a **\$5** para adultos y **\$3** para niños. En una función se vendieron **200 boletos** y se recaudaron **\$760**. ¿Cuántos boletos se vendieron de cada tipo?
>
> **Modelo:** sean $a$ los boletos de adulto y $c$ los de niño:
>
> $$
> \begin{cases}
> a + c = 200 \\
> 5a + 3c = 760
> \end{cases}
> $$
>
> **Solución:** de la primera ecuación, $a = 200 - c$. Sustituyendo: $5(200 - c) + 3c = 760$, es decir $1000 - 2c = 760$, de donde $c = 120$ y $a = 80$.
>
> **Verificación:** $80 + 120 = 200$ boletos y $5(80) + 3(120) = 400 + 360 = 760$ dólares. La solución es 80 boletos de adulto y 120 de niño.
>
> **Nota:** el sistema es compatible determinado porque el determinante $\Delta = 1(3) - 5(1) = -2 \neq 0$.

---

## 📝 Ejercicios Propuestos

> [!example] 💪 Ejercicios resueltos
>
> > [!success]- ✅ Caso 1: Compatible determinado
> >
> > Resuelve el sistema $x + y = 4$, $x - y = 2$. Sumando ambas ecuaciones se obtiene $2x = 6$, es decir $x = 3$; sustituyendo en la primera, $y = 1$. La única solución es $(3, 1)$.
> >
> > **Verificación:** $3 + 1 = 4$ y $3 - 1 = 2$.
> >
> > > [!success]- ✅ Caso 2: Incompatible
> > >
> > > Clasifica el sistema $x + y = 4$, $x + y = 7$. Ambas rectas tienen la misma pendiente y distinta ordenada en el origen: son paralelas y el sistema no tiene solución. Además $\Delta = 1(1) - 1(1) = 0$ y los términos independientes no son proporcionales.
> > >
> > > > [!success]- ✅ Caso 3: Compatible indeterminado
> > > >
> > > > Resuelve $x + y = 4$, $2x + 2y = 8$. La segunda ecuación es el doble de la primera, así que ambas representan la misma recta. El conjunto solución es $\{(t, 4 - t) : t \in \mathbb{R}\}$; hay infinitas soluciones.

> [!question] ❓ Ejercicio propuesto
>
> Resuelve por reducción el sistema $3x + 2y = 16$, $x - y = 2$ y clasifícalo. Compara tu resultado con la solución que obtengas por sustitución.
>
> > [!success]- ✅ Solución
> >
> > De $x - y = 2$ se tiene $x = y + 2$. Sustituyendo: $3(y+2) + 2y = 16$, luego $5y = 10$, $y = 2$ y $x = 4$. La solución es $(4, 2)$. Como $\Delta = 3(-1) - 2(1) = -5 \neq 0$, es compatible determinado.

---

## 🎯 Metas de Aprendizaje

> [!note] 📋 Nivel Básico
>
> - [ ] Reconozco la ecuación de una recta en $\mathbb{R}^2$ y su representación gráfica.
> - [ ] Identifico cuándo un sistema 2×2 tiene solución única, infinitas soluciones o ninguna.

> [!note] 📋 Nivel Intermedio
>
> - [ ] Clasifico un sistema 2×2 comparando pendientes, ordenadas y el determinante $\Delta$.
> - [ ] Resuelvo sistemas 2×2 por sustitución, reducción y regla de Cramer.

> [!note] 📋 Nivel Avanzado
>
> - [ ] Escribo un sistema 2×2 en forma matricial y justifico la condición $\Delta \neq 0$.
> - [ ] Modelo un problema verbal con dos variables y verifico la solución en el contexto.

---

## 📚 Referencias

> [!info] 📚 Fuentes consultadas
>
> - [MIT OpenCourseWare — Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
> - [Khan Academy — Systems of equations](https://www.khanacademy.org/math/algebra/x2f8bb11595b61c86:systems-of-equations)
> - [3Blue1Brown — Essence of linear algebra](https://www.3blue1brown.com/topics/linear-algebra)

---

## 🔁 Repaso SR (flashcards)

#flashcards/algebra-u1

> [!note] 🧠 Repasa con Spaced Repetition
>
> - **Sistema compatible determinado**::Tiene exactamente una solución; geométricamente las rectas son secantes y $\Delta \neq 0$. <!--SR:!2027-02-15,1,250-->
> - **Sistema incompatible**::No tiene solución; geométricamente las rectas son paralelas distintas y $\Delta = 0$ con términos independientes no proporcionales. <!--SR:!2027-02-15,3,270-->
> - **Sistema compatible indeterminado**::Tiene infinitas soluciones; geométricamente las rectas son coincidentes y las ecuaciones son proporcionales. <!--SR:!2027-02-15,5,230-->
> - **Determinante 2×2**::$\Delta = a_1b_2 - a_2b_1$; si $\Delta \neq 0$ el sistema tiene solución única. <!--SR:!2027-02-15,7,260-->
> - **Regla de Cramer**::$x = \Delta_x / \Delta$ y $y = \Delta_y / \Delta$, válida solo cuando $\Delta \neq 0$. <!--SR:!2027-02-15,9,240-->

---

## 🔗 Conexiones

> [!note] 🔗 Conexiones tipadas
>
> - [[FORMATO-MAESTRO|tipo:referencia|Contrato maestro universal R1–R33]]
> - [[FORMATO-ALGEBRA|tipo:referencia|Contrato específico de Álgebra Lineal]]
> - [[FORMATO-CYSOC|tipo:ver_también|Contrato hermano con herencia del maestro]]

---

## 🔗 Seguir estudiando

> [!tip] 🚀 Siguientes pasos
>
> - [[FORMATO-ALGEBRA|tipo:ampliación|Criterios de clasificación de Álgebra Lineal]]

---

**Tags:** #MATG1049 #algebra-lineal #unidad1 #sel #ejemplo-maestro
