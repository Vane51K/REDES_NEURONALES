<div align="center">

# 🧠 Perceptrón Simple en Python

<img src="https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExamd4aDVzMGg1NGpsNjBoZnY5ams1d3ZscGdmYmxuenFucHE0cmtndCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/f4ztZcdm9Fi90vL4Zd/giphy.gif" width="500"/>

### Simulación educativa de un perceptrón simple para compuertas lógicas

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green?style=for-the-badge)
![Neural Networks](https://img.shields.io/badge/Neural-Networks-purple?style=for-the-badge)

</div>

---

# 📌 Descripción

Este proyecto implementa un **Perceptrón Simple** utilizando Python y NumPy para simular el aprendizaje de distintas compuertas lógicas binarias.

El programa permite entrenar una red neuronal básica utilizando el algoritmo clásico del perceptrón y observar paso a paso cómo cambian los pesos durante el entrenamiento.

Está diseñado con un formato tipo presentación/clase para facilitar el aprendizaje de conceptos fundamentales de Redes Neuronales.

---

# 🚀 Características

✅ Entrenamiento paso a paso  
✅ Visualización de pesos en cada iteración  
✅ Implementación simple y educativa  
✅ Uso de activación bipolar (-1 y 1)  
✅ Selección dinámica de compuertas lógicas  
✅ Salida clara para exposiciones o demostraciones  

---

# 🧠 Compuertas disponibles

El sistema permite entrenar las siguientes funciones lógicas:

- AND
- OR
- NAND
- NOR

---

# ⚙️ Tecnologías utilizadas

- Python 3
- NumPy

---

# 📂 Estructura del proyecto

```bash
📦 perceptron-simple
 ┣ 📜 perceptron.py
 ┗ 📜 README.md
```

---

# ▶️ Cómo ejecutar el proyecto

## 1️⃣ Clonar repositorio

```bash
git clone https://github.com/TU-USUARIO/TU-REPOSITORIO.git
```

---

## 2️⃣ Entrar al proyecto

```bash
cd TU-REPOSITORIO
```

---

## 3️⃣ Instalar NumPy

```bash
pip install numpy
```

---

## 4️⃣ Ejecutar el programa

```bash
python perceptron.py
```

---

# 💻 Funcionamiento

Al ejecutar el programa:

1. El usuario selecciona una compuerta lógica.
2. Ingresa pesos iniciales.
3. Define la tasa de aprendizaje.
4. El perceptrón comienza el entrenamiento.
5. Se muestran:
   - suma ponderada,
   - salida obtenida,
   - error,
   - actualización de pesos,
   - y pesos finales.

---

# 🧪 Ejemplo de uso

```text
Elige compuerta (and, or, nand, nor): or

W0 (bias): 0.5
W1: 0.2
W2: 0.2
Alpha: 0.5

Máximo de iteraciones: 5
```

---

# 📖 Conceptos aplicados

Este proyecto utiliza conceptos fundamentales de:

- Redes neuronales
- Machine Learning
- Algoritmo del perceptrón
- Aprendizaje supervisado
- Funciones de activación
- Álgebra lineal básica

---

# 🧩 Fórmula utilizada

## Suma ponderada

```text
S = W · X
```

## Regla de aprendizaje

```text
W = W + α * error * X
```

---

# 🎯 Objetivo educativo

El objetivo principal es comprender cómo una red neuronal básica puede aprender patrones binarios mediante ajustes iterativos de pesos.

Este proyecto fue desarrollado con fines académicos y educativos para la materia de Redes Neuronales.

---

# 👨‍💻 Autor

Proyecto desarrollado por:

**Vane**

---

# ⭐ Resultado esperado

El perceptrón ajustará automáticamente los pesos hasta clasificar correctamente todas las entradas de la compuerta seleccionada.

---

<div align="center">

## 🧠✨ "Las redes neuronales aprenden igual que nosotros:
corrigiendo errores una y otra vez."

</div>