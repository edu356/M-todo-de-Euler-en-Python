# M-todo-de-Euler-en-Python
# Método de Euler aplicado a una Ecuación Diferencial Separable

## Descripción del problema
Se selecciona la ecuación diferencial separable:



\[
\frac{dy}{dt} = y, \quad y(0) = 1
\]



Esta ecuación describe un crecimiento exponencial simple. Es un caso clásico y sencillo para ilustrar el método de Euler.

---

## Solución analítica
Aplicando separación de variables:



\[
\frac{dy}{y} = dt
\]





\[
\ln |y| = t + C
\]





\[
y(t) = Ce^t
\]



Con la condición inicial \(y(0) = 1\), se obtiene \(C = 1\).  
👉 Solución exacta:  


\[
y(t) = e^t
\]



---

## Método de Euler
El método de Euler aproxima la solución de la EDO mediante la fórmula:



\[
y_{n+1} = y_n + h \cdot f(t_n, y_n)
\]



donde:
- \(h\) es el paso de integración,
- \(f(t,y)\) es la función derivada.

En este caso:


\[
f(t,y) = y
\]



---

## Parámetros de la simulación
- Intervalo: \(t \in [0,1]\)
- Paso: \(h = 0.2\)
- Condición inicial: \(y(0) = 1\)

---

## Resultados esperados
El programa imprimirá una tabla con:
- Los valores aproximados de \(y(t)\) usando Euler.
- Los valores exactos \(y(t) = e^t\) para comparar.

Ejemplo de salida:

Método de Euler vs solución exacta:
t = 0.0, y ≈ 1.0000, exacta = 1.0000
t = 0.2, y ≈ 1.2000, exacta = 1.2214
t = 0.4, y ≈ 1.4400, exacta = 1.4918
t = 0.6, y ≈ 1.7280, exacta = 1.8221
t = 0.8, y ≈ 2.0736, exacta = 2.2255
t = 1.0, y ≈ 2.4883, exacta = 2.7183

#Nota Abrir la terminal y ejecutar "python metodoEuler.py"