---
dg-publish: true
tags: [FISG1001, unidad1, cinematica, rotacion, graficos, angular]
---

# 📈 Problemas con Gráficas Angulares (θ-t, ω-t, α-t)

## 🎯 Introducción

> [!info] 💡 ¿Por Qué las Gráficas Angulares Son Fundamentales?
>
> Las gráficas angulares (θ-t, ω-t, α-t) son el espejo exacto de las lineales (x-t, v-t, a-t) pero para rotación. La pendiente del θ-t da ω, la del ω-t da α, y el área bajo ω-t da Δθ. Esta nota enseña a leer, construir y convertir entre las tres gráficas angulares para analizar cualquier movimiento rotacional.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_Gráficas_Angulares_(θ-t,_ω-t,_α-t)_01.svg]]
>
> **Se lee así:** el diagrama muestra las relaciones entre las tres gráficas angulares: θ-t (pendiente = ω), ω-t (pendiente = α, área = Δθ), α-t (área = Δω).

---

## 📋 Definiciones Formales

### 1️⃣ Gráfica Posición Angular-Tiempo (θ-t)

> [!note] 📋 Definición — Gráfica θ-t
>
> La **gráfica posición angular-tiempo** representa la posición angular θ en el eje vertical y el tiempo t en el horizontal.
>
> - **Pendiente** en un punto = velocidad angular instantánea ω = dθ/dt
> - **Pendiente media** entre dos puntos = velocidad angular promedio ω̄ = Δθ/Δt
> - **Curvatura** indica aceleración angular: recta = α=0, parábola = α constante
>
> **Formas típicas:**
> - Línea horizontal → Reposo rotacional (ω=0, α=0)
> - Recta inclinada → Rotación uniforme (ω constante, α=0)
> - Parábola → Rotación uniformemente acelerada (α constante)
> - Curva compleja → Aceleración angular variable
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_Gráficas_Angulares_(θ-t,_ω-t,_α-t)_01.svg]]
>
> **Se lee así:** el diagrama muestra que la pendiente de la curva θ-t en cualquier punto es la velocidad angular instantánea; una parábola indica aceleración angular constante.

### 2️⃣ Gráfica Velocidad Angular-Tiempo (ω-t)

> [!note] 📋 Definición — Gráfica ω-t
>
> La **gráfica velocidad angular-tiempo** representa la velocidad angular ω en el eje vertical y el tiempo t en el horizontal.
>
> - **Pendiente** = aceleración angular α = dω/dt
> - **Área bajo la curva** = desplazamiento angular Δθ = ∫ ω dt
> - **Área signada**: positiva = antihorario, negativa = horario
>
> **Formas típicas:**
> - Línea horizontal → Rotación uniforme (α=0)
> - Recta inclinada → Rotación uniformemente acelerada (α constante)
> - Pendiente positiva → Aceleración angular
> - Pendiente negativa → Desaceleración angular
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_Gráficas_Angulares_(θ-t,_ω-t,_α-t)_01.svg]]
>
> **Se lee así:** el diagrama muestra que el área bajo la curva ω-t (integral) es el desplazamiento angular, y la pendiente es la aceleración angular.

### 3️⃣ Gráfica Aceleración Angular-Tiempo (α-t)

> [!note] 📋 Definición — Gráfica α-t
>
> La **gráfica aceleración angular-tiempo** representa la aceleración angular α en el eje vertical y el tiempo t en el horizontal.
>
> - **Área bajo la curva** = cambio de velocidad angular Δω = ∫ α dt
> - **Valor constante** → Aceleración angular uniforme
> - **Línea en α=0** → Velocidad angular constante (rotación uniforme)
>
> **Formas típicas:**
> - α=0 → Velocidad angular constante
> - α= constante >0 → Aceleración angular uniforme
> - α= constante <0 → Desaceleración angular uniforme
> - α variable → Rotación con aceleración angular variable
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_Gráficas_Angulares_(θ-t,_ω-t,_α-t)_01.svg]]
>
> **Se lee así:** el diagrama muestra que el área bajo α-t da el cambio de velocidad angular; integrando dos veces se obtiene la posición angular.

---

## 📝 Ejercicios Propuestos

### ✏️ Ejercicio 1 — Análisis de Gráfica θ-t

> [!example] 📋 Planteamiento
>
> Una rueda de la fortuna gira según una gráfica θ-t con tres tramos: (0-3s) recta subiendo π rad, (3-6s) horizontal, (6-9s) recta bajando π rad. Determinar: a) velocidad angular en cada tramo, b) velocidad angular promedio total, c) desplazamiento angular total.
>
> **Datos:** Tramo 1: Δθ = π rad, Δt = 3s; Tramo 2: Δθ = 0, Δt = 3s; Tramo 3: Δθ = −π rad, Δt = 3s
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Velocidades por pendiente: Tramo 1: ω₁ = π/3 = 1.05 rad/s; Tramo 2: ω₂ = 0 rad/s (reposo); Tramo 3: ω₃ = −π/3 = −1.05 rad/s (inverso)
> >
> > **Paso 2:** Desplazamiento total: Δθ_total = π + 0 − π = 0 rad
> >
> > **Paso 3:** Velocidad promedio: ω̄ = Δθ_total / Δt_total = 0 / 9 = 0 rad/s
> >
> > **Respuesta:** a) 1.05, 0, −1.05 rad/s; b) 0 rad/s; c) 0 rad (regresa a posición inicial)

### ✏️ Ejercicio 2 — De ω-t a θ-t

> [!example] 📋 Planteamiento
>
> Dado un gráfico ω-t donde un motor acelera uniformemente desde reposo hasta 60 rad/s en 5 s, construir el gráfico θ-t correspondiente.
>
> **Datos:** ω₀ = 0 rad/s, ω_f = 60 rad/s, t = 5 s
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Aceleración angular: α = (60−0)/5 = 12 rad/s²
> >
> > **Paso 2:** Ecuación de posición angular: θ(t) = ½αt² = 6t²
> >
> > **Paso 3:** Puntos clave: t=0 → θ=0; t=2.5 → θ=37.5 rad; t=5 → θ=150 rad
> >
> > **Paso 4:** El θ-t es una parábola abriéndose hacia arriba
> >
> > **Respuesta:** Gráfico θ-t parabólico con vértice en origen, pasando por (2.5, 37.5) y (5, 150)

### ✏️ Ejercicio 3 — Análisis Rotacional Completo con Derivadas

> [!example] 📋 Planteamiento
>
> Un disco tiene movimiento rotacional θ(t) = t³ − 3t² + 2t + 5. Construir gráficas ω-t y α-t para t ∈ [0,4]s.
>
> **Datos:** θ(t) = t³ − 3t² + 2t + 5
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Velocidad angular: ω(t) = dθ/dt = 3t² − 6t + 2
> >
> > **Paso 2:** Aceleración angular: α(t) = dω/dt = 6t − 6
> >
> > **Paso 3:** ω=0 en 3t²−6t+2=0 → t ≈ 0.42s y 1.58s (cambios de sentido)
> >
> > **Paso 4:** α=0 en 6t−6=0 → t=1s (punto de inflexión en θ-t)
> >
> > **Respuesta:** ω-t parabólica, α-t recta; cambios de sentido en t≈0.42, 1.58s

### ✏️ Ejercicio 4 — Frenado Rotacional con Áreas

> [!example] 📋 Planteamiento
>
> Un volante frena con desaceleración angular constante desde 40 rad/s hasta 0 en 8 s. Calcular el desplazamiento angular total usando el área del gráfico ω-t.
>
> **Datos:** ω₀ = 40 rad/s, ω_f = 0, t = 8 s
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** El ω-t es un triángulo: base = 8 s, altura = 40 rad/s
> >
> > **Paso 2:** Área (desplazamiento angular) = ½ × 8 × 40 = 160 rad
> >
> > **Paso 3:** Verificación: α = −5 rad/s², θ = ω₀t + ½αt² = 320 − 160 = 160 rad
> >
> > **Respuesta:** Desplazamiento angular = 160 rad ≈ 25.5 revoluciones

---

## 🎯 Metas de Aprendizaje

> [!note] 📋 Nivel Básico
>
> - [ ] Identifico rotación uniforme, uniformemente acelerada y reposo en θ-t, ω-t, α-t.
> - [ ] Calculo ω como pendiente del θ-t y α como pendiente del ω-t.
> - [ ] Calculo Δθ como área bajo ω-t y Δω como área bajo α-t.

> [!note] 📋 Nivel Intermedio
>
> - [ ] Convierto entre las tres gráficas angulares (θ-t ↔ ω-t ↔ α-t).
> - [ ] Resuelvo problemas combinando pendientes y áreas con unidades angulares.
> - [ ] Analizo cambios de sentido de rotación (ω cruza cero).

> [!note] 📋 Nivel Avanzado
>
> - [ ] Derivo e integro funciones de movimiento angular para construir gráficas.
> - [ ] Analizo rotación con aceleración angular variable usando cálculo.

---

## 📚 Referencias

> [!quote] 📖 Fuentes Consultadas
>
> - J. Serway, R. Jewett, *Física para Ciencias e Ingeniería*, cap. 10 «Rotación de un cuerpo rígido».
> - Apuntes del curso FISG1001 «Física Mecánica», ESPOL.
> - Diagramas de la materia (`Unidad 0 - Guias y Ejercicios/Diagramas/`).

---

## 🔁 Repaso SR (flashcards)

#flashcards/fisica-u1

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Qué representa la pendiente del gráfico θ-t?::La velocidad angular instantánea ω = dθ/dt.
> - ¿Qué representa el área bajo el gráfico ω-t?::El desplazamiento angular Δθ = ∫ ω dt.
> - ¿Qué representa la pendiente del gráfico ω-t?::La aceleración angular α = dω/dt.
> - ¿Qué representa el área bajo el gráfico α-t?::El cambio de velocidad angular Δω = ∫ α dt.
> - ¿Cómo es el θ-t en rotación uniforme?::Recta inclinada (velocidad angular constante, pendiente constante).

---

## 🔗 Conexiones

> [!quote] 🔗 Notas Relacionadas
>
> - [[Cinemática Rotacional]] — ecuaciones fundamentales de rotación.
> - [[Problemas de Revoluciones, Ángulos y Tiempo]] — magnitudes angulares básicas.
> - [[Problemas de Gráficos (x-t, v-t, a-t)]] — analogía con gráficas lineales.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - [[Problemas con Aceleraciones (Tangencial y Centrípeta)]] — componentes de aceleración.
> - [[Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_Gráficas_Angulares_(θ-t,_ω-t,_α-t)_01.svg]] — diagrama de relaciones entre gráficas angulares para repasar visualmente.
> - Repaso: vuelve a las definiciones formales antes de los ejercicios.

---

**Tags:** #FISG1001 #unidad1 #cinematica #rotacion #graficos #angular
