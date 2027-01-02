---
tags: [unidad2, electronica]
dg-publish: true
---

# ⚡ Semiconductores y Bandas de Energía

## 🎯 Introducción

> [!info] 💡 ¿Qué es la electrónica y por qué importa?
> 
> La **electrónica** es la rama de la física e ingeniería que estudia el comportamiento y control de los electrones en materiales semiconductores, y su aplicación en dispositivos y circuitos. A diferencia de los circuitos eléctricos vistos en la Unidad 1, donde los elementos eran lineales (resistencias, fuentes), la electrónica introduce elementos **no lineales** como diodos y transistores.
> 
> Su historia moderna comienza en los años cuarenta con la introducción del transistor semiconductor, que hizo posible la **miniaturización** de los circuitos y dio origen a toda la electrónica moderna.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-01-01-graph.svg]]
> 
> |Elemento|Tipo|Función principal|
> |:---|:---|:---|
> |**Resistor**|Pasivo lineal|Limitar corriente|
> |**Diodo**|Activo no lineal|Paso unidireccional de corriente|
> |**Transistor**|Activo no lineal|Switch o amplificador|

---

## 📐 Definiciones Formales: Semiconductores y Bandas de Energía

> [!note] 📐 Definiciones clave
>
> - **Semiconductor:** material con resistividad intermedia entre conductor y aislante; el silicio ($E_g=1.1\,\text{eV}$) y el germanio ($E_g=0.67\,\text{eV}$) son los más usados.
> - **Band gap ($E_g$):** energía mínima que necesita un electrón para saltar de la banda de valencia a la banda de conducción.
> - **Conductor y aislante:** en un conductor las bandas se solapan ($E_g\approx0$); en un aislante el band gap supera $5\,\text{eV}$ y los electrones no pueden saltar.
> - **Portadores de carga:** electrones libres en la banda de conducción y huecos (ausencias de electrón) en la banda de valencia.
> - **Semiconductor intrínseco vs. extrínseco:** el intrínseco es silicio puro; el extrínseco está dopado con impurezas para controlar su conductividad.
> - **Dopaje tipo N:** impurezas pentavalentes (fósforo, arsénico) aportan electrones libres; los electrones son mayoritarios y los huecos minoritarios.
> - **Dopaje tipo P:** impurezas trivalentes (boro, aluminio, galio) crean huecos; los huecos son mayoritarios y los electrones minoritarios.
> - **Resistividad controlable:** $R=\rho l/A$; en semiconductores $\rho$ cambia con el dopaje, la temperatura y la luz recibida.

---

## 🔬 Semiconductores

> [!note] 🔬 ¿Qué es un semiconductor?
> 
> Un **semiconductor** es un material cuya conductividad eléctrica está entre la de un conductor (cobre) y un aislante (vidrio). El más usado es el **silicio (Si)**.
> 
> La resistencia de un material semiconductor se calcula con:
> 
> $$R = \frac{\delta \cdot l}{A}$$
> 
> Donde $\delta$ es la resistividad $(\Omega \cdot m)$, $l$ es la longitud de la muestra $(m)$ y $A$ es el área superficial incidente $(m^2)$.
> 
> |Material|Tipo|Resistividad|
> |:---|:---|:---|
> |Cobre|Conductor|$10^{-6}\ \Omega\cdot cm$|
> |Germanio (Ge)|Semiconductor|$50\ \Omega\cdot cm$|
> |Silicio (Si)|Semiconductor|$50\times10^{3}\ \Omega\cdot cm$|
> |Mica|Aislante|$10^{12}\ \Omega\cdot cm$|

---

## 🧱 Estructura Atómica y Bandas de Energía

> [!note] 🧱 Estructura cristalina y enlaces covalentes
> 
> Los semiconductores forman un **cristal** — un sólido organizado por la combinación periódica de átomos. En el silicio, cada átomo comparte sus 4 electrones de valencia con 4 vecinos formando **enlaces covalentes**.
> 
> Los semiconductores tienen un **coeficiente negativo de temperatura**: al aumentar la temperatura, los átomos vibran más y algunos electrones se liberan de sus enlaces, aumentando la conductividad.
>

> [!note] ⚡ Bandas de energía
> 
> Los niveles de energía discretos de los átomos se expanden al cristalizarse en **bandas de energía**. Entre bandas existe una zona prohibida llamada **banda gap** ($E_g$) donde ningún electrón puede existir.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-01-02-graph.svg]]
> 
> |Material|Band gap $E_g$|Comportamiento|
> |:---|:---|:---|
> |**Aislante**|$> 5\text{ eV}$|Electrones no pueden saltar a conducción|
> |**Semiconductor Si**|$1.1\text{ eV}$|Salto posible con energía térmica o luz|
> |**Semiconductor Ge**|$0.67\text{ eV}$|Más fácil de excitar que el Si|
> |**Conductor**|$\approx 0$|Bandas solapadas, electrones libres siempre|

> [!note] 🖼️ Estructura Atómica y Bandas de Energía
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 14 jul 2026, 21_37_00.png]]
> 
> **Pie de imagen:**
>
> 1. El póster resume en una sola lámina la estructura atómica del silicio (4 electrones de valencia, enlace covalente, Z = 14), las bandas de energía de conductor, semiconductor y aislante con su banda gap (solapadas ≈ 0, ≈ 0.1–3 eV, > 3 eV) y cómo las impurezas N (P o Sb) y P (B o Ga) crean portadores libres o huecos.
> 2. Es la versión visual completa de lo visto en las secciones previas.
> 
> **Por qué importa:** fija la cadena átomo → cristal → bandas → dopaje que sostiene todo lo que sigue; sin ella, la unión P-N y el BJT se aprenden de memoria en lugar de entenderse.

---

## 🔩 Tipos de Semiconductores

> [!tip] 🔩 Intrínseco vs Extrínseco
> 
> **Intrínsecos — puros (Si-Si):**
> 
> - Cristal perfecto de silicio con enlaces covalentes.
> - Materiales que se han refinado para reducir impurezas al mínimo.
> - Muy poca conductividad a temperatura ambiente.
> 
> **Extrínsecos — dopados:**
> 
> - Se agrega una impureza controlada (**dopaje**) para crear estados de energía permisibles en la banda prohibida, reduciendo $E_g$ efectivo.
> - Resultado: mayor conductividad controlada.
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-01-03-graph.svg]]
> 

> [!tip] 🔴 Material Tipo N
> 
> Se dopa con impurezas **pentavalentes** (5 electrones de valencia) como Antimonio (Sb) o Fósforo (P).
> 
> - El quinto electrón queda libre — no forma enlace covalente.
> - **Portador mayoritario:** electrones libres (carga negativa).
> - **Portador minoritario:** huecos.
> - Cuando el electrón extra abandona el átomo donador, ese átomo queda con carga positiva neta.
> 
> > [!note] 📌 Nota clave
> >
> > 📌 El material tipo N es eléctricamente neutro en conjunto — los iones positivos fijos compensan los electrones libres.
>

> [!tip] 🔵 Material Tipo P
> 
> Se dopa con impurezas **trivalentes** (3 electrones de valencia) como Boro (B) o Galio (Ga).
> 
> - Solo forma 3 de los 4 enlaces necesarios — queda una **vacancia o hueco**.
> - **Portador mayoritario:** huecos (carga positiva).
> - **Portador minoritario:** electrones.
> 
> > [!tip] 💡 Clave
> >
> > 💡 **Analogía del hueco:** es como un asiento vacío en un bus. El asiento no se mueve, pero cuando alguien lo ocupa deja otro vacío — la "ausencia" se desplaza.

> [!note] 🖼️ Tipos de Semiconductores
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 20 jun 2026, 21_36_55.png]]
> 
> **Pie de imagen:**
>
> 1. El póster desarrolla la clasificación completa del tema.
> 2. Silicio intrínseco (puro), tipo N dopado con pentavalentes (P, As, Sb — portadores mayoritarios electrones) y tipo P dopado con trivalentes (B, Ga, In — portadores mayoritarios huecos), con la analogía del bus, la tabla resumen comparativa y la nota sobre dopantes casi totalmente ionizados a temperatura ambiente.
> 
> **Por qué importa:** es la referencia para no confundir dopante con portador ni mayoritario con minoritario — la base directa para predecir qué pasa al unir un material P con uno N.

---

## 📊 Comparación General

> [!success] 📊 Conductor vs Semiconductor vs Aislante
> 
> |Propiedad|Conductor|Semiconductor|Aislante|
> |:---|:---|:---|:---|
> |**Resistividad**|$\sim 10^{-6}\ \Omega\cdot cm$|$50$ a $50\times10^3\ \Omega\cdot cm$|$10^{12}\ \Omega\cdot cm$|
> |**Ejemplo**|Cobre|Silicio, Germanio|Mica, vidrio|
> |**Band gap**|$\approx 0$|$0.67$ a $1.1\text{ eV}$|$>5\text{ eV}$|
> |**Control**|No controlable|Controlable por dopaje|No controlable|

---

## 📝 Ejercicios Propuestos

> [!question] 📋 Nivel 1 — Básico
>
> **1.** Ordena de menor a mayor resistividad: cobre, silicio y mica.
>
> **2.** ¿Qué semiconductor tiene mayor band gap, el Si ($1.1\,\text{eV}$) o el Ge ($0.67\,\text{eV}$)? ¿Cuál se excita más fácil?
>
> **3.** ¿Qué portadores son mayoritarios en silicio tipo N y en silicio tipo P?
>

> [!success]- ✅ Respuestas · Nivel 1 — Básico
>
> **1.** Cobre $\sim10^{-6}\,\Omega\cdot\text{cm}$ < silicio $50$ a $50\times10^3\,\Omega\cdot\text{cm}$ < mica $\sim10^{12}\,\Omega\cdot\text{cm}$.
>
> **2.** El silicio tiene mayor $E_g$; el germanio se excita más fácil por su menor band gap.
>
> **3.** Tipo N: electrones; tipo P: huecos.
>

> [!question] 📋 Nivel 2 — Intermedio
>
> **1.** Se dopa silicio con fósforo pentavalente. ¿Resulta tipo N o tipo P y por qué?
>
> **2.** Una varilla de silicio tiene $\rho=50\,\Omega\cdot\text{cm}=0.5\,\Omega\cdot\text{m}$, $l=10\,\text{cm}$ y $A=1\,\text{cm}^2$. Calcula su resistencia.
>
> **3.** Explica por qué aumenta la conductividad de un semiconductor al iluminarlo.
>

> [!success]- ✅ Respuestas · Nivel 2 — Intermedio
>
> **1.** Tipo N: el átomo pentavalente tiene un electrón extra que queda libre como portador mayoritario.
>
> **2.** $R=\rho l/A = 0.5\times0.10/(1\times10^{-4}) = 500\,\Omega$.
>
> **3.** Los fotones con energía suficiente generan pares electrón-hueco, aumentando el número de portadores libres y reduciendo la resistividad.
>

> [!question] 📋 Nivel 3 — Avanzado
>
> **1.** ¿Qué longitud de onda máxima puede absorber el silicio con $E_g=1.1\,\text{eV}$? Usa $hc\approx1240\,\text{eV·nm}$.
>
> **2.** Compara conductor, semiconductor y aislante en resistividad, band gap y controlabilidad.
>
> **3.** Un material disminuye rápidamente su resistividad al aumentar la temperatura. ¿Es conductor, semiconductor o aislante?
>

> [!success]- ✅ Respuestas · Nivel 3 — Avanzado
>
> **1.** $\lambda = hc/E_g = 1240/1.1 \approx 1127\,\text{nm}$, en el infrarrojo cercano.
>
> **2.** Conductor: resistividad muy baja y $E_g\approx0$; semiconductor: resistividad media, $E_g$ de $0.67$ a $1.1\,\text{eV}$ y conductividad controlable por dopaje; aislante: resistividad muy alta, $E_g>5\,\text{eV}$ y no controlable.
>
> **3.** Es un semiconductor: al subir la temperatura se liberan más portadores y la resistividad cae (coeficiente negativo).
>

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-01-04-mind.svg]]
> 
> **Se lee así:** el mapa mental condensa la nota en una raíz «Semiconductores» con sus ramas: intrínsecos puros de Si y extrínsecos dopados, tipos N y P con sus dopantes y portadores, bandas de energía y band gap $E_g$, y la aplicación que viene — diodo unión P-N y transistor BJT.
> 
> **Por qué importa:** es el índice visual para repasar antes del examen; cualquier rama que no puedas explicar en voz alta marca la sección que conviene releer.

---

## ✅ Metas de Aprendizaje
> [!note] Nivel Basico
>
> - [ ] Defino semiconductor y distingo conductor vs semiconductor vs aislante por resistividad y Eg.
> - [ ] Explico banda de valencia, conduccion y band gap (Si 1.1 eV, Ge 0.67 eV) con diagrama.
> - [ ] Distingo silicio intrinseco (puro) vs extrinseco (dopado) y por que aumenta la conductividad.
>

> [!note] Nivel Intermedio
>
> - [ ] Diferencio tipo N (donadores P/Sb, electrones mayoritarios) y tipo P (aceptores B/Ga, huecos).
> - [ ] Calculo R = delta·l/A y comparo conductividades de Cu, Ge, Si, mica.
> - [ ] Justifico por que el material dopado sigue neutro pese a tener portadores libres.
>

> [!note] Nivel Avanzado
>
> - [ ] Relaciono coeficiente negativo de temperatura con liberacion de portadores.
> - [ ] Predigo portador mayoritario/minoritario y el ion fijo tras el dopaje.
> - [ ] Conecto bandas y dopaje con la futura union P-N y el BJT.

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u2

> [!note] 🧠 Repasa con Spaced Repetition
>
> - ¿Qué es un semiconductor?::Material con resistividad intermedia entre conductor y aislante, como el silicio o el germanio, cuya conductividad se puede controlar. <!--SR:!2027-02-15,1,250-->
> - ¿Qué es el band gap y cómo varía entre materiales?::Energía para saltar de valencia a conducción; conductor $\approx0$, silicio $1.1\,\text{eV}$, germanio $0.67\,\text{eV}$ y aislante $>5\,\text{eV}$. <!--SR:!2027-02-15,1,250-->
> - ¿Cuáles son los dos tipos de portadores de carga en un semiconductor?::Electrones libres en la banda de conducción y huecos en la banda de valencia. <!--SR:!2027-02-15,1,250-->
> - ¿Qué ocurre al dopar silicio con fósforo pentavalente?::Se obtiene silicio tipo N: cada átomo dona un electrón libre y los electrones son mayoritarios. <!--SR:!2027-02-15,1,250-->
> - ¿Qué ocurre al dopar silicio con boro trivalente?::Se obtiene silicio tipo P: cada átomo genera un hueco y los huecos son mayoritarios. <!--SR:!2027-02-15,1,250-->
> - ¿Cuál conduce con más facilidad a temperatura ambiente, el Si o el Ge, y por qué?::El Ge, porque su band gap ($0.67\,\text{eV}$) es menor que el del Si ($1.1\,\text{eV}$). <!--SR:!2027-02-15,1,250-->
> - ¿Cómo se controla la conductividad de un semiconductor?::Mediante el dopaje, la temperatura y la iluminación, que cambian la cantidad de portadores disponibles. <!--SR:!2027-02-15,1,250-->

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] A. Sedra y K. Smith, _Microelectronic Circuits_, 7th ed. New York, USA: Oxford University Press, 2015, pp. 139–220.
> 
> [2] R. L. Boylestad y L. Nashelsky, _Electrónica: Teoría de Circuitos y Dispositivos Electrónicos_, 10th ed. México: Pearson, 2009, pp. 1–80.
> 
> [3] A. R. Hambley, _Electrical Engineering: Principles and Applications_, 7th ed. Hoboken, NJ, USA: Pearson, 2018, pp. 440–510.
> 
> [4] Ing. Adriana Aguirre Alonso, _Sesión 6,7 — Introducción a la Electrónica_, EYAG1037. Guayaquil, Ecuador: ESPOL — FIEC, 2026.
>

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> Esta nota es la base conceptual para:
> - [[02 - El Diodo - Unión P-N|tipo:ver_también|02 - El Diodo - Unión P-N]] — la unión de un material tipo P con uno tipo N.
> - [[03 - Transistor BJT|tipo:ver_también|03 - Transistor BJT]] — dispositivo de tres terminales formado por dos uniones P-N.
> - Siguiente: [[02 - El Diodo - Unión P-N|tipo:ver_también|02 - El Diodo - Unión P-N]] — union P-N
> - Luego: [[03 - Transistor BJT|tipo:ver_también|03 - Transistor BJT]] y [[04 - Circuitos de Filtrado y Fuentes Lineales|tipo:ver_también|04 - Circuitos de Filtrado y Fuentes Lineales]]

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[02 - El Diodo - Unión P-N|tipo:ver_también|02 - El Diodo - Unión P-N]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #semiconductores #electronica #bandasEnergia #tipoN #tipoP #EYAG1037 #FESD #ESPOL #unidad2
