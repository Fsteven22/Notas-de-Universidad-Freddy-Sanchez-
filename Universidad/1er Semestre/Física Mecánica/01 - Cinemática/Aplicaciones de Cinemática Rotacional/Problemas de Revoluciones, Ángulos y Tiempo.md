---
dg-publish: true
tags: [FISG1001, unidad1, cinematica, rotacion, angular, revoluciones]
---

# 🌀 Problemas de Revoluciones, Ángulos y Tiempo

## 🎯 Introducción

> [!info] 💡 ¿Por Qué Dominar Revoluciones, Ángulos y Tiempo?
>
> Toda rotación —desde un disco duro hasta la Tierra— se describe con tres magnitudes fundamentales: el ángulo barrido (θ), la velocidad angular (ω) y el tiempo (t). Saber convertir entre revoluciones, radianes y grados, y aplicar las ecuaciones cinemáticas rotacionales, es la base para resolver cualquier problema de cinemática rotacional y entender la dinámica que viene después.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Revoluciones,_Ángulos_y_Tiempo_01.svg]]
>
> **Se lee así:** el diagrama muestra la cadena de conversión: revoluciones → ángulo en radianes → velocidad angular → aceleración angular → periodo.

---

## 📋 Definiciones Formales

### 1️⃣ Magnitudes Angulares Fundamentales

> [!note] 📋 Definición — Desplazamiento Angular (θ)
>
> El **desplazamiento angular** es el ángulo barrido por un radio vector durante la rotación.
>
> - **Unidades:** radianes (rad), grados (°), revoluciones (rev)
> - **Conversiones:** 1 rev = 2π rad = 360°; 1° = π/180 rad
> - **Arco:** s = rθ (θ en radianes)
> - **Signo:** + antihorario, − horario
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Revoluciones,_Ángulos_y_Tiempo_01.svg]]
>
> **Se lee así:** el diagrama muestra que una revolución completa corresponde a 2π radianes, y que el arco recorrido es proporcional al radio y al ángulo en radianes.

### 2️⃣ Velocidad Angular (ω) y Periodo (T)

> [!note] 📋 Definición — Velocidad Angular y Periodo
>
> La **velocidad angular** es la rapidez de cambio del desplazamiento angular: ω = dθ/dt = Δθ/Δt. El **periodo** es el tiempo de una revolución completa: T = 2π/ω = 1/f.
>
> - **Unidades:** rad/s, rpm (rev/min), Hz
> - **Conversiones:** 1 rpm = π/30 rad/s ≈ 0.1047 rad/s; 1 Hz = 2π rad/s = 60 rpm
> - **Relación lineal:** v = rω
> - **Frecuencia:** f = ω/2π
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Revoluciones,_Ángulos_y_Tiempo_01.svg]]
>
> **Se lee así:** el diagrama muestra que ω y T son inversamente proporcionales: a mayor velocidad angular, menor periodo.

### 3️⃣ Aceleración Angular (α) y Ecuaciones Cinemáticas

> [!note] 📋 Definición — Aceleración Angular y Ecuaciones
>
> La **aceleración angular** es la rapidez de cambio de la velocidad angular: α = dω/dt = Δω/Δt. Para α constante, se aplican las ecuaciones cinemáticas rotacionales (análogas a las lineales).
>
> - **Ecuaciones para α constante:**
>   - ω = ω₀ + αt
>   - θ = ω₀t + ½αt²
>   - ω² = ω₀² + 2αθ
> - **Signo:** α > 0 acelera, α < 0 frena, α = 0 uniforme
> - **Aceleración tangencial:** a_t = rα
> - **Aceleración centrípeta:** a_c = rω²
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Revoluciones,_Ángulos_y_Tiempo_01.svg]]
>
> **Se lee así:** el diagrama muestra que las ecuaciones rotacionales tienen la misma estructura que las lineales, reemplazando x→θ, v→ω, a→α.

---

## 📝 Ejercicios Propuestos

### ✏️ Ejercicio 1 — Conversiones y Movimiento Uniforme

> [!example] 📋 Planteamiento
>
> Un motor gira a 3600 rpm durante 2.5 minutos. Calcular: a) velocidad angular en rad/s, b) número total de revoluciones, c) desplazamiento angular total en radianes.
>
> **Datos:** ω = 3600 rpm, t = 2.5 min = 150 s
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** ω en rad/s: 3600 × (π/30) = 377 rad/s
> >
> > **Paso 2:** Revoluciones: N = 3600 rpm × 2.5 min = 9000 rev
> >
> > **Paso 3:** Desplazamiento: θ = ωt = 377 × 150 = 56,550 rad (verificación: 9000 × 2π = 56,549 rad)
> >
> > **Respuesta:** a) 377 rad/s, b) 9000 rev, c) 56,550 rad

### ✏️ Ejercicio 2 — Rotación Uniformemente Acelerada

> [!example] 📋 Planteamiento
>
> Una rueda parte del reposo y alcanza 240 rpm en 8 s con aceleración constante. Determinar: a) aceleración angular, b) desplazamiento angular, c) número de revoluciones completadas.
>
> **Datos:** ω₀ = 0, ω_f = 240 rpm = 25.13 rad/s, t = 8 s
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** α = (ω_f − ω₀)/t = 25.13/8 = 3.14 rad/s²
> >
> > **Paso 2:** θ = ω₀t + ½αt² = 0 + ½(3.14)(8²) = 100.5 rad
> >
> > **Paso 3:** Revoluciones: N = θ/(2π) = 100.5/(2π) = 16 rev
> >
> > **Respuesta:** a) 3.14 rad/s², b) 100.5 rad, c) 16 rev

### ✏️ Ejercicio 3 — Frenado Rotacional

> [!example] 📋 Planteamiento
>
> Un ventilador gira a 900 rpm y se detiene en 15 s por fricción. Calcular: a) aceleración angular de frenado, b) ángulo total girado, c) revoluciones antes de detenerse.
>
> **Datos:** ω₀ = 900 rpm = 94.25 rad/s, ω_f = 0, t = 15 s
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** α = (0 − 94.25)/15 = −6.28 rad/s²
> >
> > **Paso 2:** θ = ω₀t + ½αt² = 94.25(15) + ½(−6.28)(15²) = 1413.75 − 706.5 = 707.25 rad
> >
> > **Paso 3:** N = 707.25/(2π) = 112.5 rev
> >
> > **Respuesta:** a) −6.28 rad/s², b) 707.25 rad, c) 112.5 rev

### ✏️ Ejercicio 4 — Conversión de Velocidad Lineal

> [!example] 📋 Planteamiento
>
> Un auto viaja a 72 km/h. Sus ruedas tienen radio 0.3 m. Calcular: a) velocidad angular de las ruedas en rad/s, b) frecuencia de giro en rpm.
>
> **Datos:** v = 72 km/h = 20 m/s, r = 0.3 m
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** ω = v/r = 20/0.3 = 66.67 rad/s
> >
> > **Paso 2:** f = ω/(2π) = 66.67/(2π) = 10.61 Hz
> >
> > **Paso 3:** rpm = f × 60 = 10.61 × 60 = 636.6 rpm
> >
> > **Respuesta:** a) 66.67 rad/s, b) 637 rpm

---

## 🎯 Metas de Aprendizaje

> [!note] 📋 Nivel Básico
>
> - [ ] Convierto entre revoluciones, radianes, grados, rpm y rad/s.
> - [ ] Aplico ω = θ/t y T = 2π/ω en rotación uniforme.
> - [ ] Identifico α > 0 (acelera), α < 0 (frena), α = 0 (uniforme).

> [!note] 📋 Nivel Intermedio
>
> - [ ] Resuelvo rotación uniformemente acelerada con las 3 ecuaciones cinemáticas.
> - [ ] Conecto magnitudes lineales y angulares: v = rω, a_t = rα, s = rθ.
> - [ ] Resuelvo problemas de frenado y arranque rotacional.

> [!note] 📋 Nivel Avanzado
>
> - [ ] Analizo movimiento periódico y oscilatorio angular.
> - [ ] Resuelvo problemas combinados de traslación y rotación (rodadura).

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
> - ¿Cuántos radianes hay en una revolución?::2π rad = 360° = 1 rev.
> - ¿Cómo se convierte rpm a rad/s?::Multiplicar por π/30 ≈ 0.1047.
> - ¿Cuál es la relación entre velocidad lineal y angular?::v = rω (r = radio).
> - ¿Cuáles son las ecuaciones cinemáticas rotacionales?::ω = ω₀ + αt; θ = ω₀t + ½αt²; ω² = ω₀² + 2αθ.
> - ¿Qué es el periodo T?::Tiempo de una revolución: T = 2π/ω = 1/f.

---

## 🔗 Conexiones

> [!quote] 🔗 Notas Relacionadas
>
> - [[Cinemática Rotacional]] — fundamentos teóricos.
> - [[Problemas con Gráficas Angulares (θ-t, ω-t, α-t)]] — análisis gráfico.
> - [[Problemas de Engranajes, Poleas y Transmisión de Movimiento]] — sistemas acoplados.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - [[Problemas con Aceleraciones (Tangencial y Centrípeta)]] — componentes de la aceleración.
> - [[Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Revoluciones,_Ángulos_y_Tiempo_01.svg]] — diagrama de conversiones para repasar visualmente.
> - Repaso: vuelve a las definiciones formales antes de los ejercicios.

---

**Tags:** #FISG1001 #unidad1 #cinematica #rotacion #angular #revoluciones
