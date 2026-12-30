---
dg-publish: true
tags: [FISG1001, unidad1, cinematica, graficos, mru, mrua]
---

# 📊 Problemas de Gráficos (x-t, v-t, a-t)

## 🎯 Introducción

> [!info] 💡 ¿Por Qué los Gráficos Cinemáticos Son Fundamentales?
>
> Los gráficos de posición-tiempo, velocidad-tiempo y aceleración-tiempo permiten visualizar el movimiento completo sin resolver ecuaciones. La pendiente del x-t da la velocidad, la del v-t da la aceleración, y el área bajo v-t da el desplazamiento. Esta nota enseña a leer, construir y convertir entre los tres tipos de gráficos para resolver cualquier problema de cinemática.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Gráficos_(x-t,_v-t,_a-t)_01.svg]]
>
> **Se lee así:** el diagrama muestra las relaciones entre los tres gráficos: x-t (pendiente = v), v-t (pendiente = a, área = Δx), a-t (área = Δv).

---

## 📋 Definiciones Formales

### 1️⃣ Gráfico Posición-Tiempo (x-t)

> [!note] 📋 Definición — Gráfico x-t
>
> El **gráfico posición-tiempo** representa la posición $x$ en el eje vertical y el tiempo $t$ en el horizontal.
>
> - **Pendiente** en un punto = velocidad instantánea $v = \frac{dx}{dt}$
> - **Pendiente media** entre dos puntos = velocidad promedio $\bar{v} = \frac{\Delta x}{\Delta t}$
> - **Curvatura** indica aceleración: recta = $a=0$, parábola = $a$ constante
>
> **Formas típicas:**
> - Línea horizontal → Reposo ($v=0, a=0$)
> - Recta inclinada → MRU ($v$ constante, $a=0$)
> - Parábola → MRUA ($a$ constante)
> - Curva compleja → Aceleración variable
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Gráficos_(x-t,_v-t,_a-t)_01.svg]]
>
> **Se lee así:** el diagrama muestra que la pendiente de la curva x-t en cualquier punto es la velocidad instantánea; una parábola indica aceleración constante.

### 2️⃣ Gráfico Velocidad-Tiempo (v-t)

> [!note] 📋 Definición — Gráfico v-t
>
> El **gráfico velocidad-tiempo** representa la velocidad $v$ en el eje vertical y el tiempo $t$ en el horizontal.
>
> - **Pendiente** = aceleración $a = \frac{dv}{dt}$
> - **Área bajo la curva** = desplazamiento $\Delta x = \int v\,dt$
> - **Área signada**: positiva = avance, negativa = retroceso
>
> **Formas típicas:**
> - Línea horizontal → MRU ($a=0$)
> - Recta inclinada → MRUA ($a$ constante)
> - Pendiente positiva → Aceleración
> - Pendiente negativa → Desaceleración
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Gráficos_(x-t,_v-t,_a-t)_01.svg]]
>
> **Se lee así:** el diagrama muestra que el área bajo la curva v-t (integral) es el desplazamiento, y la pendiente es la aceleración.

### 3️⃣ Gráfico Aceleración-Tiempo (a-t)

> [!note] 📋 Definición — Gráfico a-t
>
> El **gráfico aceleración-tiempo** representa la aceleración $a$ en el eje vertical y el tiempo $t$ en el horizontal.
>
> - **Área bajo la curva** = cambio de velocidad $\Delta v = \int a\,dt$
> - **Valor constante** → Aceleración uniforme
> - **Línea en $a=0$** → Velocidad constante (MRU)
>
> **Formas típicas:**
> - $a=0$ → Velocidad constante
> - $a=$ constante $>0$ → Aceleración uniforme
> - $a=$ constante $<0$ → Desaceleración uniforme
> - $a$ variable → Movimiento con aceleración variable
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Gráficos_(x-t,_v-t,_a-t)_01.svg]]
>
> **Se lee así:** el diagrama muestra que el área bajo a-t da el cambio de velocidad; integrando dos veces se obtiene la posición.

---

## 📝 Ejercicios Propuestos

### ✏️ Ejercicio 1 — Análisis de Gráfico x-t

> [!example] 📋 Planteamiento
>
> Un corredor se mueve según un gráfico x-t con tres tramos: (0-2s) recta subiendo 10 m, (2-4s) horizontal, (4-6s) recta bajando 10 m. Determinar: a) velocidad en cada tramo, b) velocidad promedio total, c) desplazamiento total.
>
> **Datos:** Tramo 1: $\Delta x = 10$ m, $\Delta t = 2$ s; Tramo 2: $\Delta x = 0$, $\Delta t = 2$ s; Tramo 3: $\Delta x = -10$ m, $\Delta t = 2$ s
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Velocidades por pendiente: Tramo 1: $v_1 = 10/2 = 5$ m/s; Tramo 2: $v_2 = 0$ m/s (reposo); Tramo 3: $v_3 = -10/2 = -5$ m/s
> >
> > **Paso 2:** Desplazamiento total: $\Delta x_{total} = 10 + 0 - 10 = 0$ m
> >
> > **Paso 3:** Velocidad promedio: $\bar{v} = \Delta x_{total} / \Delta t_{total} = 0 / 6 = 0$ m/s
> >
> > **Respuesta:** a) 5, 0, -5 m/s; b) 0 m/s; c) 0 m (regresa al origen)

### ✏️ Ejercicio 2 — De v-t a x-t

> [!example] 📋 Planteamiento
>
> Dado un gráfico v-t donde un objeto acelera uniformemente desde reposo hasta 20 m/s en 4 s, construir el gráfico x-t correspondiente.
>
> **Datos:** $v_0 = 0$, $v_f = 20$ m/s, $t = 4$ s
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Aceleración: $a = (20-0)/4 = 5$ m/s²
> >
> > **Paso 2:** Ecuación de posición: $x(t) = \frac{1}{2}at^2 = 2.5t^2$
> >
> > **Paso 3:** Puntos clave: $t=0 \to x=0$; $t=2 \to x=10$ m; $t=4 \to x=40$ m
> >
> > **Paso 4:** El x-t es una parábola abriéndose hacia arriba
> >
> > **Respuesta:** Gráfico x-t parabólico con vértice en origen, pasando por (2,10) y (4,40)

### ✏️ Ejercicio 3 — Análisis Completo con Derivadas

> [!example] 📋 Planteamiento
>
> Un objeto tiene movimiento $x(t) = 2t^3 - 6t^2 + 4t + 1$ para $t \in [0,3]$ s. Construir gráficos v-t y a-t, y encontrar puntos críticos.
>
> **Datos:** $x(t) = 2t^3 - 6t^2 + 4t + 1$
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Velocidad: $v(t) = dx/dt = 6t^2 - 12t + 4$
> >
> > **Paso 2:** Aceleración: $a(t) = dv/dt = 12t - 12$
> >
> > **Paso 3:** $v=0$ en $6t^2-12t+4=0 \Rightarrow t \approx 0.4$ s y $t \approx 1.6$ s (cambios de sentido)
> >
> > **Paso 4:** $a=0$ en $12t-12=0 \Rightarrow t=1$ s (punto de inflexión en x-t)
> >
> > **Respuesta:** v-t parabólica, a-t recta; cambios de sentido en $t\approx0.4, 1.6$ s

### ✏️ Ejercicio 4 — Frenado con Áreas

> [!example] 📋 Planteamiento
>
> Un auto frena con desaceleración constante desde 25 m/s hasta 0 en 5 s. Calcular la distancia de frenado usando el área del gráfico v-t.
>
> **Datos:** $v_0 = 25$ m/s, $v_f = 0$, $t = 5$ s
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** El v-t es un triángulo: base = 5 s, altura = 25 m/s
> >
> > **Paso 2:** Área (desplazamiento) = $\frac{1}{2} \times 5 \times 25 = 62.5$ m
> >
> > **Paso 3:** Verificación: $a = -5$ m/s², $x = v_0t + \frac{1}{2}at^2 = 125 - 62.5 = 62.5$ m
> >
> > **Respuesta:** Distancia de frenado = 62.5 m

---

## 🎯 Metas de Aprendizaje

> [!note] 📋 Nivel Básico
>
> - [ ] Identifico MRU, MRUA y reposo en gráficos x-t, v-t, a-t.
> - [ ] Calculo velocidad como pendiente del x-t y aceleración como pendiente del v-t.
> - [ ] Calculo desplazamiento como área bajo v-t.

> [!note] 📋 Nivel Intermedio
>
> - [ ] Convierto entre los tres tipos de gráficos (x-t ↔ v-t ↔ a-t).
> - [ ] Resuelvo problemas combinando pendientes y áreas.
> - [ ] Analizo cambios de sentido y puntos de inflexión.

> [!note] 📋 Nivel Avanzado
>
> - [ ] Derivo e integro funciones de movimiento para construir gráficos.
> - [ ] Analizo movimiento con aceleración variable usando cálculo.

---

## 📚 Referencias

> [!quote] 📖 Fuentes Consultadas
>
> - J. Serway, R. Jewett, *Física para Ciencias e Ingeniería*, cap. 2 «Movimiento en una dimensión».
> - Apuntes del curso FISG1001 «Física Mecánica», ESPOL.
> - Diagramas de la materia (`Unidad 0 - Guias y Ejercicios/Diagramas/`).

---

## 🔁 Repaso SR (flashcards)

#flashcards/fisica-u1

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Qué representa la pendiente del gráfico x-t?::La velocidad instantánea $v = dx/dt$.
> - ¿Qué representa el área bajo el gráfico v-t?::El desplazamiento $\Delta x = \int v\,dt$.
> - ¿Qué representa la pendiente del gráfico v-t?::La aceleración $a = dv/dt$.
> - ¿Qué representa el área bajo el gráfico a-t?::El cambio de velocidad $\Delta v = \int a\,dt$.
> - ¿Cómo es el x-t en MRU?::Recta inclinada (velocidad constante, pendiente constante).

---

## 🔗 Conexiones

> [!quote] 🔗 Notas Relacionadas
>
> - [[Cinemática Traslacional]] — ecuaciones fundamentales.
> - [[Problemas de Tiempo-Distancia]] — aplicación práctica de áreas.
> - [[Practica de Velocidad Instantánea]] - medición experimental.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - [[Cinemática Rotacional]] — gráficos angulares θ-t, ω-t, α-t.
> - [[Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Gráficos_(x-t,_v-t,_a-t)_01.svg]] — diagrama de relaciones entre gráficos para repasar.
> - Repaso: vuelve a las definiciones formales antes de los ejercicios.

---

**Tags:** #FISG1001 #unidad1 #cinematica #graficos #mru #mrua
