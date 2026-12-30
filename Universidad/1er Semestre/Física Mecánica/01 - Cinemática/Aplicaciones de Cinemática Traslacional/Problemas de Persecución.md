---
dg-publish: true
tags: [FISG1001, unidad1, cinematica, persecucion, alcance]
---

# 🏃 Problemas de Persecución

## 🎯 Introducción

> [!info] 💡 ¿Por Qué los Problemas de Persecución Son Fundamentales?
>
> La persecución es una aplicación práctica de la cinemática donde un móvil debe alcanzar a otro que tiene ventaja inicial. Se encuentra en situaciones cotidianas (policía persiguiendo un vehículo, un corredor alcanzando a otro) y en aplicaciones críticas (misiles interceptores, rescates, operaciones militares). Esta enseña a establecer ecuaciones de posición para dos móviles y encontrar el momento y lugar exactos del alcance.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Persecución_01.svg]]
>
> **Se lee así:** el diagrama muestra que el perseguidor parte con desventaja inicial y debe alcanzar al objetivo cuando sus posiciones sean iguales: $x_1(t) = x_2(t)$.

---

## 📋 Definiciones Formales

### 1️⃣ Problemas de Persecución

> [!note] 📋 Definición — Problemas de Persecución
>
> Son situaciones cinemáticas donde un **móvil perseguidor** busca **alcanzar** a otro **móvil objetivo** que tiene una **ventaja inicial** en posición, tiempo, o ambos. El perseguidor debe tener mayor velocidad que el objetivo para lograr el alcance.
>
> **Condiciones fundamentales:**
> - **Ventaja inicial:** el objetivo parte adelantado ($x_{02} > x_{01}$)
> - **Velocidad superior:** $v_{perseguidor} > v_{objetivo}$
> - **Momento de alcance:** $x_{perseguidor}(t) = x_{objetivo}(t)$
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Persecución_01.svg]]
>
> **Se lee así:** el diagrama muestra al objetivo con ventaja inicial y al perseguidor cerrando la brecha hasta que sus posiciones coinciden.

### 2️⃣ Metodología de Resolución

> [!note] 📋 Definición — Metodología de Resolución
>
> El método sistemático para resolver problemas de persecución consiste en: (1) analizar las condiciones iniciales de ambos móviles, (2) establecer las ecuaciones de movimiento $x(t) = x_0 + v_0t + \frac{1}{2}at^2$, (3) aplicar la condición de alcance $x_1(t) = x_2(t)$, (4) resolver para el tiempo, y (5) calcular la posición de alcance.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Persecución_02.svg]]
>
> **Se lee así:** el diagrama muestra el flujo lógico desde las condiciones iniciales hasta la verificación del resultado final.

### 3️⃣ Análisis de Viabilidad

> [!note] 📋 Definición — Análisis de Viabilidad
>
> Una persecución es físicamente posible solo si el perseguidor puede superar al objetivo. Si $v_{perseguidor} \leq v_{objetivo}$ de manera permanente, el alcance **nunca** ocurrirá. Para casos con aceleración, se debe verificar que el discriminante de la ecuación cuadrática sea positivo ($\Delta \geq 0$).
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Persecución_03.svg]]
>
> **Se lee así:** el diagrama muestra que si la velocidad del perseguidor es menor o igual, la persecución es imposible; solo con velocidad superior existe un punto de alcance.

---

## 📝 Ejercicios Propuestos

### ✏️ Ejercicio 1 — Persecución Policial Clásica

> [!example] 📋 Planteamiento
>
> Un ladrón escapa en auto a 60 km/h. Después de 10 minutos, la policía sale en persecución a 90 km/h. ¿Cuánto tiempo perseguirá la policía y a qué distancia del punto de partida ocurrirá el alcance?
>
> **Datos:** $v_{ladrón} = 60$ km/h, $v_{policía} = 90$ km/h, retardo $\tau = 10$ min $= 1/6$ h
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Ventaja inicial del ladrón: $d = 60 \times (1/6) = 10$ km
> >
> > **Paso 2:** Ecuaciones (desde que sale la policía): Ladrón $x_2 = 10 + 60t$, Policía $x_1 = 90t$
> >
> > **Paso 3:** Condición de alcance: $90t = 10 + 60t \Rightarrow 30t = 10 \Rightarrow t = 1/3$ h $= 20$ min
> >
> > **Paso 4:** Posición: $x = 90 \times (1/3) = 30$ km
> >
> > **Respuesta:** 20 minutos de persecución, alcance a 30 km del punto de partida policial

### ✏️ Ejercicio 2 — Persecución con Aceleración

> [!example] 📋 Planteamiento
>
> Un auto deportivo (en reposo) persigue a un auto que pasa a su lado a 20 m/s constante. El deportivo acelera a 4 m/s². ¿Cuándo y dónde alcanzará al auto en movimiento?
>
> **Datos:** Objetivo: $v = 20$ m/s, $x_0 = 0$; Deportivo: $v_0 = 0$, $a = 4$ m/s², $x_0 = 0$
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Ecuaciones: Objetivo $x_2 = 20t$, Deportivo $x_1 = \frac{1}{2}(4)t^2 = 2t^2$
> >
> > **Paso 2:** Condición de alcance: $2t^2 = 20t \Rightarrow 2t(t - 10) = 0$
> >
> > **Paso 3:** Soluciones: $t = 0$ (inicio) y $t = 10$ s (alcance)
> >
> > **Paso 4:** Posición: $x = 20 \times 10 = 200$ m
> >
> > **Respuesta:** 10 segundos, a 200 m del punto de partida. El deportivo viaja a 40 m/s en el alcance

### ✏️ Ejercicio 3 — Problema de Alcance con Retardo

> [!example] 📋 Planteamiento
>
> Un bus sale de la estación a 60 km/h. Diez minutos después sale un auto a 90 km/h desde la misma estación. ¿Cuándo alcanzará el auto al bus y a qué distancia de la estación?
>
> **Datos:** Bus: $v_1 = 60$ km/h, sale en $t = 0$; Auto: $v_2 = 90$ km/h, sale en $\tau = 1/6$ h
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Fórmula de alcance con retardo: $T = \frac{v_2 \cdot \tau}{v_2 - v_1} = \frac{90 \times (1/6)}{90 - 60} = \frac{15}{30} = 0.5$ h $= 30$ min
> >
> > **Paso 2:** Posición desde la estación: $x = v_1 \cdot T = 60 \times 0.5 = 30$ km
> >
> > **Paso 3:** Verificación con auto: $x_2 = 90 \times (0.5 - 1/6) = 90 \times (1/3) = 30$ km ✓
> >
> > **Respuesta:** 30 minutos (desde que salió el bus), a 30 km de la estación

### ✏️ Ejercicio 4 — Persecución Circular

> [!example] 📋 Planteamiento
>
> En una pista circular de 400 m, un corredor más rápido (8 m/s) persigue a uno más lento (6 m/s) que tiene 100 m de ventaja inicial. ¿Cuánto tarda el rápido en alcanzar al lento por primera vez?
>
> **Datos:** $v_{rápido} = 8$ m/s, $v_{lento} = 6$ m/s, ventaja $d = 100$ m, pista circular (no afecta al primer alcance)
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Velocidad relativa: $v_{rel} = 8 - 6 = 2$ m/s
> >
> > **Paso 2:** Tiempo de alcance: $t = d / v_{rel} = 100 / 2 = 50$ s
> >
> > **Paso 3:** Posición: $x = 8 \times 50 = 400$ m (una vuelta completa)
> >
> > **Respuesta:** 50 segundos, el rápido alcanza al lento tras dar una vuelta completa

---

## 🎯 Metas de Aprendizaje

> [!note] 📋 Nivel Básico
>
> - [ ] Defino persecución y explico la condición de alcance $x_1(t) = x_2(t)$.
> - [ ] Distinguo persecución (ventaja espacial) de alcance (ventaja temporal).
> - [ ] Identifico cuándo una persecución es imposible ($v_{perseguidor} \leq v_{objetivo}$).

> [!note] 📋 Nivel Intermedio
>
> - [ ] Resuelvo persecuciones con velocidades constantes y retardo temporal.
> - [ ] Aplico la fórmula cuadrática para persecuciones con aceleración.
> - [ ] Calculo tiempo y posición de alcance en problemas clásicos.

> [!note] 📋 Nivel Avanzado
>
> - [ ] Resuelvo persecuciones circulares y interceptivas.
> - [ ] Analizo casos donde ambos móviles aceleran con aceleraciones diferentes.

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
> - ¿Qué es una persecución?::Un móvil persigue a otro con ventaja inicial; se resuelve igualando posiciones: $x_1(t) = x_2(t)$.
> - ¿Cuál es la condición de imposibilidad?::Si $v_{perseguidor} \leq v_{objetivo}$ permanentemente, nunca hay alcance.
> - ¿Cuál es la diferencia entre persecución y alcance?::Persecución: ventaja espacial inicial; alcance: ventaja temporal (sale después).
> - ¿Cómo se resuelve persecución con aceleración?::Igualando ecuaciones cuadráticas y verificando que el discriminante sea $\geq 0$.
> - ¿Cuál es la fórmula de alcance con retardo $\tau$?::$t = \frac{d + v_2\tau}{v_1 - v_2}$ (desde que sale el perseguidor).

---

## 🔗 Conexiones

> [!quote] 🔗 Notas Relacionadas
>
> - [[Cinemática Traslacional]] — ecuaciones fundamentales de movimiento.
> - [[Problemas de Encuentro]] — casos sin ventaja inicial, móviles que se acercan.
> - [[Problemas de Tiempo-Distancia]] — viajes por tramos y velocidad media.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - [[Problemas de Encuentro]] — dos móviles que se acercan desde extremos opuestos.
> - [[Problemas de Gráficos (x-t, v-t, a-t)]] — análisis gráfico del movimiento.
> - [[Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Persecución_04.svg]] — gráfico x-t de persecución para repasar visualmente.
> - Repaso: vuelve a las definiciones formales antes de los ejercicios.

---

**Tags:** #FISG1001 #unidad1 #cinematica #persecucion #alcance
