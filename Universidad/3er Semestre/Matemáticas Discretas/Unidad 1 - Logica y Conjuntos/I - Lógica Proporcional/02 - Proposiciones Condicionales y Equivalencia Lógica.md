---
dg-publish: true
tags: [matematicas-discretas, logica-proposicional, condicional, equivalencia-logica, tautologia, contradiccion, contrarreciproco, leyes-de-morgan, MATG1051]
---

# 🔀 Proposiciones Condicionales y Equivalencia Lógica

## 🎯 El Condicional en Profundidad

> [!info] 📖 Recordatorio: Definición del Condicional
>
> **Fórmula:** $VL(p \rightarrow q) = \max{1 - VL(p),\ VL(q)}$
>
> **Se lee así:** la tabla solo marca **F** en la fila $p = V$, $q = F$: el condicional es una promesa rota únicamente cuando se cumple la hipótesis y falla la conclusión; si $p$ es $F$ la promesa no se exige y la fila vale $V$. La trampa típica es leer "si $p$ entonces $q$" como una causalidad.
> Sean $p$ y $q$ dos proposiciones. El **condicional** $p \rightarrow q$ ("si $p$ entonces $q$") tiene la siguiente tabla de verdad:
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-condicional.png]]
> 
> |$p$|$q$|$p \rightarrow q$|
> |:---:|:---:|:---:|
> |V|V|V|
> |V|F|**F**|
> |F|V|V|
> |F|F|V|
> 
> - $p$ = **hipótesis** (antecedente)
> - $q$ = **conclusión** (consecuente)
> - **Solo es falso** cuando el antecedente es verdadero y el consecuente es falso.
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u1-04-01-graph.svg]]
>
> **En esta nota:** las formas del condicional en lenguaje natural (*solo si*, *es necesario*), sus 3 variantes con equivalencia, y equivalencias lógicas para simplificar — lo que evalúan los ejercicios 7–12 de la Guía 1.
>
> **Ejemplo:** Si $p$ es «llueve» (verdadera) y $q$ es «salgo con paraguas» (falsa), $p \rightarrow q$ es falsa.

---

## 🔤 Formas Equivalentes del Condicional

> [!tip] 🗣️ Distintas Maneras de Expresar "si p entonces q"
> 
> En el lenguaje natural existen muchas formas de expresar un condicional. Todas las siguientes son equivalentes a $p \rightarrow q$:
> 
> |Forma lingüística|Ejemplo concreto|
> |:---|:---|
> |**si** $p$, **entonces** $q$|Si estudias, entonces apruebas.|
> |$q$ **si** $p$|Apruebas si estudias.|
> |$p$ **solo si** $q$|Estudias solo si apruebas.|
> |$q$ **es necesario para** $p$|Aprobar es necesario para haber estudiado.|
> |$p$ **es suficiente para** $q$|Estudiar es suficiente para aprobar.|
> |**una condición necesaria para** $p$ **es** $q$|Una condición necesaria para estudiar es aprobar.|
> |**una condición suficiente para** $q$ **es** $p$|Una condición suficiente para aprobar es estudiar.|
> 
> > [!example] 🟢 Ejemplo
> >
> > ⚠️ **Clave para no confundirse:**
> > 
> > - "**Necesario para $p$**" → el resultado va en $q$ (consecuente)
> > - "**Suficiente para $q$**" → la causa va en $p$ (antecedente)

> [!example] ✏️ Práctica: Convertir a la forma estándar
> 
> Escriba en la forma **"si $p$ entonces $q$"** cada proposición:
> 
> |Proposición|Identificación|Forma estándar|
> |:---|:---|:---|
> |Una condición necesaria para que comience el verano es que termine el calor.|$p$: comienza el verano; $q$: termina el calor|Si comienza el verano, entonces termina el calor.|
> |Alan aprobó el examen de Álgebra si estudió todos los temas.|$p$: estudió todos los temas; $q$: aprobó el examen|Si Alan estudió todos los temas, entonces aprobó el examen de Álgebra.|
> |Hace calor solo si está lloviendo.|$p$: hace calor; $q$: está lloviendo|Si hace calor, entonces está lloviendo.|
> |Para que 17 sea menor que 12 es suficiente que 17 sea primo.|$p$: 17 es primo; $q$: 17 es menor que 12|Si 17 es primo, entonces 17 es menor que 12.|
> |Una condición necesaria para que Luisa visite Salinas es que viaje a Manta.|$p$: Luisa visita Salinas; $q$: viaja a Manta|Si Luisa visita Salinas, entonces viaja a Manta.|
> |Para comer sano es suficiente adelgazar.|$p$: adelgazo; $q$: como sano|Si adelgazo, entonces como sano.|

---


> [!note] 🔁 Mapa — Derivadas de p → q
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u1-04-02-graph.svg]]
>
> **Se lee así:** solo la contrapositiva conserva el valor; recíproca e inversa son independientes.

---

## 🔁 Proposiciones Derivadas del Condicional

> [!note] 📐 Recíproco, Inverso y Contrarrecíproco
> 
> Dado el condicional $p \rightarrow q$, se definen tres proposiciones relacionadas:
> 
> |Proposición|Simbología|Nombre|
> |:---|:---|:---|
> |$p \rightarrow q$|—|**Original**|
> |$q \rightarrow p$|—|**Recíproco** (conversa)|
> |$\neg p \rightarrow \neg q$|—|**Inverso**|
> |$\neg q \rightarrow \neg p$|—|**Contrarrecíproco**|
> 
> **Relaciones de equivalencia:**
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u1-04-03-graph.svg]]
> 
> > [!example] 🟢 Ejemplo
> >
> > ✅ El original y su contrarrecíproco son **lógicamente equivalentes**.  
> > ✅ El recíproco y el inverso son **lógicamente equivalentes** entre sí.  
> > ❌ El original y el recíproco **no son equivalentes** en general.

> [!example] 🧮 Verificación mediante tabla de verdad
> 
> Verifiquemos que $p \rightarrow q \equiv \neg q \rightarrow \neg p$:
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-condicional-contrapositiva.png]]
> 
> |$p$|$q$|$\neg p$|$\neg q$|$p \rightarrow q$|$\neg q \rightarrow \neg p$|
> |:---:|:---:|:---:|:---:|:---:|:---:|
> |V|V|F|F|**V**|**V**|
> |V|F|F|V|**F**|**F**|
> |F|V|V|F|**V**|**V**|
> |F|F|V|V|**V**|**V**|
> 
> Las columnas son idénticas → $p \rightarrow q \equiv \neg q \rightarrow \neg p$ ✅
> 
> Y que el recíproco $q \rightarrow p$ **NO** es equivalente al original:
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-condicional-reciproco.png]]
> 
> |$p$|$q$|$p \rightarrow q$|$q \rightarrow p$|
> |:---:|:---:|:---:|:---:|
> |V|V|V|V|
> |V|F|**F**|**V**|
> |F|V|**V**|**F**|
> |F|F|V|V|
> 
> Las columnas difieren → $p \rightarrow q \not\equiv q \rightarrow p$ ❌

> [!example] ✏️ Ejemplo aplicado: Recíproco y Contrarrecíproco
> 
> Sea la proposición: **"Si nieva, entonces hace frío."**
> 
> |Tipo|Enunciado|Equivalente al original|
> |:---|:---|:---|
> |**Original**|Si nieva, entonces hace frío.|—|
> |**Recíproco**|Si hace frío, entonces nieva.|❌ No|
> |**Inverso**|Si no nieva, entonces no hace frío.|❌ No|
> |**Contrarrecíproco**|Si no hace frío, entonces no nieva.|✅ Sí|

---

## 💡 Verdadero por Omisión

> [!warning] ⚠️ Condicional Vacuamente Verdadero
> 
> Una proposición condicional $p \rightarrow q$ que es verdadera **porque el antecedente $p$ es falso** se dice que es **verdadera por omisión** (o _vacuamente verdadera_ / _superficialmente verdadera_).
> 
> **Ejemplos:**
> 
> |Condicional|$VL(p)$|$VL(q)$|$VL(p \rightarrow q)$|Tipo|
> |:---|:---:|:---:|:---:|:---|
> |Si $2 + 2 = 5$ entonces el sol es frío.|F|F|**V**|Vacuamente verdadera|
> |Si $2 + 2 = 5$ entonces el sol es caliente.|F|V|**V**|Vacuamente verdadera|
> |Si $2 + 2 = 4$ entonces el sol es caliente.|V|V|**V**|Verdadera normalmente|
> |Si $2 + 2 = 4$ entonces el sol es frío.|V|F|**F**|Falsa|

> [!note] 📖 Verdadero por omisión
>
> **Se lee así:** "verdadero por omisión" no es un elogio: con el antecedente falso el condicional vale $V$ de forma vacía —"si $2 + 2 = 5$ entonces el sol es frío" es $V$ porque la hipótesis nunca se cumple, no porque el sol esté frío.
> 💡 En lógica, cuando el antecedente es falso, "no se promete nada", por eso el condicional es verdadero independientemente del consecuente.

---

## ⚖️ Equivalencia Lógica

> [!info] 📖 Definiciones Fundamentales
> 
> **Se lee así:** $P \equiv Q$ no es una equivalencia de palabras sino de columnas: ambas formas deben dar el mismo valor lógico en **todas** las filas de la tabla, por eso equivale a que $P \leftrightarrow Q$ sea una tautología. La trampa es "verificarlo" con un solo caso.
> **Forma proposicional:** Cualquier expresión $P$ obtenida a partir de variables proposicionales $p_1, p_2, \ldots, p_n$ usando conectivos lógicos de forma adecuada.
> 
> **Equivalencia lógica:** Sean $P$ y $Q$ dos formas proposicionales. Se dice que $P$ y $Q$ son **lógicamente equivalentes**, denotado $P \equiv Q$ (o $P \Leftrightarrow Q$), si tienen los **mismos valores lógicos** para **todos** los posibles valores de las variables.
> 
> **Equivalente:** Dicho de otra forma: $P \equiv Q$ si y solo si $P \leftrightarrow Q$ es una **tautología**.
>
> **Ejemplo:** Las formas $p \rightarrow q$ y $\neg q \rightarrow \neg p$ son equivalentes porque $(p \rightarrow q) \leftrightarrow (\neg q \rightarrow \neg p)$ es una tautología.
>
> **Tautología:** Forma proposicional que es **siempre verdadera**.  
> **Contradicción:** Forma proposicional que es **siempre falsa**.

> [!example] ✅ Verificar $\neg(p \rightarrow q) \equiv p \wedge \neg q$
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-negacion-condicional.png]]
> 
> |$p$|$q$|$\neg q$|$p \rightarrow q$|$\neg(p \rightarrow q)$|$p \wedge \neg q$|
> |:---:|:---:|:---:|:---:|:---:|:---:|
> |V|V|F|V|F|F|
> |V|F|V|**F**|**V**|**V**|
> |F|V|F|V|F|F|
> |F|F|V|V|F|F|
> 
> Las columnas $\neg(p \rightarrow q)$ y $p \wedge \neg q$ son idénticas → $\neg(p \rightarrow q) \equiv p \wedge \neg q$ ✅
> 
> **Aplicación:** Para negar la proposición "Si Laura va al gym entonces está en forma":
> 
> Sea $p$: "Laura va al gym" y $q$: "Laura está en forma."
> 
> $$\neg(p \rightarrow q) \equiv p \wedge \neg q$$
> 
> → **"Laura va al gym y (pero) no está en forma."**

---

## 📋 Principales Equivalencias Lógicas

> [!success] 🏛️ Tabla de Equivalencias (Leyes del Álgebra Proposicional)
> 
> ### Leyes de Identidad
> 
> |Ley|Expresión|
> |:---|:---|
> |Identidad $\vee$|$p \vee F \equiv p$|
> |Identidad $\wedge$|$p \wedge V \equiv p$|
> 
> ### Leyes de Dominación
> 
> |Ley|Expresión|
> |:---|:---|
> |Dominación $\vee$|$p \vee V \equiv V$|
> |Dominación $\wedge$|$p \wedge F \equiv F$|
> 
> ### Leyes de Idempotencia
> 
> |Ley|Expresión|
> |:---|:---|
> |Idempotencia $\vee$|$p \vee p \equiv p$|
> |Idempotencia $\wedge$|$p \wedge p \equiv p$|
> 
> ### Leyes de Complemento
> 
> |Ley|Expresión|Tipo|
> |:---|:---|:---|
> |Complemento $\vee$|$p \vee \neg p \equiv V$|Tautología|
> |Complemento $\wedge$|$p \wedge \neg p \equiv F$|Contradicción|
> |Doble negación|$\neg(\neg p) \equiv p$|—|
> 
> ### Leyes Conmutativas
> 
> |Ley|Expresión|
> |:---|:---|
> |Conmutativa $\vee$|$p \vee q \equiv q \vee p$|
> |Conmutativa $\wedge$|$p \wedge q \equiv q \wedge p$|
> 
> ### Leyes Asociativas
> 
> |Ley|Expresión|
> |:---|:---|
> |Asociativa $\vee$|$(p \vee q) \vee r \equiv p \vee (q \vee r)$|
> |Asociativa $\wedge$|$(p \wedge q) \wedge r \equiv p \wedge (q \wedge r)$|
> 
> ### Leyes Distributivas
> 
> |Ley|Expresión|
> |:---|:---|
> |Distributiva $\vee$ sobre $\wedge$|$p \vee (q \wedge r) \equiv (p \vee q) \wedge (p \vee r)$|
> |Distributiva $\wedge$ sobre $\vee$|$p \wedge (q \vee r) \equiv (p \wedge q) \vee (p \wedge r)$|
> 
> ### [[01 - Algebra de Proposiciones|Leyes de De Morgan]]
> 
> |Ley|Expresión|
> |:---|:---|
> |De Morgan 1|$\neg(p \vee q) \equiv \neg p \wedge \neg q$|
> |De Morgan 2|$\neg(p \wedge q) \equiv \neg p \vee \neg q$|
> 
> ### Leyes de Absorción
> 
> |Ley|Expresión|
> |:---|:---|
> |Absorción $\vee$|$p \vee (p \wedge q) \equiv p$|
> |Absorción $\wedge$|$p \wedge (p \vee q) \equiv p$|
> 
> ### Equivalencias con el Condicional
> 
> |Nombre|Expresión|
> |:---|:---|
> |Condicional como disyunción|$p \rightarrow q \equiv \neg p \vee q$|
> |Negación del condicional|$\neg(p \rightarrow q) \equiv p \wedge \neg q$|
> |Contrarrecíproco|$p \rightarrow q \equiv \neg q \rightarrow \neg p$|
> |Bicondicional descompuesto|$p \leftrightarrow q \equiv (p \rightarrow q) \wedge (q \rightarrow p)$|
> |Disyunción exclusiva|$p \veebar q \equiv (p \wedge \neg q) \vee (q \wedge \neg p)$|

---

## 🔍 Verificación de Equivalencias

> [!example] 🧮 Ejemplo 1: $p \rightarrow q \equiv \neg p \vee q$
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-condicional-disjuncion.png]]
> 
> |$p$|$q$|$\neg p$|$p \rightarrow q$|$\neg p \vee q$|
> |:---:|:---:|:---:|:---:|:---:|
> |V|V|F|V|V|
> |V|F|F|**F**|**F**|
> |F|V|V|V|V|
> |F|F|V|V|V|
> 
> Columnas idénticas → $p \rightarrow q \equiv \neg p \vee q$ ✅

> [!example] 🧮 Ejemplo 2: $p \leftrightarrow q \equiv (p \rightarrow q) \wedge (q \rightarrow p)$
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-bicondicional-equivalencia.png]]
> 
> |$p$|$q$|$p \leftrightarrow q$|$p \rightarrow q$|$q \rightarrow p$|$(p \rightarrow q) \wedge (q \rightarrow p)$|
> |:---:|:---:|:---:|:---:|:---:|:---:|
> |V|V|V|V|V|V|
> |V|F|F|F|V|F|
> |F|V|F|V|F|F|
> |F|F|V|V|V|V|
> 
> Columnas idénticas → $p \leftrightarrow q \equiv (p \rightarrow q) \wedge (q \rightarrow p)$ ✅

> [!example] 🧮 Ejemplo 3: $p \veebar q \equiv (p \wedge \neg q) \vee (q \wedge \neg p)$
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-disjuncion-exclusiva-equivalencia.png]]
> 
> |$p$|$q$|$\neg p$|$\neg q$|$p \veebar q$|$p \wedge \neg q$|$q \wedge \neg p$|$(p \wedge \neg q) \vee (q \wedge \neg p)$|
> |:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
> |V|V|F|F|F|F|F|F|
> |V|F|F|V|V|V|F|V|
> |F|V|V|F|V|F|V|V|
> |F|F|V|V|F|F|F|F|
> 
> Columnas idénticas → $p \veebar q \equiv (p \wedge \neg q) \vee (q \wedge \neg p)$ ✅

> [!example] 🧮 Ejemplo 4: $(p \rightarrow q) \rightarrow r \not\equiv p \rightarrow (q \rightarrow r)$
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-tres-proposiciones.png]]
> 
> |$p$|$q$|$r$|$p \rightarrow q$|$(p \rightarrow q) \rightarrow r$|$q \rightarrow r$|$p \rightarrow (q \rightarrow r)$|
> |:---:|:---:|:---:|:---:|:---:|:---:|:---:|
> |V|V|V|V|V|V|V|
> |V|V|F|V|**F**|F|**F**|
> |V|F|V|F|V|V|V|
> |V|F|F|F|**V**|V|**V**|
> |F|V|V|V|V|V|V|
> |F|V|F|V|**F**|F|**V**|
> |F|F|V|V|V|V|V|
> |F|F|F|V|**F**|V|**V**|
> 
> Las columnas difieren (fila 6) → $(p \rightarrow q) \rightarrow r \not\equiv p \rightarrow (q \rightarrow r)$ ❌

---

## 🏷️ Tautologías y Contradicciones

> [!note] 📖 Definiciones y Ejemplos
> 
> **Tautología:** Forma proposicional cuya columna final en la tabla de verdad es **toda V**.  
> **Contradicción:** Forma proposicional cuya columna final es **toda F**.
> 
> **Ejemplos de tautologías clásicas:**
> 
> |Nombre|Expresión|
> |:---|:---|
> |Tercio excluido|$p \vee \neg p$|
> |[[01 - Reglas de Inferencia]] — Modus Ponens|$(p \wedge (p \rightarrow q)) \rightarrow q$|
> |Modus Tollens|$(\neg q \wedge (p \rightarrow q)) \rightarrow \neg p$|
> |Silogismo hipotético|$((p \rightarrow q) \wedge (q \rightarrow r)) \rightarrow (p \rightarrow r)$|
> |Adición|$p \rightarrow (p \vee q)$|
> |Simplificación|$(p \wedge q) \rightarrow p$|
> 
> **Ejemplo de contradicción:**
> 
> |Nombre|Expresión|
> |:---|:---|
> |Contradicción|$p \wedge \neg p$|

> [!example] 🧮 Verificación: $p \vee \neg p$ es tautología
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-tautologia.png]]
> 
> |$p$|$\neg p$|$p \vee \neg p$|
> |:---:|:---:|:---:|
> |V|F|**V**|
> |F|V|**V**|
> 
> Siempre verdadera → es una tautología ✅

> [!example] 🧮 Verificación: Modus Ponens $(p \wedge (p \rightarrow q)) \rightarrow q$
> 
> ![[../../Unidad 0 - Guias y Ejercicios/Figuras/tabla-verdad-modus-ponens.png]]
> 
> |$p$|$q$|$p \rightarrow q$|$p \wedge (p \rightarrow q)$|$(p \wedge (p \rightarrow q)) \rightarrow q$|
> |:---:|:---:|:---:|:---:|:---:|
> |V|V|V|V|**V**|
> |V|F|F|F|**V**|
> |F|V|V|F|**V**|
> |F|F|V|F|**V**|
>
> **Se lee así:** La última columna es $V$ en todas las filas, así que $(p \wedge (p \rightarrow q)) \rightarrow q$ es una tautología y el modus ponens es válido ✅

---

## 🗺️ Mapa Conceptual

> [!note] 🗺️ Diagrama — ️ Mapa Conceptual
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u1-04-04-graph.svg]]
> **Se lee así:** del nodo "Proposición condicional $p \to q$" salen tres ramas: formas lingüísticas equivalentes (*q si p*, *p solo si q*, *q necesario para p*, *p suficiente para q*), las variantes derivadas —recíproco $q \to p$ ❌ e inverso $\neg p \to \neg q$ ❌ no equivalen al original, contrarrecíproco $\neg q \to \neg p$ ✅ sí— y las equivalencias como $p \to q \equiv \neg p \vee q$.
> **Por qué importa:** la única variante marcada ✅ (el contrarrecíproco) es la que te deja demostrar por contrapositiva.

---

## 📊 Resumen de Equivalencias Clave

> [!note] 🗺️ Diagrama — Resumen de Equivalencias Clave
>
> ![[../../Unidad 0 - Guias y Ejercicios/Diagramas/dis-u1-04-05-graph.svg]]
> **Se lee así:** cinco familias de equivalencias —Condicional ($p \to q \equiv \neg p \vee q$, su negación $p \wedge \neg q$ y contrarrecíproco, con el recíproco marcado "NO equiv"), Bicondicional ($p \leftrightarrow q \equiv (p \to q) \wedge (q \to p)$), De Morgan, Tautologías (con Modus Ponens y Modus Tollens) y Contradicciones ($p \wedge \neg p$ siempre F).
> **Por qué importa:** es la hoja de referencia de los ejercicios 7–12: identifica la familia y aplica la identidad en lugar de construir la tabla completa.

---

## 📝 Ejercicios Propuestos (Guía 1)

> [!example] ✏️ Ejercicio 1 — Traducción + 3 variantes (Guía 1, ej. 7)
>
> $p$: 10% descuento predial; $q$: cancelo en enero. Formaliza "Obtengo el descuento, dado que cancelo en enero" y da recíproca, inversa y contrarrecíproca en formal y común.
>
> > [!success]- ✅ Solución guiada
> >
> > Formal: $q \to p$. Recíproca $p \to q$ ("si obtengo el descuento, entonces cancelé en enero"). Inversa $\neg q \to \neg p$. Contrarrecíproca $\neg p \to \neg q$ (única equivalente).

> [!example] ✏️ Ejercicio 2 — Validez con trofeo (Guía 1, ej. 8)
>
> "Si no llueve o no hay niebla, la carrera se realiza y sigue. Si se realiza, se entrega el trofeo. No se entregó. ∴ Llovió." ¿Válido?
>
> > [!success]- ✅ Solución guiada
> >
> > Sean $p$: llueve, $q$: hay niebla, $r$: se realiza, $s$: se entrega. Premisas: $(\neg p \vee \neg q) \to r$, $r \to s$, $\neg s$. Por Tollens en la 2da: $\neg r$; por Tollens en la 1ra: $\neg(\neg p \vee \neg q) \equiv p \wedge q$. Luego $p$: **llovió. Válido** (Modus Tollens ×2).

> [!example] ✏️ Ejercicio 3 — Submarinistas (Guía 1, ej. 9)
>
> Formaliza y decide: mar calmo + sin tormenta → buena visibilidad; buena visibilidad → bajamos a 50m; expertos → tiburones no preocupan; somos expertos; no bajamos o nos preocupan. ∴ Mar agitado o hay tormenta.
>
> > [!success]- ✅ Solución guiada
> >
> > $m$: mar agitado, $t$: tormenta, $v$: buena visibilidad, $b$: bajar, $e$: expertos, $s$: preocupan. De $\neg b \vee s$ con $e$ y $e \to \neg s$: $\neg b$. Con $v \to b$: $\neg v$. Con $(\neg m \wedge \neg t) \to v$: $\neg(\neg m \wedge \neg t) \equiv m \vee t$. **Válido.**

---

---

## ⚠️ Errores Comunes y Principios

> [!danger] ❌ Error 1: Tratar recíproca o inversa como equivalentes (viola **equivalencia real**)
>
> - ❌ **EL ERROR ESTÁ AQUÍ:** asumir que $q \to p$ o $\neg p \to \neg q$ "dicen lo mismo" que $p \to q$.
> - ✅ Así sí: la única equivalente es la **contrarrecíproca** $\neg q \to \neg p$; recíproca e inversa son falacias clásicas.

> [!danger] ❌ Error 2: Traducir "solo si" al revés (viola **traducción del condicional**)
>
> - ❌ **EL ERROR ESTÁ AQUÍ:** "$p$ solo si $q$" formalizado como $q \to p$.
> - ✅ Así sí: "$p$ solo si $q$" es $p \to q$ ($p$ no puede ser $V$ sin $q$); "es necesario" marca el consecuente.

> [!danger] ❌ Error 3: Declarar tautología con una fila (viola **verificación completa**)
>
> - ❌ **EL ERROR ESTÁ AQUÍ:** ver una fila $V$ y concluir tautología sin la tabla entera.
> - ✅ Así sí: tautología exige **todas** las filas $V$ ($2^n$ filas); una sola $V$ no prueba nada.

---

## ✅ Metas de Aprendizaje

> [!note] 🎯 Nivel Básico
>
> - [ ] Escribo recíproca, inversa y contrarrecíproca y digo cuál equivale.
> - [ ] Traduzco "solo si", "es necesario" y "a menos que" a $\to$.
> - [ ] Verifico equivalencias con tabla completa.

> [!note] 🎯 Nivel Intermedio
>
> - [ ] Simplifico cadenas de condicionales con $p \to q \equiv \neg p \vee q$ + De Morgan.
> - [ ] Formalizo argumentos en lenguaje natural (submarinistas, ej. 7–9) y decido validez.

---

## 🔁 Repaso SR (flashcards)

#flashcards/discretas-u1

> [!note] 🧠 Repasa con el plugin Spaced Repetition
>
> - ¿Variante equivalente al condicional?::Solo la contrarrecíproca $\neg q \to \neg p$. <!--SR:!2027-02-15,1,250-->
> - ¿"$p$ solo si $q$" es…?::$p \to q$ (q es necesaria para p). <!--SR:!2027-02-15,1,250-->
> - ¿Recíproca de $p \to q$?::$q \to p$ — NO equivalente. <!--SR:!2027-02-15,1,250-->
> - ¿Tautología exige qué?::Toda la columna $V$ en las $2^n$ filas. <!--SR:!2027-02-15,1,250-->
> - ¿$VL(p \to q)$ con la fórmula max?::$\max(1 - VL(p), VL(q))$. <!--SR:!2027-02-15,1,250-->
> - ¿Guía 1 ej. 7–9 qué evalúan?::Traducción del condicional y validez de argumentos. <!--SR:!2027-02-15,1,250-->

---

## 🔗 Seguir estudiando

> [!info] 📚 Seguir estudiando
>
> - Mapa de contenido: [[../../Matemáticas Discretas|tipo:referencia|Matemáticas Discretas]]
> - Anterior: [[01 - Proposiciones y conectivos|tipo:prerequisito|01 - Proposiciones y conectivos]]
> - Siguiente: [[01 - Algebra de Proposiciones|tipo:ver_también|01 - Algebra de Proposiciones]]

---

## 📚 Referencias

> [!quote] 📖 Fuentes
>
> - Rosen, *Discrete Mathematics and Its Applications* — cap. 1 (condicional, equivalencias, tautologías).
> - Material de clase MATG1051: formas en lenguaje natural y Guía 1 (ej. 7–9).

---

**Tags:** #matematicas-discretas #logica-proposicional #condicional #equivalencia-logica #tautologia #contradiccion #contrarreciproco #leyes-de-morgan #MATG1051
