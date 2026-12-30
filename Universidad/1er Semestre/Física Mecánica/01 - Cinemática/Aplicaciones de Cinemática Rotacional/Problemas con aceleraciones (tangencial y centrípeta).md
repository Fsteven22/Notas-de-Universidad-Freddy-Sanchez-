---
dg-publish: true
tags: [FISG1001, unidad1, cinematica, rotacion, aceleracion, tangencial, centripeta]
---

# 🎯 Problemas con Aceleraciones (Tangencial y Centrípeta)

## 🎯 Introducción

> [!info] 💡 ¿Por Qué Descomponer la Aceleración en Circular?
>
> En todo movimiento circular hay dos aceleraciones simultáneas: la **tangencial** (cambia la rapidez) y la **centrípeta** (cambia la dirección, siempre hacia el centro). La aceleración total es su suma vectorial. Entender esto es clave para analizar ruedas, satélites, centrifugadoras y cualquier sistema rotacional.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_aceleraciones_(tangencial_y_centrípeta)_01.svg]]
>
> **Se lee así:** el diagrama muestra que la aceleración total es la suma vectorial de a_t (tangente al círculo) y a_c (hacia el centro); su magnitud es √(a_t² + a_c²).

---

## 📋 Definiciones Formales

### 1️⃣ Aceleración Tangencial (a_t)

> [!note] 📋 Definición — Aceleración Tangencial
>
> La **aceleración tangencial** es la componente de la aceleración que cambia la **magnitud** de la velocidad. Es paralela a la trayectoria.
>
> - **Fórmula:** a_t = α × r = dv/dt
> - **Signo:** a_t > 0 acelera, a_t < 0 frena, a_t = 0 velocidad constante
> - **Unidades:** m/s²
> - **Relación angular:** α = a_t / r
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_aceleraciones_(tangencial_y_centrípeta)_01.svg]]
>
> **Se lee así:** el diagrama muestra a_t tangente al círculo; es la proyección de la aceleración total sobre la dirección del movimiento.

### 2️⃣ Aceleración Centrípeta (a_c)

> [!note] 📋 Definición — Aceleración Centrípeta
>
> La **aceleración centrípeta** (o normal) es la componente que cambia la **dirección** de la velocidad, siempre dirigida hacia el centro de curvatura. Existe en TODO movimiento circular, incluso uniforme.
>
> - **Fórmulas equivalentes:** a_c = v²/r = ω²r = vω = 4π²r/T²
> - **Dirección:** perpendicular a la velocidad, hacia el centro
> - **Independiente** de a_t (existe aunque ω sea constante)
> - **Unidades:** m/s²
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_aceleraciones_(tangencial_y_centrípeta)_01.svg]]
>
> **Se lee así:** el diagrama muestra a_c radial hacia el centro; es la responsable de curvar la trayectoria.

### 3️⃣ Aceleración Total (a)

> [!note] 📋 Definición — Aceleración Total
>
> La **aceleración total** es la suma vectorial de las componentes tangencial y centrípeta. Son perpendiculares entre sí.
>
> - **Magnitud:** |a| = √(a_t² + a_c²)
> - **Ángulo con radial:** θ = arctan(a_t / a_c)
> - **Casos especiales:**
>   - MCU: a_t = 0, |a| = a_c
>   - Arranque desde reposo: a_c = 0 (inicialmente), |a| = a_t
>   - General: a_t ≠ 0, a_c ≠ 0
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_aceleraciones_(tangencial_y_centrípeta)_01.svg]]
>
> **Se lee así:** el diagrama muestra que a_t y a_c son perpendiculares; la resultante forma un ángulo θ con la radial.

---

## 📝 Ejercicios Propuestos

### ✏️ Ejercicio 1 — Rueda que Acelera

> [!example] 📋 Planteamiento
>
> Una rueda de radio 0.3 m acelera desde reposo con α = 2 rad/s². Determinar las aceleraciones tangencial, centrípeta y total de un punto en el borde cuando t = 3 s.
>
> **Datos:** r = 0.3 m, α = 2 rad/s², t = 3 s, ω₀ = 0
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Velocidad angular: ω = ω₀ + αt = 0 + 2(3) = 6 rad/s
> >
> > **Paso 2:** Aceleración tangencial: a_t = α × r = 2 × 0.3 = 0.6 m/s²
> >
> > **Paso 3:** Aceleración centrípeta: a_c = ω²r = 6² × 0.3 = 10.8 m/s²
> >
> > **Paso 4:** Aceleración total: |a| = √(0.6² + 10.8²) = 10.82 m/s²
> >
> > **Paso 5:** Ángulo: θ = arctan(a_t/a_c) = arctan(0.6/10.8) = 3.18°
> >
> > **Respuesta:** a_t = 0.6 m/s², a_c = 10.8 m/s², |a| = 10.82 m/s² a 3.18° de la radial

### ✏️ Ejercicio 2 — Satélite en Órbita

> [!example] 📋 Planteamiento
>
> Un satélite orbita a 7500 m/s en órbita circular de radio 7000 km. Si incrementa su velocidad a razón de 0.5 m/s², encontrar las componentes de aceleración.
>
> **Datos:** v = 7500 m/s, r = 7×10⁶ m, dv/dt = 0.5 m/s²
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Aceleración tangencial: a_t = dv/dt = 0.5 m/s²
> >
> > **Paso 2:** Aceleración centrípeta: a_c = v²/r = 7500² / (7×10⁶) = 8.04 m/s²
> >
> > **Paso 3:** Aceleración total: |a| = √(0.5² + 8.04²) = 8.06 m/s²
> >
> > **Interpretación:** La aceleración está dominada por la componente centrípeta
> >
> > **Respuesta:** a_t = 0.5 m/s², a_c = 8.04 m/s², |a| = 8.06 m/s²

### ✏️ Ejercicio 3 — Punto en Disco con Ley Horaria

> [!example] 📋 Planteamiento
>
> Un disco de 20 cm de radio gira según θ(t) = 2t³ + t². Encontrar las aceleraciones de un punto en el borde en t = 2 s.
>
> **Datos:** r = 0.2 m, θ(t) = 2t³ + t²
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** ω(t) = dθ/dt = 6t² + 2t; α(t) = dω/dt = 12t + 2
> >
> > **Paso 2:** En t = 2 s: ω = 6(4) + 2(2) = 28 rad/s; α = 12(2) + 2 = 26 rad/s²
> >
> > **Paso 3:** a_t = αr = 26 × 0.2 = 5.2 m/s²
> >
> > **Paso 4:** a_c = ω²r = 28² × 0.2 = 156.8 m/s²
> >
> > **Paso 5:** |a| = √(5.2² + 156.8²) = 156.9 m/s²
> >
> > **Respuesta:** a_t = 5.2 m/s², a_c = 156.8 m/s², |a| = 156.9 m/s²

### ✏️ Ejercicio 4 — Movimiento Circular Uniforme (Solo Centrípeta)

> [!example] 📋 Planteamiento
>
> Un cuerpo gira en MCU a 120 rpm en círculo de radio 0.5 m. Calcular la aceleración centrípeta y la fuerza necesaria para mantenerlo (masa 2 kg).
>
> **Datos:** 120 rpm, r = 0.5 m, m = 2 kg
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** ω = 120 × (π/30) = 4π = 12.57 rad/s
> >
> > **Paso 2:** a_c = ω²r = (12.57)² × 0.5 = 78.9 m/s²
> >
> > **Paso 3:** a_t = 0 (MCU)
> >
> > **Paso 4:** Fuerza centrípeta: F_c = m × a_c = 2 × 78.9 = 157.8 N
> >
> > **Respuesta:** a_c = 78.9 m/s², a_t = 0, F_c = 157.8 N

---

## 🎯 Metas de Aprendizaje

> [!note] 📋 Nivel Básico
>
> - [ ] Distinguo a_t (cambia rapidez) de a_c (cambia dirección, hacia centro).
> - [ ] Aplico a_t = αr y a_c = ω²r = v²/r.
> - [ ] Calculo |a| = √(a_t² + a_c²) y el ángulo θ = arctan(a_t/a_c).

> [!note] 📋 Nivel Intermedio
>
> - [ ] Resuelvo problemas con ley horaria angular θ(t) derivando para ω y α.
> - [ ] Analizo casos MCU (a_t=0) y arranque (a_c=0 inicialmente).
> - [ ] Conecto magnitudes lineales y angulares en aceleración.

> [!note] 📋 Nivel Avanzado
>
> - [ ] Resuelvo movimiento circular con aceleración angular variable.
> - [ ] Analizo fuerzas centrípetas en sistemas reales (satélites, curvas, rotores).

---

## 📚 Referencias

> [!quote] 📖 Fuentes Consultadas
>
> - J. Serway, R. Jewett, *Física para Ciencias e Ingeniería*, cap. 6 «Movimiento circular y otros».
> - Apuntes del curso FISG1001 «Física Mecánica», ESPOL.
> - Diagramas de la materia (`Unidad 0 - Guias y Ejercicios/Diagramas/`).

---

## 🔁 Repaso SR (flashcards)

#flashcards/fisica-u1

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Qué cambia la aceleración tangencial?::La magnitud de la velocidad (rapidez).
> - ¿Qué cambia la aceleración centrípeta?::La dirección de la velocidad (siempre hacia el centro).
> - ¿Cuál es la fórmula de a_c en términos de ω?::a_c = ω²r
> - ¿Cómo se calcula la aceleración total?::|a| = √(a_t² + a_c²), perpendiculares.
> - ¿En MCU cuál es a_t?::a_t = 0 (velocidad constante).

---

## 🔗 Conexiones

> [!quote] 🔗 Notas Relacionadas
>
> - [[Cinemática Rotacional]] — fundamentos de ω, α, θ.
> - [[Problemas de Revoluciones, Ángulos y Tiempo]] — magnitudes angulares básicas.
> - [[02 - Dinámica/Dinámica de Rotación/Rodadura]] — fuerzas en rotación sin deslizamiento.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - [[02 - Dinámica/Dinámica de Rotación/Torque y Equilibrio Rotacional]] — causas de α y a_t (torque).
> - [[Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_con_aceleraciones_(tangencial_y_centrípeta)_01.svg]] — diagrama de componentes de aceleración para repasar visualmente.
> - Repaso: vuelve a las definiciones formales antes de los ejercicios.

---

**Tags:** #FISG1001 #unidad1 #cinematica #rotacion #aceleracion #tangencial #centripeta
