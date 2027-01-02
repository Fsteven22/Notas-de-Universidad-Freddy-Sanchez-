---
tags: [unidad2, electronica]
dg-publish: true
---

# 🔌 El Diodo — Unión P-N

## 🎯 Introducción

> [!info] 💡 ¿Qué es el diodo?
> 
> El **diodo** se forma al unir un material tipo P con uno tipo N (ver [[01 - Semiconductores y Bandas de Energía]]). Es el elemento semiconductor más básico — un **dispositivo no lineal de dos terminales** que funciona como interruptor (encendido o apagado).
> 
> |Terminal|Región|Polaridad|
> |:---|:---|:---|
> |**Ánodo (+)**|Tipo P|Entrada de corriente convencional|
> |**Cátodo (−)**|Tipo N|Salida de corriente convencional|
> 
> La corriente fluye de **Ánodo → Cátodo** en polarización directa (sentido convencional = flujo de huecos).

> [!note] 🖼️ Introducción
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 14 jul 2026, 21_25_28.png]]
> 
> **Pie de imagen:**
>
> 1. El póster presenta el diodo de un vistazo.
> 2. Qué es (unión P-N que deja pasar corriente en un solo sentido), el símbolo con ánodo y cátodo marcados, la comparación Si ($V_F \approx 0.7\text{ V}$, más usado y robusto) vs Ge ($V_F \approx 0.3\text{ V}$, menor umbral pero más sensible y con más corriente de fuga), y los tipos según aplicación (rectificador, LED, Zener, Schottky, fotodiodo, varactor).
> 
> **Por qué importa:** concentra en una lámina el umbral, la polaridad y los tipos, y evita el error más común de los ejercicios — confundir ánodo con cátodo antes de calcular.

---

## 📐 Definiciones Formales: Diodos y Unión P-N

> [!note] 📐 Definiciones clave
>
> - **Diodo:** dispositivo semiconductor de dos terminales, ánodo y cátodo, que conduce corriente en un solo sentido.
> - **Unión P-N:** interfaz entre un semiconductor tipo P y otro tipo N; al difundir los portadores queda una región sin portadores libres.
> - **Región de vaciamiento:** zona con iones fijos que crea una barrera de potencial: $\approx0.7\,\text{V}$ en silicio y $\approx0.3\,\text{V}$ en germanio a $25\,^\circ\text{C}$.
> - **Polarización directa:** el ánodo es más positivo que el cátodo; se vence la barrera y el diodo conduce corriente apreciable.
> - **Polarización inversa:** el ánodo es más negativo que el cátodo; solo circula una corriente inversa de saturación muy pequeña.
> - **Curva característica I-V:** exponencial en directa a partir del voltaje umbral y prácticamente plana en inversa hasta la ruptura.
> - **Diodo ideal vs. segunda aproximación:** el ideal es cortocircuito en directa y circuito abierto en inversa; el modelo real usa $V_\gamma=0.7\,\text{V}$ (Si) o $0.3\,\text{V}$ (Ge).
> - **Diodo Zener:** opera en la zona de ruptura inversa de forma controlada y se usa para regular o recortar voltajes.
> - **LED:** diodo que emite luz cuando los portadores se recombinan en polarización directa.

---

## 🏗️ Región de Vaciamiento

> [!note] 🏗️ Sin polarización
> 
> Al unirse P y N, huecos y electrones se combinan en la zona de unión formando **pares de iones dipolo**. Esto crea la **región de vaciamiento**: una zona sin portadores libres que actúa como barrera de potencial.
> 
> $$V_{barrera} \approx 0.3\text{ V (Ge)} \qquad V_{barrera} \approx 0.7\text{ V (Si)} \qquad \text{a } 25°C$$
> 
> Con cero polarización: $I = 0$ — la barrera impide el flujo neto de portadores.

---

## 🔋 Polarización del Diodo

> [!warning] 🔋 Polarización inversa
> 
> Se conecta el terminal negativo de la fuente al ánodo (P) y el positivo al cátodo (N).
> 
> **Efecto:**
> 
> - La región de vaciamiento se **ensancha**.
> - La barrera de potencial aumenta.
> - $I_{mayoritarios} = 0$ — los portadores mayoritarios no pueden cruzar.
> - Solo circula una corriente mínima de saturación inversa $I_S$ (del orden de $\mu A$), causada por portadores minoritarios activados térmicamente.
> 
> > [!note] 📌 Nota clave
> >
> > 📌 $I_S$ del silicio es mucho menor que $I_S$ del germanio — el Si es mejor para bloquear corriente inversa.
>

> [!warning] ⚡ Polarización directa
> 
> Se conecta el terminal positivo de la fuente al ánodo (P) y el negativo al cátodo (N).
> 
> **Efecto:**
> 
> - La región de vaciamiento se **reduce**.
> - La barrera de potencial disminuye.
> - Se produce un flujo denso de portadores mayoritarios a través de la unión.
> 
> La corriente del diodo es:
> 
> $$I_D = I_{mayoritarios} - I_S$$
> 
> Para que conduzca, el voltaje aplicado debe superar la barrera:
> 
> |Material|Tensión de umbral|
> |:---|:---|
> |**Silicio (Si)**|$V_{umbral} \approx 0.7\text{ V}$|
> |**Germanio (Ge)**|$V_{umbral} \approx 0.3\text{ V}$|

---

## 📊 Curva Característica I-V

> [!note] 📊 Tres zonas de operación
> 
> La curva muestra tres zonas claramente diferenciadas:
> 
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-02-01-graph.svg]]
> 
> - **Zona directa:** para $V_D > V_{umbral}$, la corriente crece exponencialmente.
> - **Zona inversa:** corriente prácticamente nula ($\approx -I_S$).
> - **Zona de ruptura:** si $V_{inv}$ supera $V_{ruptura}$, la corriente inversa crece bruscamente — destructivo en diodos normales, intencional en Zener.
>

> [!tip] 🔧 Modelos de aproximación del diodo
> 
> Para análisis de circuitos se usan modelos simplificados:
> 
> |Modelo|Directa|Inversa|Cuándo usar|
> |:---|:---|:---|:---|
> |**Ideal (1ª aprox.)**|Cortocircuito $V_D = 0$|Circuito abierto|Análisis rápido|
> |**2ª aproximación**|Fuente de $0.7\text{ V}$ en serie|Circuito abierto|Análisis más preciso|
> 
> > [!note] 📌 Nota clave
> >
> > 📌 **Regla práctica:** diodo ideal en directa = interruptor cerrado; en inversa = interruptor abierto.

> [!note] 🖼️ Curva Característica I-V
>
> ![[../Unidad 0 - Guías y Ejercicios/Figuras/ChatGPT Image 20 jun 2026, 21_45_03.png]]
> 
> **Pie de imagen:**
>
> 1. La infografía recorre el diodo entero.
> 2. Formación de la unión y región de vaciamiento por difusión y recombinación, equilibrio sin polarización con la barrera interna (≈ 0.7 V Si, ≈ 0.3 V Ge), los efectos de polarización directa e inversa sobre esa barrera, y la curva I-V con sus tres zonas (directa, inversa y ruptura) y los parámetros $V_{umbral}$, $I_S$ y $V_{BR}$.
> 
> **Por qué importa:** une en una sola figura formación, polarización y curva — la secuencia completa que el análisis de cualquier circuito con diodos exige dominar antes de elegir un modelo de aproximación.

---

## 💡 Tipos de Diodos

> [!tip] 💡 Variantes del diodo
> 
> |Tipo|Aplicación principal|Nota|
> |:---|:---|:---|
> |**Rectificador**|Convertir CA → CD|El más común|
> |**Zener**|Regulación de voltaje|Opera en ruptura de forma controlada|
> |**LED**|Emisión de luz|Emite fotones al conducir|
> |**Varicap (Varactor)**|Capacitancia variable|Controlada por voltaje inverso|
> 
> > [!tip] 💡 Clave
> >
> > 💡 El **Zener** está diseñado específicamente para operar en la zona de ruptura manteniendo un voltaje constante — por eso se usa como regulador de voltaje.

---

## 📝 Ejercicios Propuestos

> [!example]- ✏️ Ejercicio 1 — Diodo ideal en circuito (Sesión 6,7)
> 
> **Circuito (a):** $V_S = 10\text{ V}$, diodo ideal, $R_L = 1\text{ k}\Omega$.
> 
> |Paso|Acción|
> |:---|:---|
> |**1**|Verificar polarización: $V_S > 0$ → ánodo más positivo que cátodo → **directa**|
> |**2**|Diodo ideal en directa = cortocircuito ($V_D = 0$)|
> |**3**|$I_L = \dfrac{V_S}{R_L} = \dfrac{10}{1000} = 10\text{ mA}$|
> 
> **Circuito (b):** $V_S = 36\text{ V}$, $R_1 = 6\text{ k}\Omega$, $R_2 = 3\text{ k}\Omega$, $R_3 = 1\text{ k}\Omega$, diodo ideal.
> 
> |Paso|Acción|
> |:---|:---|
> |**1**|Verificar polarización: ánodo conectado al nodo entre $R_1$ y $R_2$, cátodo a $R_3$ → asumir **directa**|
> |**2**|Diodo ideal en directa = cortocircuito → $R_2$ queda en paralelo con $R_3$|
> |**3**|$R_{2\|3} = \dfrac{3k \cdot 1k}{3k + 1k} = 0.75\text{ k}\Omega$|
> |**4**|$R_{total} = R_1 + R_{2\|3} = 6k + 0.75k = 6.75\text{ k}\Omega$|
> |**5**|$I_{total} = \dfrac{36}{6750} \approx 5.33\text{ mA}$|
> |**6**|$V_{R_{2\|3}} = 5.33\text{ mA} \times 750\ \Omega = 4\text{ V}$|
> |**7**|$I_{R_3} = \dfrac{4\text{ V}}{1\text{ k}\Omega} = 4\text{ mA}$ → corriente que pasa por $R_3$|
> 
> > [!note] 📌 Nota clave
> >
> > 📌 Verificación: el ánodo está a $4\text{ V}$ y el cátodo también (cortocircuito ideal) → polarización directa confirmada ✅

---

## ✅ Metas de Aprendizaje
> [!note] Nivel Basico
>
> - [ ] Describo la union P-N, la region de vaciamiento y Vbarrera (0.7 V Si, 0.3 V Ge).
> - [ ] Distingo polarizacion directa (vaciamiento se reduce, conduce) vs inversa (se ensancha, Is).
> - [ ] Identifico anodo (P) y catodo (N) y el sentido convencional de corriente.
>

> [!note] Nivel Intermedio
>
> - [ ] Interpreto la curva I-V en sus 3 zonas (directa exponencial, inversa ~-Is, ruptura) y ubico Zener.
> - [ ] Aplico modelo ideal (0 V) y 2a aproximacion (0.7 V) para calcular IL en un circuito con diodo.
> - [ ] Diferencio diodo rectificador, Zener, LED y varicap por aplicacion.
>

> [!note] Nivel Avanzado
>
> - [ ] Resuelvo un circuito con 2-3 resistencias y diodo determinando si conduce antes de calcular.
> - [ ] Justifico por que Is(Si) << Is(Ge) y que implica en bloqueo inverso.
> - [ ] Predigo el comportamiento en ruptura y por que solo el Zener esta disenado para operar ahi.

---

## 🔁 Repaso SR (flashcards)

#flashcards/fesd-u2

> [!note] 🧠 Repasa con Spaced Repetition
>
> - ¿Qué es un diodo y cuáles son sus terminales?::Dispositivo semiconductor de dos terminales que conduce en un sentido; ánodo (tipo P) y cátodo (tipo N). <!--SR:!2027-02-15,1,250-->
> - ¿Qué es la región de vaciamiento de una unión PN?::Zona sin portadores libres, con iones fijos, que crea una barrera de potencial de $\approx0.7\,\text{V}$ en Si y $\approx0.3\,\text{V}$ en Ge. <!--SR:!2027-02-15,1,250-->
> - ¿Cuándo está polarizado en directa un diodo?::Cuando el ánodo es más positivo que el cátodo; se vence la barrera y circula corriente. <!--SR:!2027-02-15,1,250-->
> - ¿Qué pasa en polarización inversa?::La corriente es mínima (saturación inversa) hasta que se alcanza la ruptura. <!--SR:!2027-02-15,1,250-->
> - ¿En qué se diferencia el diodo ideal del modelo real?::El ideal es cortocircuito en directa y circuito abierto en inversa; el real tiene caída umbral de $0.7\,\text{V}$ (Si) o $0.3\,\text{V}$ (Ge). <!--SR:!2027-02-15,1,250-->
> - ¿Para qué se usa un diodo Zener?::Para regular voltaje o recortar picos trabajando en ruptura inversa controlada. <!--SR:!2027-02-15,1,250-->
> - ¿En qué se usa un LED?::Como indicador o iluminación: emite fotones al recombinarse los portadores en polarización directa. <!--SR:!2027-02-15,1,250-->

---

## 📊 Resumen Visual

> [!note] 🖼️ Resumen Visual
>
> ![[../Unidad 0 - Guías y Ejercicios/Diagramas/fesd-u2-02-02-mind.svg]]
> 
> **Se lee así:** el mapa mental resume la nota en una raíz «Diodo unión P-N»: región de vaciamiento, conducción en directa ($I_D$) y bloqueo en inversa ($I_S$), umbrales (0.7 V Si, 0.3 V Ge), ruptura (breakdown), los modelos ideal y de segunda aproximación, y los tipos vistos (Zener, LED, varicap).
> 
> **Por qué importa:** es el índice visual para repasar el diodo de un vistazo; si no puedes explicar en cada rama qué pasa con la corriente, ahí está el hueco antes del examen.

---

## 📚 Referencias

> [!quote] 📖 Fuentes consultadas
> 
> [1] A. Sedra y K. Smith, _Microelectronic Circuits_, 7th ed. New York, USA: Oxford University Press, 2015, pp. 139–220.
> 
> [2] R. L. Boylestad y L. Nashelsky, _Electrónica: Teoría de Circuitos y Dispositivos Electrónicos_, 10th ed. México: Pearson, 2009, pp. 1–80.
>

---

## 🔗 Conexiones

> [!quote] 🔗 Conexiones
>
> - [[01 - Semiconductores y Bandas de Energía|tipo:ver_también|01 - Semiconductores y Bandas de Energía]] — fundamento de la unión P-N.
> - [[03 - Transistor BJT|tipo:ver_también|03 - Transistor BJT]] — dos uniones P-N combinadas forman el transistor.
> - Previo: [[01 - Semiconductores y Bandas de Energía|tipo:prerequisito|01 - Semiconductores y Bandas de Energía]] — base fisica
> - Siguiente: [[03 - Transistor BJT|tipo:ver_también|03 - Transistor BJT]] — dos uniones P-N
> - Adelante: [[06 - Ruido Electrónico e Interferencia|tipo:ver_también|06 - Ruido Electrónico e Interferencia]] y [[04 - Circuitos de Filtrado y Fuentes Lineales|tipo:ver_también|04 - Circuitos de Filtrado y Fuentes Lineales]]

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|⚡ Mapa de contenido]]
> - Índice de la materia: [[../../Índice de Contenido|tipo:referencia|Índice de Contenido]]
> - Siguiente: [[03 - Transistor BJT|tipo:ver_también|03 - Transistor BJT]]
> - Syllabus: [[../../Bienvenida y Syllabus Fundamentos de Electricidad y Sistemas Digitales|tipo:referencia|👋 Bienvenida y Syllabus]]

**Tags:** #diodo #unionPN #regionVaciamiento #zener #LED #varicap #EYAG1037 #FESD #ESPOL #unidad2
