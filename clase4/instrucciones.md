# Machine Learning con Python — Apuntes y Guía de Actividades

## Índice

1. [Introducción a Machine Learning](#1-introducción-a-machine-learning)
2. [División de Datos (Train-Test)](#2-división-de-datos-train-test)
3. [Regresión Lineal Básica](#3-regresión-lineal-básica)
4. [Métricas de Evaluación (Regresión)](#4-métricas-de-evaluación-regresión)
5. [Visualización con Matplotlib](#5-visualización-con-matplotlib)
6. [Clasificación con Regresión Logística](#6-clasificación-con-regresión-logística)
7. [Instrucciones — Tarea 3](#7-instrucciones--tarea-3)
8. [Instrucciones — Proyecto Integrador](#8-instrucciones--proyecto-integrador)

---

## 1. Introducción a Machine Learning

### ¿Qué es Machine Learning?

Es un subcampo de la Inteligencia Artificial que permite a las máquinas **aprender de los datos** sin ser programadas explícitamente para cada regla.

**Paradigma tradicional vs. ML**

| | Enfoque |
|---|---|
| **Tradicional** | Reglas escritas por humanos (ej. "si temperatura > 40, entonces…") |
| **ML** | El algoritmo descubre las reglas a partir de los datos |

### Tipos de Aprendizaje Supervisado

- **Regresión:** predice un valor **continuo** (ej. precio de una casa, temperatura futura).
- **Clasificación:** predice una **categoría/etiqueta** (ej. spam o no spam, perro o gato).

**Fórmula general:** encontrar la función `f` que mapea *Features (X)* a *Target (y)*:

```
y = f(X)
```

### Flujo de Trabajo de un Proyecto de ML

1. **Definir el problema** — ¿qué queremos predecir?
2. **Recolectar datos** — fuentes (CSV, APIs, bases de datos).
3. **Preprocesar datos** — limpieza, manejo de nulos, escalado.
4. **Dividir datos** — train / test.
5. **Entrenar modelo** — ajustar parámetros con datos de entrenamiento.
6. **Evaluar modelo** — medir rendimiento con datos de prueba (no vistos).
7. **Desplegar / mejorar.**

---

## 2. División de Datos (Train-Test)

### ¿Por qué dividir los datos?

- **Objetivo:** simular cómo se comportará el modelo con datos nuevos (del mundo real).
- **Riesgo de no hacerlo:** si evaluamos con los mismos datos que usamos para entrenar, el modelo tendrá **sobreajuste (overfitting)** y no servirá en producción.

### La función `train_test_split`

Divide el dataset en dos conjuntos:

- **Train (70–80%):** el modelo aprende de estos datos.
- **Test (20–30%):** se evalúa el rendimiento final con datos que el modelo no vio.

### Parámetros importantes

- **`random_state`:** fija la "aleatoriedad" de la división. Si no se especifica, cada corrida genera una división distinta (resultados no reproducibles).
- **`stratify`:** se usa en problemas de **clasificación**. Asegura que las proporciones de clases se mantengan iguales en train y test.

```python
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

---

## 3. Regresión Lineal Básica

Es el modelo más simple: intenta trazar una **línea recta** (o hiperplano) que mejor se ajuste a los datos.

- **Ecuación (1 feature):** `y = m * x + b`
- **Ecuación (múltiples features):** `y = w1*x1 + w2*x2 + ... + b`

**Objetivo del algoritmo:** encontrar los coeficientes (`w`, `b`) que minimicen el **error cuadrático medio (MSE)**.

### Implementación con scikit-learn

```python
from sklearn.linear_model import LinearRegression

modelo = LinearRegression()
modelo.fit(X_train, y_train)
predicciones = modelo.predict(X_test)
```

### Interpretación del modelo

- **Coeficiente positivo:** aumentar esa feature aumenta el target.
- **Coeficiente negativo:** aumentar esa feature disminuye el target.

---

## 4. Métricas de Evaluación (Regresión)

No hay una única métrica perfecta; se elige según el contexto del problema.

### Error Absoluto Medio (MAE)

- **Fórmula:** `(1/n) * Σ |Real - Predicho|`
- **Interpretación:** error promedio en la misma unidad que el target. Es robusto a valores atípicos.
- **Problema:** no penaliza errores grandes.

### Error Cuadrático Medio (MSE) y su raíz (RMSE)

- **MSE:** `(1/n) * Σ (Real - Predicho)²`
- **RMSE:** `√(MSE)`
- **Interpretación:** penaliza fuertemente los errores grandes (al elevarlos al cuadrado). Más sensible a *outliers*.

### Coeficiente de Determinación (R²)

- **Fórmula:** `1 - (Suma de errores al cuadrado / Suma total de cuadrados)`
- **Interpretación:** ¿qué porcentaje de la varianza de los datos explica el modelo?
  - Ej. R² = 0.75 → el modelo explica el 75% de la variabilidad de los datos.
- **Rango:** (-∞, 1]. Mientras más cercano a 1, mejor.

```python
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

mae = mean_absolute_error(y_test, predicciones)
mse = mean_squared_error(y_test, predicciones)
rmse = mse ** 0.5
r2 = r2_score(y_test, predicciones)
```

---

## 5. Visualización con Matplotlib

Matplotlib es la librería base de Python para crear gráficos (líneas, barras, dispersión, histogramas, mapas de calor, etc.). Se usa tanto para explorar los datos antes de modelar (análisis exploratorio) como para comunicar resultados. Import típico:

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(6,4))
plt.hist(datos)        # o plt.scatter, plt.bar, plt.plot, etc.
plt.title("Título")
plt.xlabel("Eje X")
plt.ylabel("Eje Y")
plt.show()
```

---

## 6. Clasificación con Regresión Logística

**Problema:** ¿qué pasa si queremos predecir si un correo es **Spam (1)** o **No Spam (0)**?

La **Regresión Lineal no es adecuada** porque sus predicciones pueden salir de rango (menores a 0 o mayores a 1).

**Solución:** la **Regresión Logística** (a pesar del nombre, es un modelo de **clasificación**). Usa la función **Sigmoide** para comprimir la salida entre 0 y 1, interpretándose como una probabilidad.

### Comparación rápida

| Aspecto | Regresión Lineal | Regresión Logística |
|---|---|---|
| Tipo | Regresión | Clasificación |
| Salida | Valor continuo (-∞, ∞) | Probabilidad (0, 1) |
| Función | Lineal | Sigmoide / Softmax |
| Métrica clave | RMSE, R² | Accuracy, F1-Score |

---

## 7. Instrucciones — Tarea 3

Trabajar con el siguiente conjunto de datos:

```python
import pandas as pd

datos = {
    "Edad":   [20, 21, 24, 25, 20, 23, 24, 27, 22, 26],
    "Genero": ["F", "F", "M", "M", "M", "O", "F", "M", "O", "F"]
}
df = pd.DataFrame(datos)
```

**Pasos a realizar:**

1. **Calcular estadísticas de "Edad":**
   - Media → `df["Edad"].mean()`
   - Mediana → `df["Edad"].median()`
   - Moda → `df["Edad"].mode()`
   - Desviación estándar → `df["Edad"].std()`

2. **Obtener la matriz de correlación** → `df.corr(numeric_only=True)`.
   - Nota: `Genero` es una variable categórica (texto), no numérica. Para incluirla en la matriz de correlación primero hay que convertirla a números, por ejemplo con `pd.get_dummies(df["Genero"])` o mapeando cada categoría a un valor numérico.

3. **Crear 2 gráficas** con Matplotlib (por ejemplo: histograma de edades, y un gráfico de barras o boxplot de edad por género).

4. **Escribir una conclusión de 5 a 10 líneas** respondiendo:
   - ¿Qué patrones encontraste?
   - ¿Hubo variables con alta correlación con los géneros?
   - ¿Qué gráfico te ayudó más a comprender los datos y por qué?

---

## 8. Instrucciones — Proyecto Integrador

1. **Tomar un dataset sucio** (con nulos, duplicados o datos inconsistentes).
2. **Crear un repositorio en Git** (GitHub) para el proyecto.
3. **Hacer un Jupyter Notebook** que:
   - Limpie los datos (valores nulos y duplicados).
   - Calcule KPIs (totales, promedios, crecimiento, etc.).
   - Genere **3 gráficos clave** que ayuden a entender los datos.
4. **Subir el resultado a GitHub.**
5. **Escribir un `README.md`** explicando el análisis realizado (qué dataset se usó, qué limpieza se hizo, qué KPIs se calcularon y qué muestran los gráficos).

**Entregable final:** un PDF que indique la liga (link) del repositorio de Git y describa los pasos realizados en el notebook junto con el resultado ejecutado.