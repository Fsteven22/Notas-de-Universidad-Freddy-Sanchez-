---
dg-publish: true
tags: [MATG1049, algebra-lineal, unidad1, sel, ejemplo-maestro]
version: "1.0.0"
changelog:
  - v: "1.0.0"
    date: "2027-02-15"
    changes: "Versión inicial del ejemplo maestro universal R1–R33."
quality:
  read_time_min: 12
  difficulty: 2
  completeness: 1.00
  prerequisites:
    - Álgebra elemental
    - Geometría analítica básica
---

# 📐 Sistemas de Ecuaciones Lineales 2×2 — Ejemplo Maestro

> [!info] 📋 Ficha de la nota
>
> - **Tema:** interpretación geométrica y clasificación de sistemas de ecuaciones lineales 2×2.
> - **Uso:** nota de ejemplo que cumple las reglas R1–R33 de `FORMATO-MAESTRO.md`.
> - **Módulos activos:** `M-TEORIA`, `M-MATEMATICAS`, `M-MERMAID`, `M-DATOS-VISUALES`.

---

## 🎯 Introducción

> [!note] 💡 ¿Por qué estudiar un sistema 2×2?
>
> Un sistema de dos ecuaciones lineales con dos incógnitas modela dos restricciones simultáneas sobre las mismas variables. Su solución puede ser un punto, una recta completa o el conjunto vacío; la geometría de las rectas permite anticipar cuál de los tres casos ocurre.

---

## 📋 Definiciones Formales

> [!info] 📘 Definición — Sistema de ecuaciones lineales 2×2
>
> Un sistema de ecuaciones lineales 2×2 se escribe como:
>
> $$
> \begin{cases}
> a_1 x + b_1 y = c_1 \\
> a_2 x + b_2 y = c_2
> \end{cases}
> $$
>
> Cada ecuación representa una recta en el plano cartesiano $\mathbb{R}^2$. La solución del sistema es la intersección de ambas rectas.

> [!note] 🧩 Clasificación según el número de soluciones
>
> | Tipo | Condición geométrica | Soluciones | Ejemplo |
> |:---|:---|:---:|:---|
> | Compatible determinado | Rectas secantes | 1 | $x+y=4,\;x-y=2$ |
> | Compatible indeterminado | Rectas coincidentes | Infinitas | $x+y=4,\;2x+2y=8$ |
> | Incompatible | Rectas paralelas | 0 | $x+y=4,\;x+y=7$ |

> [!tip] 🔑 Idea clave
>
> Dos rectas no paralelas siempre se cortan en un único punto. Si son paralelas y distintas, nunca se cortan; si son la misma recta, comparten infinitos puntos.

---

## 🗺️ Diagramas y Gráficas

> [!info] 📊 Diagrama — Clasificación de sistemas 2×2
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/algebra-u1-01-01-flow.svg]]
>
> **Pie de imagen:**
>
> 1. **Sistema 2×2:** dos ecuaciones lineales con dos incógnitas.
> 2. **¿Tiene solución?:** decide si ambas rectas se cortan o si son paralelas distintas.
> 3. **Incompatible:** rectas paralelas, sin ningún punto en común.
> 4. **¿Una o infinitas?:** cuando al menos hay una solución, distingue el punto único de la recta completa.
> 5. **Compatible determinado:** rectas secantes, con una única solución.
> 6. **Compatible indeterminado:** rectas coincidentes, con infinitas soluciones.

> [!info] 📈 Gráfica de función — Intersección de dos rectas
>
> ![[../Unidad 0 - Guias y Ejercicios/Diagramas/algebra-u1-01-02-func.svg]]
>
> **Pie de imagen:**
>
> 1. **Recta azul ($y = 4 - x$):** primera ecuación, $x + y = 4$.
> 2. **Recta verde ($y = x - 2$):** segunda ecuación, $x - y = 2$.
> 3. **Punto rojo $(3, 1)$:** intersección de ambas rectas y solución única del sistema.

---

## 📝 Ejercicios Propuestos

> [!example] 💪 Ejercicios resueltos
>
> > [!success]- ✅ Caso 1: Compatible determinado
> >
> > Resuelve el sistema $x + y = 4$, $x - y = 2$. Sumando ambas ecuaciones se obtiene $2x = 6$, es decir $x = 3$; sustituyendo en la primera, $y = 1$. La única solución es $(3, 1)$.
> >
> > > [!success]- ✅ Caso 2: Incompatible
> > >
> > > Clasifica el sistema $x + y = 4$, $x + y = 7$. Ambas rectas tienen la misma pendiente y distinta ordenada en el origen: son paralelas y el sistema no tiene solución.

---

## 🎯 Metas de Aprendizaje

> [!note] 📋 Nivel Básico
>
> - [ ] Reconozco la ecuación de una recta en $\mathbb{R}^2$ y su representación gráfica.
> - [ ] Identifico cuándo un sistema 2×2 tiene solución única, infinitas soluciones o ninguna.

> [!note] 📋 Nivel Intermedio
>
> - [ ] Clasifico un sistema 2×2 comparando pendientes y ordenadas sin resolverlo.

---

## 📚 Referencias

> [!info] 📚 Fuentes consultadas
>
> - [MIT OpenCourseWare — Linear Algebra](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
> - [Khan Academy — Systems of equations](https://www.khanacademy.org/math/algebra/x2f8bb11595b61c86:systems-of-equations)

---

## 🔁 Repaso SR (flashcards)

#flashcards/algebra-u1

> [!note] 🧠 Repasa con Spaced Repetition
>
> - **Sistema compatible determinado**::Tiene exactamente una solución; geométricamente las rectas son secantes. <!--SR:!2027-02-15,1,250-->
> - **Sistema incompatible**::No tiene solución; geométricamente las rectas son paralelas. <!--SR:!2027-02-15,3,270-->
> - **Sistema compatible indeterminado**::Tiene infinitas soluciones; geométricamente las rectas son coincidentes. <!--SR:!2027-02-15,5,230-->

---

## 🔗 Conexiones

> [!note] 🔗 Conexiones tipadas
>
> - [[FORMATO-MAESTRO|tipo:referencia|Contrato maestro universal R1–R33]]
> - [[FORMATO-ALGEBRA|tipo:referencia|Contrato específico de Álgebra Lineal]]

---

## 🔗 Seguir estudiando

> [!tip] 🚀 Siguientes pasos
>
> - [[FORMATO-ALGEBRA|tipo:ampliación|Criterios de clasificación de Álgebra Lineal]]

---

**Tags:** #MATG1049 #algebra-lineal #unidad1 #sel #ejemplo-maestro
