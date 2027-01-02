---
dg-publish: true
tags: [EYAG1037, laboratorio, practicas]
---

# 🧪 Práctica 1 — Manejo de Equipos del Laboratorio

## ⚠️ Seguridad

> [!danger] ⚠️ Riesgo Eléctrico Se trabaja con **5 VDC**. El riesgo está en la fuente DC y el generador de funciones.
> 
> - ❌ No manipular conexiones sin supervisión del profesor.
> - 🧤 Usar **guantes dieléctricos de baja tensión**.

> [!note] 🔌 Tomacorrientes en paralelo
>
> ![[../../Teórico/Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260519230457.png]]
> 
> **Pie de imagen:**
>
> 1. **Conexión:** la imagen muestra la conexión en paralelo de varios tomacorrientes alimentados desde la misma línea, neutro y tierra.
> 2. **Contexto:** cableado de instalaciones.
> 
> **Por qué importa:** cada tomacorriente recibe el mismo voltaje de línea y las corrientes se suman en el punto común; por eso no se deben conectar más equipos de los que la línea admite, y por eso en el laboratorio las fuentes separadas alimentan cada práctica de forma controlada.

---

## 🎯 Objetivos

> [!info] 📌 ¿Qué vamos a lograr?
> 
> - Identificar los equipos y materiales básicos del Laboratorio de Electrónica mediante la implementación y medición en circuitos sencillos.
> - Reconocer las funcionalidades de los equipos más comunes mediante explicación técnica e implementación.

---

## 🧰 Materiales

> [!note] 📦 ¿Qué necesitamos?
> 
> |Material|Especificación|
> |:---|:---|
> |Fuente DC|GW INSTEK GPS-4303|
> |Multímetro|FLUKE 179|
> |Generador de Funciones|Meterman / GW INSTEK|
> |Osciloscopio|GW INSTEK GDS-820C|
> |Tablero Universal|—|
> |Resistencia cerámica|10 Ω, 15 W|
> |Resistencia|1 kΩ|

---

## ⚙️ Procedimiento 1 — Fuente DC y Multímetro

> [!tip] 🔧 Pasos
> 
> **Antes de empezar:** revisar cómo encender la fuente en modo dual y cómo conectar el multímetro según la variable a medir.
> 
> ---
> 
> **Paso 1 — Verificar continuidad y fusibles del multímetro**
> 
> - Poner el multímetro en modo **continuidad** (símbolo `)))`).
> - Tocar las dos puntas entre sí → debe sonar la señal acústica.
> - Verificar los **fusibles internos** con la misma función.
> 
> ---
> 
> **Paso 2 — Configurar fuente dual ±15V**
> 
> - Armar la fuente en modo **dual**: +15V y −15V.
> - Cable verde entre CH3(+) y CH1(−) → referencia (punto C).
> - Cable rojo: CH1(+) → punto A (+Vcc).
> - Cable azul: CH3(−) → punto B (−Vcc).
> - Conectar la resistencia entre A y B, con C como referencia.
> - Presionar **OUTPUT** para energizar.
> 
> ---
> 
> ![[../../Teórico/Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260525223659.png]]
> 
> **Pie de imagen:**
>
> 1. La figura (Figura 18 de la guía) muestra el montaje para la medición de voltaje.
> 2. Dos fuentes de 15 V en serie con el nodo central referenciado a tierra en el punto C (cable entre CH3(+) y CH1(−)), y la resistencia R conectada entre A (+Vcc) y B (−Vcc), con C como referencia.
> 
> **Por qué importa:** Es el circuito exacto sobre el que se completa la Tabla 1: sin el punto C como referencia, las lecturas (A↔B, A↔C, C↔B) no tendrían un signo consistente y la tabla saldría mal.
> 
> **Paso 3 — Medir voltaje DC con el multímetro**
> 
> - Poner el multímetro en modo **V— (tensión DC)**.
> - Conectar punta roja al nodo positivo, punta negra al negativo.
> - Completar la Tabla 1:
> 
> |Punta Roja|Punta Negra|Lectura multímetro|
> |:---|:---|:---|
> |A|B||
> |B|A||
> |A|C||
> |C|A||
> |C|B||
> |B|C||
> 
> ---
> 
> ![[../../Teórico/Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260525223728.png]]
> 
> **Pie de imagen:**
>
> 1. La figura (Figura 19 de la guía) muestra el montaje para medir corriente.
> 2. Dos fuentes de 5 V en serie con el nodo central referenciado a tierra, y el multímetro conectado en serie en la rama derecha, entre el nodo superior y la resistencia R.
> 
> **Por qué importa:** Medir corriente exige romper la rama y poner el instrumento en medio — nunca en paralelo —; la figura deja claro dónde va el multímetro antes de que lo conectes a 5 V.
> 
> **Paso 4 — Medir corriente DC**
> 
> - Cambiar el multímetro a modo **corriente DC**.
> - Conectar en **serie** con el circuito (romper la rama y poner el multímetro en medio).
> - Bornera **mA** si la corriente es menor a 400 mA, bornera **10A** si es mayor.

---

## ⚙️ Procedimiento 2 — Generador de Funciones y Osciloscopio

> [!tip] 🔧 Pasos
> 
> **Antes de empezar:** revisar cómo configurar el generador y cómo verificar las puntas del osciloscopio.
> 
> ---
> 
> ![[../../Teórico/Unidad 0 - Guías y Ejercicios/Figuras/Pasted image 20260525223751.png]]
> 
> **Pie de imagen:**
>
> 1. La figura (Figura 20 de la guía) muestra el montaje del Procedimiento 2.
> 2. El generador de funciones en su puerto de 50 Ω conectado con cable BNC–lagarto (rojo a la terminal positiva de la resistencia R y negro a referencia GND), que es también el punto donde conectarás la punta CH1 del osciloscopio.
> 
> **Por qué importa:** Armar primero este lazo simple es lo que permite al osciloscopio mostrar las ondas sinusoidal, triangular y cuadrada con las amplitudes de la tabla (10, 5 y 12 Vpp) sin ambigüedad en el GND de referencia.
> 
> **Paso 1 — Conectar el generador a la resistencia**
> 
> - Usar cable **BNC – lagarto** en el puerto de **50 Ω** del generador.
> - Lagarto rojo → terminal positiva de la resistencia.
> - Lagarto negro → referencia (GND).
> 
> ---
> 
> **Paso 2 — Conectar el osciloscopio**
> 
> - Conectar punta de prueba al **CH1** del osciloscopio.
> - Punta → terminal positiva de la resistencia.
> - Lagarto de la punta → GND del circuito.
> - Verificar la punta antes: debe mostrar señal rectangular en la ranura de prueba (bajo F1–F5).
> 
> ---
> 
> **Paso 3 — Ajustar señales y observar**
> 
> Para cada configuración ajustar en el generador y anotar lo observado en el osciloscopio:
> 
> |Tipo de onda|Frecuencia|Vpp (V)|Observaciones|
> |:---|:---|:---|:---|
> |Sinusoidal|100 Hz|10||
> |Triangular|1 kHz|5||
> |Cuadrada|10 kHz|12||
> 
> ---
> 
> **Tips para el osciloscopio:**
> 
> - Usar **AUTOSET** si la señal no se ve bien → luego ajustar manualmente si hace falta.
> - Usar **MEASURE** para leer Vpp, frecuencia, período y duty cycle automáticamente.
> - Usar **CURSOR** si necesitas medir un punto específico de la onda.
> - El botón **MATH** permite sumar o restar CH1 y CH2, o activar la FFT.

---

## 📝 Notas personales

> [!question]- 🤔 Mis observaciones de la práctica _(espacio para tus reflexiones)_
>
> - Diferencias teórico vs medido:
> - Errores encontrados:
> - Dudas para el informe:

---

## 📄 Informe

> [!tip] 📄 Informe de la práctica
>
> Completa las tablas de medición (Tabla 1 y tabla de ondas) y tus observaciones de la señal, y entrega junto con el formato de informe oficial del laboratorio.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Metas de la práctica
>
> - [ ] Armo la fuente en modo dual (±15 V) siguiendo la convención de cables (verde referencia, rojo +Vcc, azul −Vcc).
> - [ ] Uso el multímetro FLUKE 179 en continuidad, tensión DC y corriente DC (bornera mA o 10 A según la corriente).
> - [ ] Mido voltaje y corriente DC en un circuito sencillo e identifico la polaridad correcta.
> - [ ] Configuro el generador de funciones y veo ondas sinusoidal, triangular y cuadrada en el osciloscopio.
> - [ ] Uso AUTOSET, MEASURE y CURSOR del osciloscopio para leer Vpp, frecuencia, período y duty cycle.

---

## 📎 Guía oficial (sitio web)

[[../Fundamentos del Laboratorio/PRÁCTICA 1 FESD GUÍA.pdf|PRÁCTICA 1 FESD GUÍA.pdf]]
**Tags:** #practica #laboratorio #EYAG1037 #FESD #ESPOL #unidad1 #multimetro #osciloscopio #fuenteDC
