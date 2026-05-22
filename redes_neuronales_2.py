"""Perceptrón estilo presentación con selección de compuerta"""

import numpy as np

print("=== PERCEPTRÓN SIMPLE (FORMATO CLASE) ===\n")

# =========================
# 1. SELECCIÓN DE COMPUERTA
# =========================

tipo = input("Elige compuerta (and, or, nand, nor): ").lower()

# X0 = 1 siempre, y usamos -1 y 1
if tipo == "and":
    X = np.array([
        [1,  1,  1],
        [1,  1, -1],
        [1, -1,  1],
        [1, -1, -1]
    ])
    Y = np.array([1, -1, -1, -1])

elif tipo == "or":
    X = np.array([
        [1,  1,  1],
        [1,  1, -1],
        [1, -1,  1],
        [1, -1, -1]
    ])
    Y = np.array([1, 1, 1, -1])

elif tipo == "nand":
    X = np.array([
        [1,  1,  1],
        [1,  1, -1],
        [1, -1,  1],
        [1, -1, -1]
    ])
    Y = np.array([-1, 1, 1, 1])

elif tipo == "nor":
    X = np.array([
        [1,  1,  1],
        [1,  1, -1],
        [1, -1,  1],
        [1, -1, -1]
    ])
    Y = np.array([1, -1, -1, -1])
    Y = -Y  # invertir AND → NOR

else:
    print("Comando no válido")
    exit()

# =========================
# 2. PARÁMETROS
# =========================

print("\n--- Parámetros iniciales ---")

w0 = float(input("W0 (bias): "))
w1 = float(input("W1: "))
w2 = float(input("W2: "))
alpha = float(input("Alpha: "))

W = np.array([w0, w1, w2])

# =========================
# 3. ACTIVACIÓN (-1 / 1)
# =========================

def activacion(suma):
    return 1 if suma >= 0 else -1

# =========================
# 4. ENTRENAMIENTO
# =========================

iteraciones = int(input("\nMáximo de iteraciones: "))

for epoca in range(iteraciones):
    print(f"\n======= Iteración {epoca+1} =======")

    error_total = 0

    for i, entrada in enumerate(X):
        suma = np.dot(W, entrada)
        y_pred = activacion(suma)
        error = Y[i] - y_pred

        print(f"\nEntrada: {entrada}")
        print(f"Suma: {suma:.2f}")
        print(f"Salida obtenida: {y_pred}")
        print(f"Salida esperada: {Y[i]}")
        print(f"Error: {error}")

        # Regla de aprendizaje
        W = W + alpha * error * entrada

        print(f"Nuevos pesos:")
        print(f"W0 = {W[0]:.2f}, W1 = {W[1]:.2f}, W2 = {W[2]:.2f}")

        error_total += abs(error)

    if error_total == 0:
        print("\n✅ ENTRENAMIENTO TERMINADO")
        break

# =========================
# 5. RESULTADO FINAL
# =========================

print("\n==== PESOS FINALES ====")
print(f"W0 = {W[0]:.2f}")
print(f"W1 = {W[1]:.2f}")
print(f"W2 = {W[2]:.2f}")