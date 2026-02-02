import math

# Definimos la función de la EDO
def f(t, y):
    return y

# Parámetros
h = 0.2
t0 = 0
y0 = 1
t_final = 1

# Inicialización
t = t0
y = y0

t_values = [t]
y_values = [y]

# Método de Euler
while t < t_final:
    y = y + h * f(t, y)
    t = round(t + h, 10)  # evitar errores de punto flotante
    t_values.append(t)
    y_values.append(y)

# Mostrar resultados
print("Método de Euler vs solución exacta:")
for ti, yi in zip(t_values, y_values):
    exact = math.exp(ti)
    print(f"t = {ti:.1f}, y ≈ {yi:.4f}, exacta = {exact:.4f}")