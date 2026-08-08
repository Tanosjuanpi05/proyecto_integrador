# Diplomado en Ciencia de Datos con Python
## Módulo 1 | Clase 3 — Ing. Bárbara Saldaña
### FIME - UANL

**Horario:** 9:00 am – 2:00 pm | **Receso:** 11:00 – 11:30

---

## Contexto general de la clase

Esta clase forma parte del **Módulo 1** del Diplomado en Ciencia de Datos con Python y cubre análisis exploratorio y visualización de datos. El contenido teórico y las tareas asignadas se detallan a continuación, junto con instrucciones precisas para que una IA (u otra persona) pueda realizar las actividades solicitadas.

---

## Agenda del día

| Bloque | Tema |
|---|---|
| Bloque 1 | Estadística descriptiva aplicada |
| Bloque 2 | Análisis de correlación |
| Bloque 3 | Visualización con Matplotlib |
| Receso | Descanso |
| Bloque 4 | Visualización con Seaborn |
| Bloque 5 | Visualización interactiva con Plotly o Altair |
| Bloque 6 | Entrega de Prácticas 1 y 2 + Validación de Tarea 3 + Proyecto |

---

## Contenido teórico visto en clase

### 1. Análisis Exploratorio y Visualización Avanzada

**¿Qué es la estadística descriptiva?**
- Es el conjunto de técnicas utilizadas para organizar, resumir e interpretar datos.
- Permite responder preguntas como:
  1. ¿Cuál es el promedio?
  2. ¿Qué valor aparece con mayor frecuencia?
  3. ¿Qué tan dispersos están los datos?

### 2. Medidas de tendencia central y dispersión

| Medida | Descripción | Ejemplo | Resultado |
|---|---|---|---|
| **Media** | Promedio de todos los valores | Calificaciones: 70, 80, 90, 100, 60 → (70+80+90+100+60)/5 | 80 |
| **Mediana** | Valor central cuando los datos están ordenados | 10, 15, **20**, 25, 30 | 20 |
| **Moda** | Valor que más se repite | 4, 4, 5, 6, 7 | 4 |
| **Rango** | Valor máximo − valor mínimo | 5, 8, 9, 10 → 10−5 | 5 |
| **Varianza** | Mide cuánto se alejan los datos del promedio (mientras mayor, mayor dispersión) | — | — |
| **Desviación estándar** | Medida de dispersión más utilizada; una desviación pequeña indica datos similares | — | — |

**Ejemplo de código (pandas) visto en clase:**
```python
import pandas as pd

datos = pd.Series([70,80,90,100,60])

print(datos.mean())
print(datos.median())
print(datos.mode())
print(datos.std())
```

### 3. Práctica 1 — Ventas de una tienda (vista en clase, no es la tarea a entregar, es ejemplo/ejercicio de clase)

| Mes | Ventas |
|---|---|
| Enero | 120 |
| Febrero | 140 |
| Marzo | 135 |
| Abril | 150 |
| Mayo | 155 |

Preguntas:
- ¿Cuál fue la venta promedio?
- ¿Cuál fue el mes con mayor venta?
- ¿Existe mucha variación?

### 4. Análisis de correlación

**¿Qué es la correlación?**
Mide qué tanto cambia una variable cuando cambia otra. Su valor va de -1 a +1.

| Tipo | Descripción | Ejemplo |
|---|---|---|
| **Positiva** | Cuando una variable aumenta, la otra también | Horas de estudio y calificación: más estudio → mejor calificación |
| **Negativa** | Cuando una aumenta, la otra disminuye | Velocidad y tiempo de llegada: más velocidad → menos tiempo |
| **Sin correlación** | No existe relación | Número de zapatos y promedio escolar |

**Coeficiente de Pearson — Interpretación:**

| Valor | Significado |
|---|---|
| 1 | Correlación perfecta positiva |
| 0.8 | Alta |
| 0.5 | Moderada |
| 0 | Ninguna |
| -0.5 | Moderada negativa |
| -1 | Perfecta negativa |

**Ejemplo de código (correlación):**
```python
import pandas as pd

datos = pd.DataFrame({
    "Horas":[2,3,4,5,6],
    "Calificacion":[60,70,80,90,95]
})

print(datos.corr())
```

### 5. Visualización con Matplotlib y Seaborn

**Gráfica de línea:**
```python
import matplotlib.pyplot as plt

ventas=[100,120,150,180]

plt.plot(ventas)
plt.title("Ventas mensuales")
plt.show()
```

**Gráfica de barras:**
```python
productos=["A","B","C"]
ventas=[40,70,50]

plt.bar(productos,ventas)
plt.show()
```

**Histograma:**
```python
plt.hist([60,65,70,75,80,85,90])
plt.show()
```

**Seaborn — gráficos más atractivos:**

Scatterplot:
```python
import seaborn as sns

sns.scatterplot(
    data=datos,
    x="Horas",
    y="Calificacion"
)
```

Heatmap:
```python
sns.heatmap(datos.corr(), annot=True)
```

### 6. Visualización interactiva con Plotly

Biblioteca que permite:
- Zoom
- Selección
- Información al pasar el mouse (tooltips)
- Filtros

---

## ACTIVIDADES A REALIZAR (esto es lo que se necesita que la IA desarrolle)

> **Nota importante:** Hay dos entregables formales: **Tarea 2** y **Tarea 3**, además de un **Proyecto Integrador**. La "Práctica 1" de ventas de tienda mostrada arriba es solo un ejercicio ilustrativo de clase, no es un entregable per se, pero puede usarse como referencia de formato/estilo si se solicita.

### 📌 TAREA 2

**Instrucción original:**
> Conforme al último ejemplo, usaremos el archivo compartido por Teams `info_venta_casa` para realizar los 4 pilares vistos en clase:

**Pasos requeridos:**
1. **Importación del archivo compartido** — Cargar el dataset `info_venta_casa` (archivo compartido por Teams, probablemente un CSV o Excel con información de venta de casas) usando pandas (`pd.read_csv()` o `pd.read_excel()` según corresponda).
2. **Limpieza y tratamiento de valores nulos** — Identificar valores nulos/faltantes en el dataset (`.isnull().sum()`), decidir estrategia de tratamiento (eliminación, imputación con media/mediana/moda, etc.) y aplicarla.
3. **Ingeniería de características** — Crear nuevas variables/columnas derivadas de las existentes que aporten valor analítico (por ejemplo, categorizaciones, variables combinadas, extracción de información de fechas, etc., dependiendo de las columnas disponibles en el dataset de venta de casas).
4. **Transformar y normalizar los datos** — Aplicar técnicas de normalización/escalamiento a las variables numéricas (por ejemplo, `MinMaxScaler` o `StandardScaler` de `sklearn.preprocessing`, o normalización manual).

**Entregable:** Subir el cuaderno (Jupyter Notebook) ya ejecutado, exportado con el resultado en formato **PDF**.

> ⚠️ **Nota para quien resuelva esta tarea:** El archivo `info_venta_casa` no está adjunto en este documento. Si no se cuenta con el archivo real, se debe:
> - Solicitar el archivo al usuario, o
> - Generar un dataset sintético/de ejemplo con estructura típica de venta de casas (columnas como: precio, metros cuadrados, número de habitaciones, número de baños, ubicación/colonia, año de construcción, garage, etc.) para poder ejemplificar el proceso completo, dejando claro que es un dataset simulado.

---

### 📌 TAREA 3

**Instrucción original:**
> Descargar un conjunto de datos público y realizar lo siguiente:

**Requisitos:**

1. **Calcular estadística descriptiva:**
   - Media
   - Mediana
   - Moda
   - Desviación estándar

2. **Obtener la matriz de correlación** de las variables numéricas del dataset (usando `.corr()`).

3. **Crear las siguientes visualizaciones:**
   - Un **histograma**
   - Un **gráfico de barras**
   - Un **scatterplot**
   - Un **heatmap** (de la matriz de correlación, con `seaborn.heatmap` y `annot=True`)
   - Un **gráfico interactivo con Plotly**

4. **Escribir una conclusión de 5 a 10 líneas** respondiendo:
   - ¿Qué patrones encontraste?
   - ¿Hubo variables con alta correlación?
   - ¿Qué gráfico te ayudó más a comprender los datos y por qué?

**Entregable:** Notebook con el resultado, exportado en PDF.

> **Dataset público a utilizar: Titanic**
>
> Se debe usar el dataset público del Titanic (pasajeros del RMS Titanic, 1912). Fuentes recomendadas para descargarlo:
> - Vía Seaborn (más simple, ya viene integrado): `import seaborn as sns; df = sns.load_dataset("titanic")`
> - Vía URL directa (CSV): `https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv`
> - Kaggle: [Titanic - Machine Learning from Disaster](https://www.kaggle.com/c/titanic/data)
>
> **Columnas relevantes del dataset Titanic** (pueden variar ligeramente según la fuente):
> - `survived` / `Survived` — si el pasajero sobrevivió (0 = No, 1 = Sí)
> - `pclass` / `Pclass` — clase del boleto (1ra, 2da, 3ra)
> - `sex` / `Sex` — sexo del pasajero
> - `age` / `Age` — edad
> - `sibsp` / `SibSp` — número de hermanos/cónyuges a bordo
> - `parch` / `Parch` — número de padres/hijos a bordo
> - `fare` / `Fare` — tarifa pagada
> - `embarked` / `Embarked` — puerto de embarque
>
> **Consideraciones para esta tarea con Titanic:**
> - Las estadísticas descriptivas (media, mediana, moda, desviación estándar) deben calcularse principalmente sobre `age` y `fare` (las variables numéricas continuas más relevantes), aunque también puede incluirse `pclass`, `sibsp`, `parch`.
> - `age` tiene valores nulos en este dataset — mencionar cómo se manejaron (o dejarlos fuera del cálculo si `pandas` los ignora automáticamente con `.mean()`, `.median()`, etc.).
> - Para la **matriz de correlación**, usar solo las columnas numéricas (`survived`, `pclass`, `age`, `sibsp`, `parch`, `fare`).
> - **Histograma:** sugerido sobre `age` o `fare`.
> - **Gráfico de barras:** sugerido mostrando conteo de sobrevivientes por `pclass`, o promedio de `fare` por `pclass`.
> - **Scatterplot:** sugerido `age` vs `fare`, opcionalmente coloreado (`hue`) por `survived` o `sex`.
> - **Heatmap:** de la matriz de correlación completa con `annot=True`.
> - **Gráfico interactivo con Plotly:** por ejemplo, un scatter interactivo de `age` vs `fare` con color por `survived`, o un gráfico de barras interactivo de supervivencia por clase (`plotly.express`).
> - La **conclusión** debe idealmente comentar patrones esperables del Titanic, como la relación entre `pclass`/`fare` y `survived`, o entre `sex` y `survived`, siempre y cuando los datos lo respalden con lo obtenido en el análisis.

---

### 📌 PROYECTO INTEGRADOR

**Instrucción original:**
> - Tomar un dataset sucio
> - Crear un repositorio Git
> - Hacer un Jupyter Notebook que:
>   - Limpie los datos (valores nulos y duplicados)
>   - Calcule KPIs (totales, promedios, crecimiento)
>   - Genere 3 gráficos clave
>   - Suba el resultado a GitHub
>   - Escriba un README.md explicando el análisis
>
> Se comparte un PDF indicando la liga de Git y los pasos que se realizaron en el notebook, con el resultado ejecutado.

**Pasos requeridos:**
1. **Seleccionar un dataset "sucio"** — es decir, con problemas de calidad de datos evidentes: valores nulos, duplicados, formatos inconsistentes, outliers, etc.
2. **Crear un repositorio en Git/GitHub** para el proyecto.
3. **Desarrollar un Jupyter Notebook** que:
   - Limpie los datos: elimine o trate valores nulos y registros duplicados.
   - Calcule KPIs relevantes: totales, promedios, tasas de crecimiento (según el dominio del dataset elegido).
   - Genere 3 gráficos clave que resuman los hallazgos principales (elegir los más representativos: pueden ser combinación de barras, líneas, histogramas, scatterplots, etc.).
4. **Subir el resultado a GitHub** (código y notebook ejecutado).
5. **Escribir un `README.md`** explicando el análisis realizado: contexto del dataset, metodología, hallazgos principales y conclusiones.
6. **Entregable final:** Un PDF que incluya:
   - El enlace (liga) al repositorio de Git.
   - Los pasos realizados en el notebook.
   - El resultado ya ejecutado (outputs, gráficos, etc.).

---

## Resumen de entregables

| Entregable | Formato de entrega | Insumo principal |
|---|---|---|
| Tarea 2 | Notebook exportado a PDF | Archivo `info_venta_casa` (Teams) |
| Tarea 3 | Notebook exportado a PDF | Dataset público a elección |
| Proyecto Integrador | PDF con liga a GitHub + notebook ejecutado | Dataset "sucio" a elección |

---

## Librerías de Python involucradas en toda la clase

- `pandas` — manejo y análisis de datos
- `matplotlib.pyplot` — visualización básica
- `seaborn` — visualización estadística avanzada
- `plotly` — visualización interactiva
- `sklearn.preprocessing` (implícito para normalización, Tarea 2)
- `numpy` (implícito para cálculos estadísticos)
