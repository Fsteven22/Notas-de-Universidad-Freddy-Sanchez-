---
dg-publish: true
tags: [MATG1049, algebra-lineal, unidad1, sel, sistemas-ecuaciones-lineales]
version: "3.0.0"
changelog:
  - v: "3.0.0"
    date: "2026-12-30"
    changes: "Ejemplo completo fiel al MAESTRO v3 — R1–R24, 12 módulos activos, $$ $$, tablas en callouts, Pie de imagen, R18 fix mermaid, snippets metadata, flashcards SR, enlaces tipados, métricas, versionado, sin bloques código en matemáticas, tablas en callouts anidados, Pie de imagen unificado, R18 fix mermaid, snippets metadata, flashcards SR, enlaces tipados, métricas, versionado."
  - v: "2.0.0"
    date: "2026-12-30"
    changes: "Reescritura MAESTRO v2 (R17–R24, M-MATEMATICAS, M-MERMAID, M-DATOS-VISUALES)"
  - v: "1.0.0"
    date: "2026-11-01"
    changes: "Versión original SBD-pattern"
quality:
  read_time_min: 25
  difficulty: 3
  completeness: 1.00
  prerequisites:
    - Aritmética básica
    - Álgebra elemental
    - Geometría analítica básica
---

# 📐 Sistemas de Ecuaciones Lineales (S.E.L.)

> [!note] 📋 Info de la nota
> - **Versión:** 3.0.0 (2026-12-30)
> - **Tiempo lectura:** 25 min
> - **Dificultad:** 3/5 (intermedio)
> - **Completitud:** 1.00
> - **Prerequisitos:**
>   - Aritmética básica
>   - Álgebra elemental
>   - Geometría analítica básica

---

## 🎯 Introducción

> [!info] 💡 ¿Qué es un Sistema de Ecuaciones Lineales?
> Un **Sistema de Ecuaciones Lineales (S.E.L.)** es un conjunto de dos o más ecuaciones lineales con las mismas incógnitas que deben satisfacerse simultáneamente. Encontrar la solución significa hallar los valores de las incógnitas que hacen verdaderas todas las ecuaciones al mismo tiempo.

> [!note] 💡 Analogías útiles
>
> - **Intersección de caminos:** Cada ecuación es un "camino"; la solución es donde todos se encuentran.
> - **Sistema de restricciones:** Requisitos que deben cumplirse todos a la vez.
> - **Balance simultáneo:** Múltiples balanzas que deben equilibrarse juntas.

---

## 📋 Definiciones Formales

### 🔢 Forma General de un Sistema

> [!note] 📋 Estructura Matemática
> Un sistema de **m ecuaciones** con **n incógnitas** se escribe:
>
> $$
> \begin{cases}
> a_{11}x_1 + a_{12}x_2 + \cdots + a_{1n}x_n = b_1 \\
> a_{21}x_1 + a_{22}x_2 + \cdots + a_{2n}x_n = b_2 \\
> \quad\vdots \\
> a_{m1}x_1 + a_{m2}x_2 + \cdots + a_{mn}x_n = b_m
> \end{cases}
> $$

> [!note] 📋 Componentes
>
> | Símbolo | Significado |
> |:---|:---|
> | $x_1, x_2, \dots, x_n$ | Incógnitas / variables |
> | $a_{ij}$ | Coeficientes (multiplican variables) |
> | $b_i$ | Términos independientes (lado derecho) |
> | $m$ | Número de ecuaciones |
> | $n$ | Número de incógnitas |
>
> **Notación de índices:**
> - Primer subíndice $i$: número de ecuación ($1 \le i \le m$)
> - Segundo subíndice $j$: número de variable ($1 \le j \le n$)
> - Ejemplo: $a_{23}$ = coeficiente de $x_3$ en la 2ª ecuación.

### ✅ Ejemplos de Sistemas

> [!example] 🎯 Casos Representativos
>
> **Sistema 2×2 (2 ecuaciones, 2 incógnitas):**
> $$
> \begin{cases}
> 2x + 3y = 7 \\
> x - y = 1
> \end{cases}
> $$
>
> **Sistema 3×3:**
> $$
> \begin{cases}
> 2x + 3y - z = 5 \\
> x - 2y + 4z = 1 \\
> 3x + y + 2z = 7
> \end{cases}
> $$
>
> **Sistema rectangular 3×2 (sobredeterminado):**
> $$
> \begin{cases}
> x + 2y = 3 \\
> 2x - y = 1 \\
> 3x + y = 5
> \end{cases}
> $$
>
> **Sistema rectangular 2×3 (subdeterminado):**
> $$
> \begin{cases}
> x + y + z = 6 \\
> 2x - y + 3z = 14
> \end{cases}
> $$

### 🔗 Conexión con Matrices

> [!tip] 📊 Notación Matricial
> Un sistema se expresa en forma matricial compacta:
>
> **$$AX = B$$**
>
> > [!note] 📋 Componentes matriciales
> >
> > **$$A = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\> \vdots & \vdots & \ddots & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{mn} \end{pmatrix}$$**
> > **$$X = \begin{pmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{pmatrix}$$**
> > **$$B = \begin{pmatrix} b_1 \\ b_2 \\ \vdots \\ b_m \end{pmatrix}$$**
> >
> > - **A:** Matriz de coeficientes ($m \times n$)
> > - **X:** Vector de incógnitas ($n \times 1$)
> > - **B:** Vector de términos independientes ($m \times 1$)
> >
> > **Matriz ampliada $[A|B]$:**
> > $$[A|B] = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} & | & b_1 \\
> > > a_{21} & a_{22} & \cdots & a_{2n} & | & b_2 \\
> > \vdots & \vdots & \ddots & \vdots & | & \vdots \\
> > a_{m1} & a_{m2} & \cdots & a_{mn} & | & b_m \end{pmatrix}$$
> >
> > **Pie de imagen:** 1=Matriz de coeficientes A ($m \times n$)  2=Vector incógnitas X ($n \times 1$)  3=Vector términos B ($m \times 1$)  4=Matriz ampliada [A|B] ($m \times (n+1)$).
>
> Esta notación es fundamental para el método de Gauss.

---

## 🎨 Interpretación Geométrica

> [!success] 🌍 Significado Geométrico
>
> **En $\mathbb{R}^2$ (dos variables):**
> - Cada ecuación lineal = **recta** en el plano.
> - Solución = **punto de intersección** de las rectas.
>
> **Casos en $\mathbb{R}^2$:**
>
> > [!note] 📋 Casos geométricos en $\mathbb{R}^2$
> >
> > | Caso | Solución | Geometría |
> > |:---|:---|:---|
> > | **Compatible Determinado** | 1 punto único | Rectas se cruzan en un punto |
> > | **Incompatible** | 0 | Rectas paralelas distintas |
> > | **Compatible Indeterminado** | $\infty$ (recta) | Rectas coincidentes |
>
> **En $\mathbb{R}^3$ (tres variables):**
> - Cada ecuación = **plano** en el espacio.
> - Solución = **intersección** de los planos.
>
> **Casos en $\mathbb{R}^3$:**
> - **Un punto:** 3 planos se intersectan en un punto.
> - **Una recta:** Planos se intersectan en línea común.
> - **Un plano:** 3 planos coinciden.
> - **Sin solución:** Planos sin intersección común (paralelos).
>
> **Para $n > 3$:** Hiperplanos en $\mathbb{R}^n$; intuición se extiende conceptualmente.

---

## 📊 Clasificación de Sistemas

### 🎯 Teorema de Rouché–Frobenius (Criterio Algebraico)

> [!note] 📋 Teorema Fundamental
>
> Sea $A$ la matriz de coeficientes y $[A|B]$ la matriz ampliada.
> Sea $r = \text{rango}(A)$ y $r' = \text{rango}([A|B])$.
>
> $$
> \begin{array}{c|c|c|c}
> \text{Tipo} & \text{Soluciones} & \text{Condición} & \text{Geometría ($\mathbb{R}^2$)} \\
> \hline
> \text{Incompatible} & 0 & r < r' & \text{Rectas paralelas} \\
> \text{Compatible Determinado} & 1 & r = r' = n & \text{Rectas se cruzan} \\
> \text{Compatible Indeterminado} & \infty & r = r' < n & \text{Rectas coincidentes}
> \end{array}
> $$
>
> **Pie de imagen:** 1=Tipo de sistema  2=Número de soluciones  3=Condición algebraica (rangos)  4=Interpretación geométrica en $\mathbb{R}^2$.

### 📊 Diagrama de Clasificación

> [!info] 📊 Diagrama — Clasificación de S.E.L. (Rouché–Frobenius)
> > ![[../Archivos/Algebra/algebra-u1-01-01-clasificacion.svg]]
> >
> > **Pie de imagen:** 1=¿Tiene solución?  2=No → Incompatible ($r < r'$)  3=Sí → ¿$r = r' = n$?  4=Sí → Compatible Determinado  5=No → Compatible Indeterminado ($r = r' < n$).
>
> %%
> version: "1.1"
> author: "algebra-lineal@espol.edu.ec"
> date: "2026-12-30"
> description: "Árbol de decisión: clasificación de S.E.L. según Rouché–Frobenius"
> tags: [flowchart, clasificacion, sel, rouche-frobenius, u1]
> %%
> ```mermaid
> flowchart TD
>     A[¿Tiene solución el sistema?] -->|No| B[Incompatible<br/>rango(A) < rango([A|B])]
>     A -->|Sí| C{rango(A) = rango([A|B]) = n?}
>     C -->|Sí| D[Compatible Determinado<br/>Solución única]
>     C -->|No| E[Compatible Indeterminado<br/>Infinitas soluciones<br/>rango(A) = rango([A|B]) < n]
> ```

> [!note] 📋 Cómo se lee
> **Se lee así:** Árbol de decisión: empieza con "¿tiene solución?"; si no → **incompatible** ($r < r'$); si sí → ¿$r = r' = n$?; si sí → **compatible determinado** (solución única); si no → **compatible indeterminado** ($r = r' < n$).
>
> **Pie de imagen:** Árbol de decisión para clasificar S.E.L. usando rangos. 1=Pregunta inicial  2=Rama no → Incompatible  3=Pregunta rango  4=Rama sí → Determinado  5=Rama no → Indeterminado.

---

## 🔧 Métodos de Solución

### ✏️ Método de Sustitución

> [!tip] 🔄 Sustitución Paso a Paso
>
> **Procedimiento:**
> 1. **Despejar** una variable en una ecuación.
> 2. **Sustituir** en las demás ecuaciones.
> 3. **Resolver** el sistema reducido.
> 4. **Retroceder** para hallar todas las variables.

> [!example] 💻 Ejemplo — Sustitución
> ```python title="sustitucion.py" line="1" highlight="4-7" lang="python"
> def resolver_sustitucion(a1, b1, c1, a2, b2, c2):
>     # a1*x + b1*y = c1
>     # a2*x + b2*y = c2
>     if a1 != 0:
>         x = (c1 - b1*y) / a1        # línea 4: despeje
>         # sustituir en 2da ecuación...
>     return x, y
> ```

---

## 🎯 Ejemplos Completos de Clasificación

> [!example] 💪 Casos de Estudio
>
> > [!success]- ✅ Caso 1: Compatible Determinado
> >
> > $$
> > \begin{cases}
> > x + y = 4 \\
> > x - y = 2
> > \end{cases}
> > \implies
> > \begin{cases}
> > y = 4 - x \\
> > x - (4 - x) = 2 \implies 2x = 6 \implies x = 3 \\
> > y = 1
> > \end{cases}
> > $$
> > ✓ Solución única: $(3, 1)$
>
> > [!success]- ✅ Caso 2: Incompatible
> >
> > $$
> > \begin{cases}
> > 2x + y = 3 \\
> > 2x + y = 7
> > \end{cases}
> > \implies
> > \text{Resta: } 0 = -4 \quad \text{(contradicción)}
> > $$
> > ✗ Sin solución
>
> > [!success]- ✅ Caso 3: Compatible Indeterminado
> >
> > $$
> > \begin{cases}
> > x + 2y = 3 \\
> > 2x + 4y = 6 \quad (\text{2× primera})
> > \end{cases}
> > \implies
> > x = 3 - 2t,\; y = t,\; t \in \mathbb{R}
> > $$
> > $\infty$ soluciones.

---

## 🔗 Conexiones

> [!quote] 🌐 Puentes Conceptuales
>
> **Esta nota conecta con:**
>
> - [[07 - Rango de una Matriz|tipo:prerequisito|Rango de una Matriz — Criterio algebraico completo]]
> - [[01 - Subespacios Vectoriales|tipo:ampliación|Subespacios Vectoriales — Dependencia lineal]]
> - [[04 - Determinantes|tipo:referencia|Determinantes — Criterio para sistemas cuadrados]]
> - [[01 - Matriz Ampliada y Gauss|tipo:ampliación|Método de Gauss — Método sistemático]]
>
> **Aplicaciones directas:**
> - **Física:** Circuitos, equilibrio fuerzas.
> - **Economía:** Oferta-demanda, optimización.
> - **Ingeniería:** Estructuras, señales.
> - **Computación:** Gráficos 3D, ML, recomendadores.

---

## 🔁 Repaso SR (Flashcards)

> [!note] 🧠 Repasa con Spaced Repetition
> - **¿Qué es un S.E.L.?**::Conjunto de ecuaciones lineales con mismas incógnitas que deben satisfacerse simultáneamente <!--SR:!2026-12-30,1,250-->
> - **Teorema Rouché–Frobenius**::$r < r' \to$ incompatible; $r=r'=n \to$ determinado; $r=r'<n \to$ indeterminado <!--SR:!2026-12-30,3,270-->
> - **Compatible determinado**::$r=r'=n$ → solución única (punto intersección) <!--SR:!2026-12-30,1,250-->
> - **Compatible indeterminado**::$r=r'<n$ → infinitas soluciones (parámetros libres) <!--SR:!2026-12-30,3,270-->
> - **Incompatible**::$r < r'$ → 0 soluciones (contradicción 0=k) <!--SR:!2026-12-30,1,250-->
> - **Rango(A) vs Rango([A\|B])**::$r$ vs $r'$ decide tipo; $n$ incógnitas decide determinado/indeterminado <!--SR:!2026-12-30,1,250-->

---

## 📊 Métricas y Versionado

> [!note] 📋 Info de la nota
> - **Versión:** 3.0.0 (2026-12-30)
> - **Tiempo lectura:** 25 min
> - **Dificultad:** 3/5
> - **Completitud:** 1.00
> - **Prerequisitos:**
>   - Aritmética básica
>   - Álgebra elemental
>   - Geometría analítica básica

> [!note] 📋 Changelog
> - **v3.0.0** (2026-12-30): Ejemplo completo fiel al MAESTRO v3 — R1–R24, 12 módulos, $$ $$, tablas en callouts, Pie de imagen, R18 fix mermaid, snippets metadata, flashcards SR, enlaces tipados, métricas, versionado, sin bloques código en matemáticas, tablas en callouts anidados.
> - **v2.0.0** (2026-12-30): Reescritura MAESTRO v2 (R17–R24, M-MATEMATICAS, M-MERMAID, M-DATOS-VISUALES).
> - **v1.0.0** (2026-11-01): Versión original SBD-pattern.

---

**Tags:** #MATG1049 #algebra-lineal #sel #sistemas-ecuaciones-lineales #compatible #incompatible #determinado #indeterminado #rouche-frobenius #gauss #interpretacion-geometrica #matrices #universidad #matematicas #algebra-lineal