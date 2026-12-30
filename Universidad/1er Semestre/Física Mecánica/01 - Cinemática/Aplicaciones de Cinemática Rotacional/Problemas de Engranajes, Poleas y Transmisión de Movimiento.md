---
dg-publish: true
tags: [FISG1001, unidad1, cinematica, rotacion, engranajes, poleas, transmision]
---

# ⚙️ Problemas de Engranajes, Poleas y Transmisión de Movimiento

## 🎯 Introducción

> [!info] 💡 ¿Por Qué los Sistemas de Transmisión Son Fundamentales?
>
> Los engranajes, poleas y cadenas son los "alfabetos mecánicos" que permiten transferir movimiento, cambiar velocidades y direcciones, y multiplicar torques. Desde la caja de cambios de un auto hasta un aerogenerador, todo sistema rotacional usa estas reglas. Esta nota enseña a calcular relaciones de transmisión, velocidades y torques en sistemas simples y compuestos.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Engranajes,_Poleas_y_Transmisión_de_Movimiento_01.svg]]
>
> **Se lee así:** el diagrama muestra que la velocidad angular y el torque se invierten según la relación de transmisión: el grande gira lento y con más torque, el chico gira rápido y con menos torque.

---

## 📋 Definiciones Formales

### 1️⃣ Relación de Transmisión (i)

> [!note] 📋 Definición — Relación de Transmisión
>
> La **relación de transmisión** i relaciona las velocidades angulares, los torques, los números de dientes y los diámetros de dos elementos acoplados sin deslizamiento.
>
> **Para engranajes (sin deslizamiento):**
> - i = ω₁/ω₂ = N₂/N₁ = D₂/D₁
> - Torques: T₂/T₁ = N₂/N₁ = i (potencia ideal: T₁ω₁ = T₂ω₂)
> - **Sentido:** engranajes externos giran en sentidos opuestos; internos (corona), en el mismo sentido
>
> **Para poleas (correa sin deslizamiento):**
> - D₁ω₁ = D₂ω₂ → i = ω₁/ω₂ = D₂/D₁
> - Si hay deslizamiento, i real < i teórico
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Engranajes,_Poleas_y_Transmisión_de_Movimiento_01.svg]]
>
> **Se lee así:** el diagrama muestra que la relación i determina cuánto se reduce la velocidad y se aumenta el torque: i > 1 es reducción, i < 1 es multiplicación.

### 2️⃣ Sistemas Compuestos (Trenes de Engranajes)

> [!note] 📋 Definición — Trenes de Engranajes
>
> Un **tren de engranajes** es una serie de engranajes conectados donde la relación total es el producto de las relaciones de cada etapa: i_total = i₁ × i₂ × ... × iₙ.
>
> - Engranajes intermedios (piñones) no cambian i_total, solo invierten el sentido
> - Engranaje idler: cambia sentido sin cambiar magnitud de i
> - **Fórmula de Willis (planetarios):** (ω_s − ω_c)/(ω_r − ω_c) = −N_r/N_s
>   - S = solar, R = corona, P = planetarios, C = portasatélites
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Engranajes,_Poleas_y_Transmisión_de_Movimiento_01.svg]]
>
> **Se lee así:** el diagrama muestra que en un tren compuesto, las etapas se multiplican; los intermedios solo invierten el sentido de rotación.

### 3️⃣ Potencia y Eficiencia en Transmisiones

> [!note] 📋 Definición — Potencia y Eficiencia
>
> En una transmisión ideal, la potencia se conserva: P₁ = P₂ → T₁ω₁ = T₂ω₂. En la real, hay pérdidas por fricción.
>
> - **Eficiencia:** η = P_útil / P_suministrada = (T₂ω₂) / (T₁ω₁)
> - **Factores de servicio** según carga: uniforme 1.0, variable 1.25, con choques 1.5–2.0
> - **Potencia en kW:** P = T(N·m) × ω(rad/s) / 1000
> - **Relación torque-velocidad inversa:** si i > 1, ω baja y T sube
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Engranajes,_Poleas_y_Transmisión_de_Movimiento_01.svg]]
>
> **Se lee así:** el diagrama muestra que la potencia ideal se conserva; la eficiencia real mide cuánta potencia llega a la carga versus la que entrega el motor.

---

## 📝 Ejercicios Propuestos

### ✏️ Ejercicio 1 — Sistema de Engranajes Simple

> [!example] 📋 Planteamiento
>
> Un motor gira a 1200 rpm y se conecta a un engranaje de 20 dientes que engrana con otro de 60 dientes. El segundo engranaje entrega 150 N·m. Determinar: a) velocidad del segundo engranaje, b) torque en el motor, c) potencia transmitida.
>
> **Datos:** ω₁ = 1200 rpm = 125.66 rad/s, N₁ = 20, N₂ = 60, T₂ = 150 N·m
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Relación: i = N₂/N₁ = 60/20 = 3
> >
> > **Paso 2:** Velocidad salida: ω₂ = ω₁/i = 1200/3 = 400 rpm = 41.89 rad/s
> >
> > **Paso 3:** Torque motor: T₁ = T₂/i = 150/3 = 50 N·m
> >
> > **Paso 4:** Potencia: P = T₂ω₂ = 150 × 41.89 = 6283 W ≈ 6.3 kW
> >
> > **Respuesta:** a) 400 rpm, b) 50 N·m, c) 6.3 kW

### ✏️ Ejercicio 2 — Sistema de Poleas Compuesto

> [!example] 📋 Planteamiento
>
> Una polea motriz de 200 mm a 800 rpm mueve una de 500 mm (misma eje que una de 100 mm), que mueve una tercera de 300 mm. Calcular velocidad final y relación total.
>
> **Datos:** D₁=200 mm, ω₁=800 rpm; D₂=500 mm (eje común con D₃=100 mm); D₄=300 mm
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Etapa 1: i₁ = D₂/D₁ = 500/200 = 2.5 → ω₂ = 800/2.5 = 320 rpm
> >
> > **Paso 2:** Etapa 2 (misma eje: ω₃ = ω₂ = 320 rpm): i₂ = D₄/D₃ = 300/100 = 3
> >
> > **Paso 3:** ω₄ = ω₃/i₂ = 320/3 = 106.67 rpm
> >
> > **Paso 4:** Relación total: i_total = i₁ × i₂ = 2.5 × 3 = 7.5
> >
> > **Respuesta:** ω_final = 106.67 rpm, i_total = 7.5

### ✏️ Ejercicio 3 — Tren Planetario (Fórmula de Willis)

> [!example] 📋 Planteamiento
>
> En un tren planetario, solar 24 dientes, planetarios 18 dientes, corona 60 dientes. Solar a 1000 rpm, corona fija. Calcular velocidad del portasatélites.
>
> **Datos:** N_s = 24, N_p = 18, N_r = 60, ω_s = 1000 rpm, ω_r = 0
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Fórmula Willis: (ω_s − ω_c)/(ω_r − ω_c) = −N_r/N_s
> >
> > **Paso 2:** Sustituir: (1000 − ω_c)/(0 − ω_c) = −60/24 = −2.5
> >
> > **Paso 3:** 1000 − ω_c = 2.5 ω_c → 1000 = 3.5 ω_c → ω_c = 285.7 rpm
> >
> > **Respuesta:** Portasatélites gira a 285.7 rpm (mismo sentido que solar)

### ✏️ Ejercicio 4 — Caja de Cambios con Eficiencia

> [!example] 📋 Planteamiento
>
> Un motor de 15 kW a 3000 rpm acciona un reductor i = 10 con η = 90%. Calcular: a) velocidad de salida, b) torque de salida, c) torque de entrada.
>
> **Datos:** P_entrada = 15 kW, ω₁ = 3000 rpm = 314 rad/s, i = 10, η = 0.90
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Velocidad salida: ω₂ = ω₁/i = 3000/10 = 300 rpm = 31.4 rad/s
> >
> > **Paso 2:** Potencia salida: P_salida = η × P_entrada = 0.9 × 15 = 13.5 kW
> >
> > **Paso 3:** Torque salida: T₂ = P_salida/ω₂ = 13500/31.4 = 429.9 N·m
> >
> > **Paso 4:** Torque entrada: T₁ = P_entrada/ω₁ = 15000/314 = 47.8 N·m (verificación: T₂ = T₁ × i × η = 47.8 × 10 × 0.9 = 430 N·m)
> >
> > **Respuesta:** a) 300 rpm, b) 430 N·m, c) 47.8 N·m

---

## 🎯 Metas de Aprendizaje

> [!note] 📋 Nivel Básico
>
> - [ ] Calculo relación i = N₂/N₁ = D₂/D₁ y velocidades en engranajes/poleas simples.
> - [ ] Aplico conservación de potencia ideal: T₁ω₁ = T₂ω₂.
> - [ ] Distinguo sentido de giro: externos opuestos, internos (corona) mismo sentido.

> [!note] 📋 Nivel Intermedio
>
> - [ ] Resuelvo trenes compuestos: i_total = i₁ × i₂ × ...
> - [ ] Aplico fórmula de Willis para planetarios.
> - [ ] Calculo con eficiencia real: P_salida = η × P_entrada.

> [!note] 📋 Nivel Avanzado
>
> - [ ] Diseño sistemas de transmisión para requisitos de torque/velocidad dados.
> - [ ] Analizo sistemas con deslizamiento en poleas y pérdidas por fricción.

---

## 📚 Referencias

> [!quote] 📖 Fuentes Consultadas
>
> - J. Serway, R. Jewett, *Física para Ciencias e Ingeniería*, cap. 10 «Rotación de un cuerpo rígido».
> - R. L. Norton, *Design of Machinery*, cap. 2 «Engranajes y trenes de engranajes».
> - Apuntes del curso FISG1001 «Física Mecánica», ESPOL.
> - Diagramas de la materia (`Unidad 0 - Guias y Ejercicios/Diagramas/`).

---

## 🔁 Repaso SR (flashcards)

#flashcards/fisica-u1

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Cuál es la relación de transmisión en engranajes?::i = ω₁/ω₂ = N₂/N₁ = D₂/D₁ (dientes y diámetros primitivos).
> - ¿Cómo se relacionan los torques?::T₂/T₁ = N₂/N₁ = i (potencia ideal: T₁ω₁ = T₂ω₂).
> - ¿Cuál es el sentido de giro en engranajes externos?::Opuestos; en internos (corona-planetario), mismo sentido.
> - ¿Cómo se calcula i_total en tren compuesto?::i_total = i₁ × i₂ × ... (los intermedios solo invierten sentido).
> - ¿Qué es la fórmula de Willis?::(ω_s − ω_c)/(ω_r − ω_c) = −N_r/N_s para planetarios.

---

## 🔗 Conexiones

> [!quote] 🔗 Notas Relacionadas
>
> - [[Cinemática Rotacional]] — fundamentos de ω, α, θ.
> - [[Torque y Equilibrio Rotacional]] — torque y momento.
> - [[Segunda ley de Newton para Rotación]] — dinámica de sistemas rotacionales.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - [[Problemas con Aceleraciones (Tangencial y Centrípeta)]] — componentes de aceleración en rotación.
> - [[Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Engranajes,_Poleas_y_Transmisión_de_Movimiento_01.svg]] — diagrama de relaciones de transmisión para repasar visualmente.
> - Repaso: vuelve a las definiciones formales antes de los ejercicios.

---

**Tags:** #FISG1001 #unidad1 #cinematica #rotacion #engranajes #poleas #transmision
