---
tags: [unidad3, circuitos-integrados]
dg-publish: true
---
# 🌀 Integrador, Derivador y Circuitos No Lineales del OPAM

## 🎯 Introducción

> [!info] 💡 ¿Por qué separar lineales con memoria y no lineales?
>
> [[03 - Configuraciones Lineales Básicas del OPAM]] cubrió circuitos **sin memoria** (solo $R$): su salida depende del valor instantáneo de la entrada. Aquí aparecen dos familias distintas del mismo PDF [3]:
>
> 1. **Con memoria ($C$)**: integrador y derivador — la salida depende de la **historia** de la entrada (integral/derivada en el tiempo).
> 2. **No lineales (saturación, diodos)**: comparadores, rectificadores y log/antilog — el OPAM ya **no está en zona lineal**, satura a $\pm V_{sat}$ o usa la exponencial del diodo.
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-04-01-graph.svg]]
> 
> **Se lee así:** El diagrama divide la nota en dos familias: la rama superior, un OPAM con $R$ y $C$, da el integrador ($1/sC$ en realimentación) y el derivador ($C$ en la entrada); la inferior, un OPAM en lazo abierto o con diodo, da comparadores, rectificadores y log/antilog. La topología del circuito te dice a qué familia pertenece antes de hacer cualquier cuenta.
> 
> **Por qué importa:** Clasificar bien la familia es el primer paso para elegir el análisis correcto: cortocircuito virtual para los lineales, saturación ($\pm V_{sat}$) para los no lineales.

---

## 📐 Definiciones Formales: Integrador, Derivador y No Lineales

> [!note] 📐 Definiciones clave
>
> - **Integrador:** OPAM con resistencia en la entrada y capacitor en la realimentación; $\boxed{v_o(t)=-\dfrac{1}{RC}\int_0^t v_i(\tau)\,d\tau+v_o(0)}$.
> - **Constante de tiempo RC:** producto $RC$ que fija la pendiente del integrador y la ganancia del derivador; se mide en segundos.
> - **Derivador:** dual del integrador (capacitor en la entrada y resistencia en la realimentación); $\boxed{v_o(t)=-RC\,\dfrac{dv_i(t)}{dt}}$.
> - **Comparador:** OPAM en lazo abierto (sin realimentación); compara $v_i$ con una referencia y satura la salida en $\pm V_{sat}$.
> - **Comparador con histéresis:** realimentación positiva con divisor; fija dos umbrales $V_{TH}=\dfrac{R_1}{R_1+R_2}V_{sat}$ y $V_{TL}=-\dfrac{R_1}{R_1+R_2}V_{sat}$.
> - **Rectificador de precisión:** OPAM con diodos que rectifica señales pequeñas sin la caída de $0.7\,\text{V}$ del diodo común.
> - **Amplificador logarítmico:** diodo o transistor en la realimentación; $\boxed{v_o=-V_T\ln\left(\dfrac{v_i}{R_1 I_S}\right)}$ con $V_T\approx26\,\text{mV}$ a temperatura ambiente.
> - **Amplificador antilogarítmico (exponencial):** $\boxed{v_o=-R_1 I_S\,e^{v_i/V_T}}$; es el dual del logarítmico.

---

## ➗ Integrador — La salida es la integral de la entrada

> [!note] ∫ Principio (PDF p. 21)
>
> Un **inversor donde $R_2$ se reemplaza por un condensador $C$**. Por cortocircuito virtual ($V_-=0$):
>
> $$i_R = \frac{v_i}{R} = -i_C = -C\frac{dv_o}{dt}$$
>
> $$\boxed{v_o(t) = -\frac{1}{RC}\int_0^t v_i(\tau)\,d\tau + v_o(0)}$$
>

> [!success] 📊 Interpretación
>
> |Entrada $v_i$|Salida $v_o$|
> |:---|:---|
> |Positiva constante|Rampa con pendiente **negativa**|
> |Negativa constante|Rampa con pendiente **positiva**|
> |Cero|$v_o$ se mantiene (memoria)|
> |Sinusoidal|Coseno atenuado por $1/\omega RC$|

### Variante: Integrador Inversor con Condensador Flotante (PDF p. 22)

> [!note] 🧩 Condensador no a masa
>
> El condensador queda **flotante** entre salida y nodo inversor (sin conectar a masa). La ecuación es la misma, pero la condición inicial $v_o(0)$ queda definida por la carga inicial del $C$ flotante.

### Integrador No Inversor (PDF p. 23)

> [!note] ➕ Integrador no inversor
>
> Entrada por $V_+$ con red $R$-$C$; la fórmula gana signo positivo y factor $1/2$ según el divisor del PDF:
>
> $$\boxed{v_o(t) = +\frac{1}{R_{eq}C}\int v_i\,dt}$$
>
> Donde $R_{eq}$ depende de la red resistiva (PDF usa dos $R$ iguales $\Rightarrow$ $v_o = \frac{2}{RC}\int v_i dt$ en esa topología concreta). Lo esencial: **sigue siendo integral, pero sin inversión**.
>

> [!warning] ⚠️ Saturación en el integrador real
>
> Un $v_i$ con componente DC por pequeña que sea se integra hasta saturar el OPAM ($\pm V_{sat}$). En la práctica se añade una $R$ grande en paralelo con $C$ para dar camino DC y evitar deriva — es el **integrador práctico / LPF activo** que ya viste en [[02 - Aplicaciones de los OPAMs - Minimización de Ruido#🌊 Filtros Activos — Extendiendo los Filtros Pasivos|02 - Filtros activos]].

---

## ➗ Derivador — La salida es la derivada de la entrada

> [!note] d/dt Principio (PDF p. 24)
>
> **Dual del integrador**: $C$ en la entrada, $R$ en la realimentación.
>
> $$i_C = C\frac{dv_i}{dt} = -\frac{v_o}{R}$$
>
> $$\boxed{v_o(t) = -RC\,\frac{dv_i(t)}{dt}}$$

### Derivador Inversor (PDF p. 25)

> [!note] 🔁 Inversor derivador
>
> $$v_o = -RC\,\dot{v}_i$$
>
> Si $v_i$ es rampa $\Rightarrow$ $v_o$ es constante.

### Derivador No Inversor (PDF p. 26)

> [!note] ➕ No inversor derivador
>
> Dos condensadores en el PDF (entrada y realimentación diferenciada):
>
> $$\boxed{v_o = +RC\,\frac{dv_i}{dt}}$$
>
> Signo positivo, misma magnitud.
>

> [!warning] ⚠️ El derivador puro es ruidoso
>
> Deriva el **ruido de alta frecuencia** (lo amplifica). Por eso en la práctica se añade una $R$ pequeña en serie con $C$ para limitar la ganancia a alta frecuencia — igual que el integrador necesita $R$ en paralelo con $C$.
>

> [!example]- ✏️ Mini-ejemplo — Integrador vs Derivador
>
> $R=10\text{ k}$, $C=100\text{ nF}$ $\Rightarrow$ $RC=1\text{ ms}$.
> - Integrador: $v_i=1\text{ V}$ DC $\Rightarrow$ $v_o=-1000\,t$ (rampa $-1$ V/ms).
> - Derivador: $v_i=\sin(100t)$ $\Rightarrow$ $v_o=-RC\cdot100\cos(100t)=-0.1\cos(100t)$.

---

## ⚖️ Comparadores — OPAM en lazo abierto (PDF pp. 47-52)

> [!info] ⚖️ Idea central
>
> Sin realimentación negativa el OPAM satura: $v_o = A_{OL}(v_+-v_-)\approx \pm V_{sat}$. Solo distingue **qué entrada es mayor**.

### Detector de Paso por Cero (PDF p. 48)

> [!note] 0️⃣ Paso por cero
>
> Una entrada a $0$ V, la otra es $v_i$. 
> - $v_i>0 \Rightarrow v_o=+V_{sat}$
> - $v_i<0 \Rightarrow v_o=-V_{sat}$
>
> Inversor: $v_o=-A_{OL}v_i$ si $v_i$ va a $V_-$; no inversor: $v_o=+A_{OL}v_i$ si va a $V_+$.

### Comparador con Diodos Zener (PDF p. 49)

> [!note] 🔒 Limitación con Zener
>
> Dos Zener en antiserie a la salida limitan $v_o$ a $\pm(V_Z+0.7\text{ V})$ en vez de $\pm V_{sat}$.
>
> $$v_o = \begin{cases} V_{Z2}+0.7 & v_i>0 \\ -(V_{Z1}+0.7) & v_i<0 \end{cases}$$
>
> Útil para obtener niveles lógicos compatibles.

### Comparador con Tensión de Referencia (PDF pp. 50-51)

> [!note] 🎯 Con $V_{ref}$
>
> $$v_o = A_{OL}(v_i - V_{ref})$$
>
> El umbral ya no es $0$ sino $V_{ref}$ (fijada por divisor o Zener).
> - $v_i>V_{ref}\Rightarrow +V_{sat}$ (limitado por Zener si existe)
> - $v_i<V_{ref}\Rightarrow -V_{sat}$

### Comparador con Histéresis — Schmitt Trigger (PDF p. 52)

> [!note] 🔲 Histéresis (ya viste la motivación en 02)
>
> Realimentación **positiva** por divisor $R_1,R_2$ crea dos umbrales distintos:
>
> $$V_{TH} = \frac{R_1}{R_1+R_2}V_{sat}, \quad V_{TL} = -\frac{R_1}{R_1+R_2}V_{sat}$$
>
> La salida solo cambia cuando $v_i$ supera el umbral correspondiente a su estado actual — **inmunidad a ruido** cerca del umbral.
>

> [!quote] 🔗 Ya cubierto en parte
>
> El comparador con histéresis y su ventaja frente al ruido se desarrolló a fondo en [[02 - Aplicaciones de los OPAMs - Minimización de Ruido#🔲 Comparador con Histéresis — Inmunidad en Señales Digitales|02 - Comparador con histéresis]]. Aquí lo ves en su forma genérica del PDF.

---

## 🔀 Rectificadores de Precisión con OPAM (PDF pp. 53-54)

> [!info] 🔀 ¿Por qué con OPAM?
>
> Un diodo solo rectifica si $v_i>0.7\text{ V}$. Con OPAM el diodo queda dentro del lazo $\Rightarrow$ **rectifica desde $\mu$V** (rectificador de precisión / superdiodo).

### Media Onda (PDF p. 53)

> [!note] ◐ Media onda
>
> Dos diodos $D_1,D_2$ y dos $R$. Para $v_i>0$, $D_1$ conduce, $D_2$ bloquea $\Rightarrow$ $v_o$ sigue a $v_i$; para $v_i<0$, se invierte el camino $\Rightarrow$ $v_o=0$.

### Onda Completa (PDF p. 54)

> [!note] ◑ Onda completa
>
> Dos OPAMs: el primero es media onda, el segundo es sumador que combina $v_i$ y la salida del primero para obtener $|v_i|$.
>
> Estructura: $R_1,R_2$ en primer OPAM + $R_2,R_2$ en segundo.
>

> [!warning] ⚠️ No es fuente lineal
>
> Estos rectificadores son para **señal pequeña** (instrumentación). Para rectificar potencia de red ver [[04 - Circuitos de Filtrado y Fuentes Lineales]] y [[05 - Reguladores en Fuentes Lineales]].

---

## 📈 Amplificadores Logarítmico y Antilogarítmico (PDF pp. 55-58)

### Logarítmico (PDF pp. 55-57)

> [!note] 📈 Log con diodo en realimentación
>
> Diodo en la realimentación del inversor ($V_+$ a masa). Por la ecuación del diodo $I_D=I_S(e^{V_D/V_T}-1)$:
>
> $$v_o = -V_T \ln\left(\frac{v_i}{R_1 I_S}\right)$$
>
> - Solo $v_i>0$.
> - $V_T=kT/q\approx 25\text{ mV}$ a $300\text{ K}$, $I_S$ es corriente de saturación del diodo.
> - Derivación PDF p.57: $v_o/R_1 = I_S e^{-v_o/V_T}$.
>

> [!warning] ⚠️ Sensible a temperatura
>
> $V_T$ y $I_S$ dependen de $T$. En circuitos reales se compensa con un segundo diodo acoplado térmicamente o se usa un transistor apareado.

### Antilogarítmico / Exponencial (PDF p. 58)

> [!note] 📉 Antilog
>
> Diodo en la **entrada** (en serie con $R_1$), resistencia en realimentación:
>
> $$\boxed{v_o = -R_1 I_S\, e^{v_i/V_T}}$$
>

> [!success] 📊 Log + Antilog = Multiplicador analógico
>
> Combinando log, sumador y antilog se puede hacer $v_o\propto v_1\cdot v_2$ o $v_1/v_2$ en dominio analógico — aplicación clásica antes del dominio digital.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
>
> - [ ] Escribo $v_o=-(1/RC)\int v_i dt$ (integrador) y $v_o=-RC\,\dot v_i$ (derivador).
> - [ ] Reconozco un comparador en lazo abierto y predigo $\pm V_{sat}$.
> - [ ] Distingo rectificador de media onda vs onda completa.
>

> [!note] 🎯 Nivel Intermedio
>
> - [ ] Explico por qué el integrador puro se satura y cómo se corrige con $R$ en paralelo con $C$.
> - [ ] Calculo los niveles limitados por Zener ($V_Z+0.7$) y el umbral $V_{ref}$.
> - [ ] Deduzco $v_o=-V_T\ln(v_i/(R I_S))$ a partir de $I_D$.
>

> [!note] 🎯 Nivel Avanzado
>
> - [ ] Diseño un integrador que genere rampa de $1$ V/ms a partir de $1$ V DC eligiendo $RC$.
> - [ ] Justifico cuándo usar comparador con histéresis vs paso por cero según el ruido esperado.
> - [ ] Explico por qué el derivador amplifica ruido y cómo mitigarlo.

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u3

> [!note] 🧠 Repasa con Spaced Repetition
>
> - Escribe la ecuación del integrador con OPAM.::$v_o(t)=-\dfrac{1}{RC}\int_0^t v_i(\tau)\,d\tau+v_o(0)$; una entrada positiva constante produce una rampa negativa. <!--SR:!2027-02-15,1,250-->
> - Escribe la ecuación del derivador con OPAM.::$v_o(t)=-RC\,\dfrac{dv_i(t)}{dt}$; es el dual del integrador (C en entrada, R en realimentación). <!--SR:!2027-02-15,1,250-->
> - ¿Qué diferencia un comparador de un amplificador lineal?::El comparador no tiene realimentación (lazo abierto) y satura la salida en $\pm V_{sat}$ según $v_i$ frente a la referencia. <!--SR:!2027-02-15,1,250-->
> - ¿Qué es la histéresis en un comparador y para qué sirve?::Dos umbrales $V_{TH}$ y $V_{TL}$ por realimentación positiva; evita que el ruido provoque conmutaciones múltiples. <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se obtiene un amplificador logarítmico?::Colocando un diodo o transistor en la realimentación del OPAM: $v_o=-V_T\ln(v_i/(R_1I_S))$. <!--SR:!2027-02-15,1,250-->
> - ¿Qué es un rectificador de precisión?::Un OPAM con diodos que rectifica señales pequeñas sin la caída de $0.7\,\text{V}$ del diodo común. <!--SR:!2027-02-15,1,250-->
> - ¿Qué efecto tiene una entrada constante positiva en un integrador inversor?::El capacitor se carga linealmente y la salida es una rampa con pendiente negativa constante. <!--SR:!2027-02-15,1,250-->

---

## 📝 Ejercicios Propuestos

> [!question] 📋 Nivel 1 — Básico
>
> **1.** Identifica la configuración: OPAM con resistencia en la entrada y capacitor en la realimentación.
>
> **2.** ¿Qué condiciones debe cumplir un OPAM para operar en zona lineal?
>
> **3.** En un integrador inversor, ¿qué forma tiene la salida ante una entrada de tensión constante positiva?
>

> [!success]- ✅ Respuestas · Nivel 1 — Básico
>
> **1.** Es un integrador inversor.
>
> **2.** Realimentación negativa y salida dentro de los límites de alimentación ($\pm V_{sat}$); entonces $V_+\approx V_-$ e $I_{entrada}\approx0$.
>
> **3.** Una rampa lineal con pendiente negativa de valor $-v_i/(RC)$.
>

> [!question] 📋 Nivel 2 — Intermedio
>
> **1.** Integrador inversor con $R=100\,\text{k}\Omega$, $C=1\,\mu\text{F}$ y $v_i=2\,\text{V}$ constante. ¿Cuánto vale la salida a los $0.05\,\text{s}$ si parte de cero?
>
> **2.** Derivador con $R=10\,\text{k}\Omega$, $C=0.01\,\mu\text{F}$ y entrada en rampa de $2\,\text{V/ms}$. Calcula la salida.
>
> **3.** Un OPAM ideal ($A_{OL}=100\,000$) en lazo abierto recibe $1\,\text{mV}$ entre sus entradas y se alimenta con $\pm12\,\text{V}$. ¿Cuál es la salida real?
>

> [!success]- ✅ Respuestas · Nivel 2 — Intermedio
>
> **1.** $RC=0.1\,\text{s}$; pendiente $=-v_i/(RC)=-20\,\text{V/s}$; $v_o(0.05)=-20\times0.05=-1\,\text{V}$.
>
> **2.** $RC=10^4\times10^{-8}=10^{-4}\,\text{s}$; $dv_i/dt=2000\,\text{V/s}$; $v_o=-RC\,dv_i/dt=-0.2\,\text{V}$.
>
> **3.** Teóricamente $100\,000\times1\,\text{mV}=100\,\text{V}$, pero la salida satura en $+12\,\text{V}$.
>

> [!question] 📋 Nivel 3 — Avanzado
>
> **1.** Un integrador inversor con $RC=1\,\text{ms}$ y alimentación $\pm12\,\text{V}$ recibe $v_i=5\sin(2\pi\cdot1000t)$. Calcula la amplitud de la salida sinusoidal en zona lineal.
>
> **2.** En un amplificador logarítmico con $V_T\approx26\,\text{mV}$, ¿cuánto cambia la salida si la entrada se duplica?
>
> **3.** ¿Qué circuito genera una salida proporcional a la derivada de la entrada y cuál a su integral?
>

> [!success]- ✅ Respuestas · Nivel 3 — Avanzado
>
> **1.** $|V_o|=\dfrac{5}{\omega RC}=\dfrac{5}{2\pi\cdot1000\cdot10^{-3}}\approx0.796\,\text{V}$; está lejos de saturar.
>
> **2.** $\Delta v_o=-V_T\ln2\approx-26\,\text{mV}\times0.693\approx-18\,\text{mV}$: una variación aditiva constante independiente del nivel de entrada.
>
> **3.** El derivador (C en entrada, R en realimentación) genera $-RC\,dv_i/dt$; el integrador (R en entrada, C en realimentación) genera $-\frac1{RC}\int v_i\,dt$.
>

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u3-04-02-mind.svg]]
> 
> **Se lee así:** El mapa mental resume la nota en cinco ramas: integrador ($v_o=-\frac{1}{RC}\int v_i\,dt$, con sus variantes flotante y no inversora), derivador ($v_o=-RC\,\dot v_i$), comparadores (paso por cero, Zener, $V_{ref}$, histéresis), rectificadores (media y onda completa) y log/antilog (diodo exponencial). Cada rama anota su fórmula clave y sus trampas habituales.
> 
> **Por qué importa:** Es la hoja de repaso de la nota: si en un ejercicio no sabes si estás frente a un integrador o a un comparador, las ramas del mapa te dan las pistas ($C$ en realimentación vs. lazo abierto).

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
>
> [1] Fco. Javier Hernández Canals, _Amplificador Operacional — Ejercicios Resueltos_, pp. 21-26 y 47-58 (EjREsAmpOp.pdf).
> [2] A. Sedra y K. Smith, _Microelectronic Circuits_, 7th ed., cap. 2 y 17 — integrador/derivador y no lineales.
> [3] R. L. Boylestad y L. Nashelsky, _Electrónica: Teoría de Circuitos_, 10th ed., cap. 10-11.
>

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - Previo: [[03 - Configuraciones Lineales Básicas del OPAM|tipo:prerequisito|03 - Configuraciones Lineales Básicas del OPAM]] — inversor/no inversor/sumadores (base sin $C$).
> - Previo ruido: [[02 - Aplicaciones de los OPAMs - Minimización de Ruido#🌊 Filtros Activos — Extendiendo los Filtros Pasivos|tipo:prerequisito|02 - Filtros activos]] — integrador visto como LPF activo.
> - Siguiente: [[05 - Ejercicios Resueltos y de Oposición|tipo:ejercicio|05 - Ejercicios Resueltos y de Oposición]] — problemas numéricos que usan integrador/derivador.
> - Luego: [[06 - Aplicaciones de Integrados 555 - ADC - PWM|tipo:ver_también|06 - Aplicaciones de Integrados 555 - ADC - PWM]] y [[07 - Lógica fija y tablas de verdad|tipo:ver_también|07 - Lógica fija y tablas de verdad]].

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[06 - Aplicaciones de Integrados 555 - ADC - PWM|tipo:ver_también|06 - Aplicaciones de Integrados 555 - ADC - PWM]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #amplificadorOperacional #integrador #derivador #comparador #rectificador #logaritmico #EYAG1037 #FESD #ESPOL #unidad3
