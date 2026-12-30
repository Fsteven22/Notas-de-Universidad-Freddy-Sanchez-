---
dg-publish: true
tags: [FISG1001, unidad1, cinematica, encuentro, persecucion]
---

# 🤝 Problemas de Encuentro

## 🎯 Introducción

> [!info] 💡 ¿Por Qué los Problemas de Encuentro Son Fundamentales?
>
> Dos móviles que se mueven uno hacia el otro, o uno persiguiendo a otro, terminan coincidiendo en el mismo punto al mismo tiempo. Es la aplicación directa de la cinemática a situaciones reales: choques frontales, cruces de trenes, interceptaciones. Esta nota enseña a plantear ecuaciones de posición para dos o más móviles y encontrar exactamente cuándo y dónde se encuentran.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Encuentro_01.svg]]
>
> **Se lee así:** el diagrama muestra que dos móviles partiendo desde posiciones distintas se encuentran cuando sus ecuaciones de posición son iguales: $x_1(t) = x_2(t)$.

---

## 📋 Definiciones Formales

### 1️⃣ Problemas de Encuentro

> [!note] 📋 Definición — Problemas de Encuentro
>
> Son situaciones cinemáticas donde **dos o más móviles** que parten desde posiciones diferentes y con velocidades distintas llegan a **coincidir en el mismo punto** del espacio en el **mismo instante** de tiempo.
>
> **Condición fundamental:** $x_1(t_{encuentro}) = x_2(t_{encuentro})$
>
> - Se distinguen: **encuentro frontal** (se dirigen uno hacia el otro) y **persecución** (uno persigue al otro)
> - La velocidad relativa determina el tiempo de encuentro
> - Para aceleración constante, se resuelve una ecuación cuadrática
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Encuentro_01.svg]]
>
> **Se lee así:** el diagrama muestra que la distancia inicial $d$ se cierra a la velocidad relativa $v_A + v_B$ (frontal) o $v_A - v_B$ (persecución).

### 2️⃣ Metodología PLACE

> [!note] 📋 Definición — Método PLACE
>
> Método sistemático de 5 pasos para resolver problemas de encuentro: **P**osiciones iniciales, **L**eyes de movimiento, **A**plicar condición $x_1=x_2$, **C**alcular tiempo, **E**ncontrar posición final.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Encuentro_02.svg]]
>
> **Se lee así:** el diagrama muestra el flujo lógico desde la definición de posiciones iniciales hasta el cálculo de la posición final de encuentro.

### 3️⃣ Interpretación Gráfica

> [!note] 📋 Definición — Interpretación Gráfica
>
> En un gráfico posición-tiempo ($x-t$), el encuentro es el **punto de intersección** de las curvas de los dos móviles. La **pendiente** de cada curva representa la velocidad; la **intersección** da el tiempo y la posición del encuentro.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Encuentro_03.svg]]
>
> **Se lee así:** el diagrama muestra que las rectas (velocidad constante) o parábolas (aceleración) se intersectan en el punto de encuentro; la pendiente mayor indica mayor velocidad.

---

## 📝 Ejercicios Propuestos

### ✏️ Ejercicio 1 — Encuentro Frontal Clásico

> [!example] 📋 Planteamiento
>
> Dos autos parten simultáneamente desde ciudades separadas 300 km. El auto A viaja a 80 km/h hacia el este, el auto B viaja a 70 km/h hacia el oeste. ¿Cuándo y dónde se encuentran?
>
> **Datos:** $d = 300$ km, $v_A = 80$ km/h (este), $v_B = 70$ km/h (oeste)
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Sistema de coordenadas: origen en ciudad A. $x_A(0)=0$, $x_B(0)=300$ km.
> >
> > **Paso 2:** Ecuaciones: $x_A = 80t$, $x_B = 300 - 70t$
> >
> > **Paso 3:** Condición: $80t = 300 - 70t \Rightarrow 150t = 300 \Rightarrow t = 2$ h
> >
> > **Paso 4:** Posición: $x = 80 \times 2 = 160$ km (desde ciudad A)
> >
> > **Respuesta:** Se encuentran a las 2 horas, a 160 km de la ciudad A

### ✏️ Ejercicio 2 — Persecución con Retardo

> [!example] 📋 Planteamiento
>
> Un ladrón huye a 60 km/h. Después de 15 minutos, la policía sale a 90 km/h. ¿Cuánto tiempo perseguirá la policía al ladrón?
>
> **Datos:** $v_{ladrón} = 60$ km/h, $v_{policía} = 90$ km/h, retardo $\tau = 15$ min $= 0.25$ h
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Ventaja inicial: $d_0 = 60 \times 0.25 = 15$ km
> >
> > **Paso 2:** Ecuaciones (desde que sale policía): Ladrón $x_L = 15 + 60t$, Policía $x_P = 90t$
> >
> > **Paso 3:** Condición: $90t = 15 + 60t \Rightarrow 30t = 15 \Rightarrow t = 0.5$ h
> >
> > **Respuesta:** 30 minutos de persecución

### ✏️ Ejercicio 3 — Encuentro con Aceleración

> [!example] 📋 Planteamiento
>
> Un auto en reposo acelera a 3 m/s². Otro auto pasa a su lado a 15 m/s constante. ¿Cuándo y dónde se encuentran?
>
> **Datos:** Auto 1: $v_0=0$, $a=3$ m/s²; Auto 2: $v=15$ m/s constante; Ambos en $x=0$ en $t=0$
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Ecuaciones: Auto 1 $x_1 = \frac{1}{2}(3)t^2 = 1.5t^2$, Auto 2 $x_2 = 15t$
> >
> > **Paso 2:** Condición: $1.5t^2 = 15t \Rightarrow 1.5t(t - 10) = 0$
> >
> > **Paso 3:** Soluciones: $t = 0$ (inicio) y $t = 10$ s (encuentro)
> >
> > **Paso 4:** Posición: $x = 15 \times 10 = 150$ m
> >
> > **Respuesta:** 10 segundos, a 150 m del punto de partida

### ✏️ Ejercicio 4 — Encuentro Cíclico en Pista

> [!example] 📋 Planteamiento
>
> En una pista de 400 m, dos corredores parten juntos pero en sentidos opuestos: uno a 5 m/s, otro a 3 m/s. ¿Cuándo se encuentran por primera vez?
>
> **Datos:** $v_1 = 5$ m/s, $v_2 = 3$ m/s, circunferencia $C = 400$ m, sentidos opuestos
>
> > [!success]- ✅ Solución
> >
> > **Paso 1:** Velocidad relativa (opuestos): $v_{rel} = 5 + 3 = 8$ m/s
> >
> > **Paso 2:** Distancia a cerrar: 400 m (una vuelta completa)
> >
> > **Paso 3:** Tiempo: $t = 400 / 8 = 50$ s
> >
> > **Respuesta:** Se encuentran por primera vez a los 50 segundos

---

## 🎯 Metas de Aprendizaje

> [!note] 📋 Nivel Básico
>
> - [ ] Defino encuentro y aplico la condición $x_1(t) = x_2(t)$.
> - [ ] Distinguo encuentro frontal (velocidades se suman) de persecución (se restan).
> - [ ] Resuelvo encuentro frontal con velocidades constantes.

> [!note] 📋 Nivel Intermedio
>
> - [ ] Resuelvo persecución con retardo temporal.
> - [ ] Resuelvo encuentro con aceleración constante (ecuación cuadrática).
> - [ ] Calculo tiempo y posición de encuentro en todos los casos.

> [!note] 📋 Nivel Avanzado
>
> - [ ] Resuelvo encuentros cíclicos en pistas circulares.
> - [ ] Analizo casos con 3+ móviles y múltiples encuentros.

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
> - ¿Qué es un problema de encuentro?::Dos móviles coinciden en el mismo punto al mismo tiempo: $x_1(t) = x_2(t)$.
> - ¿Cuál es la diferencia entre encuentro frontal y persecución?::Frontal: móviles se acercan (velocidades se suman); persecución: uno persigue (velocidades se restan).
> - ¿Cuál es la fórmula del tiempo en encuentro frontal?::$t = \frac{d}{v_A + v_B}$ donde $d$ es la distancia inicial.
> - ¿Cuál es la fórmula del tiempo en persecución?::$t = \frac{d}{v_{perseguidor} - v_{objetivo}}$ donde $d$ es la ventaja inicial.
> - ¿Qué representa la intersección en un gráfico x-t?::El momento y lugar del encuentro.

---

## 🔗 Conexiones

> [!quote] 🔗 Notas Relacionadas
>
> - [[Cinemática Traslacional]] — ecuaciones fundamentales de movimiento.
> - [[Problemas de Persecución]] — casos con ventaja espacial inicial.
> - [[Velocidad Relativa para Barcos y Aviones]] — marcos de referencia.

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - [[Problemas de Persecución]] — casos donde el perseguidor tiene mayor velocidad.
> - [[Problemas de Gráficos (x-t, v-t, a-t)]] — análisis gráfico del movimiento.
> - [[Unidad 0 - Guias y Ejercicios/Diagramas/Problemas_de_Encuentro_03.svg]] — gráfico x-t de encuentro para repasar visualmente.
> - Repaso: vuelve a las definiciones formales antes de los ejercicios.

---

**Tags:** #FISG1001 #unidad1 #cinematica #encuentro #persecucion
