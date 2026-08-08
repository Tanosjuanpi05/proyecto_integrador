#!/usr/bin/env python3
"""
Genera los notebooks de Jupyter para las entregas de la Clase 3.
"""

import os
import nbformat as nbf


def new_markdown(source: str):
    return nbf.v4.new_markdown_cell(source.strip())


def new_code(source: str):
    return nbf.v4.new_code_cell(source.strip())


def save(nb, path: str):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"Guardado: {path}")


def build_tarea2():
    nb = nbf.v4.new_notebook()
    nb["metadata"] = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        }
    }

    nb.cells = [
        new_markdown("""
# Tarea 2 — Venta de casas: Limpieza, ingeniería de características y normalización

**Diplomado en Ciencia de Datos con Python — Módulo 1, Clase 3**  
**FIME - UANL | Ing. Bárbara Saldaña**

> **Nota sobre el dataset:** El archivo original `info_venta_casa` no fue proporcionado en el material. Para poder ejemplificar el proceso completo solicitado se generó un dataset sintético con la estructura típica de un registro de venta de casas (precio, metros cuadrados, habitaciones, baños, colonia, año de construcción, garage, tipo de inmueble y fecha de publicación), incluyendo valores nulos, duplicados y outliers.

## Objetivos
1. Importar el dataset.
2. Realizar limpieza y tratamiento de valores nulos.
3. Crear nuevas variables (ingeniería de características).
4. Transformar y normalizar los datos numéricos.
"""),
        new_code("""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Configuración de visualización
sns.set_theme(style="whitegrid")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 120)
"""),
        new_markdown("## 1. Importación del dataset"),
        new_code("""
df = pd.read_csv("info_venta_casa.csv")
print(f"Registros: {df.shape[0]}, Columnas: {df.shape[1]}")
df.head()
"""),
        new_markdown("## 2. Exploración inicial"),
        new_code("""
df.info()
"""),
        new_code("""
df.describe(include="all").T
"""),
        new_code("""
print("Valores nulos por columna:")
print(df.isnull().sum())
print("Registros duplicados (sin id):", df.drop('id', axis=1).duplicated().sum())
"""),
        new_markdown("""
## 3. Limpieza y tratamiento de valores nulos

Estrategia:
- Eliminar registros duplicados.
- Imputar `precio` con la mediana (robusto a outliers).
- Imputar `metros_cuadrados` con la mediana.
- Imputar `banos` con la moda.
- Imputar `ano_construccion` con la mediana.
- Imputar `garage` con la moda.
"""),
        new_code("""
# Copia de trabajo
df_limpio = df.copy()

# Eliminar duplicados (sin considerar el id)
df_limpio = df_limpio.drop_duplicates(subset=df_limpio.columns.difference(["id"]))
print(f"Registros después de eliminar duplicados: {df_limpio.shape[0]}")

# Imputaciones
for col, estrategia in [
    ("precio", "median"),
    ("metros_cuadrados", "median"),
    ("banos", "mode"),
    ("ano_construccion", "median"),
    ("garage", "mode"),
]:
    if estrategia == "median":
        valor = df_limpio[col].median()
    elif estrategia == "mean":
        valor = df_limpio[col].mean()
    else:
        valor = df_limpio[col].mode(dropna=True)
        valor = valor.iloc[0] if not valor.empty else 0
    df_limpio[col] = df_limpio[col].fillna(valor)
    print(f"{col}: imputado con {estrategia} = {valor}")

print("Nulos restantes:")
print(df_limpio.isnull().sum())
"""),
        new_markdown("""
## 4. Ingeniería de características

Se crean variables derivadas que aportan valor analítico:
- `antiguedad`: años transcurridos desde la construcción.
- `precio_m2`: precio por metro cuadrado.
- `categoria_precio`: Económica, Media, Alta, Lujo.
- `categoria_tamano`: Pequeña, Mediana, Grande.
- `total_ambientes`: habitaciones + baños.
"""),
        new_code("""
# Asegurar tipos numéricos limpios
for col in ["precio", "metros_cuadrados", "banos", "ano_construccion", "garage"]:
    df_limpio[col] = pd.to_numeric(df_limpio[col], errors="coerce")

# Variables derivadas
anio_actual = 2026
df_limpio["antiguedad"] = anio_actual - df_limpio["ano_construccion"]
df_limpio["precio_m2"] = df_limpio["precio"] / df_limpio["metros_cuadrados"]
df_limpio["total_ambientes"] = df_limpio["habitaciones"] + df_limpio["banos"]

# Categorización de precios
precio_q = df_limpio["precio"].quantile([0.25, 0.5, 0.75, 0.9]).values
bins_precio = [-np.inf, precio_q[0], precio_q[1], precio_q[2], precio_q[3], np.inf]
labels_precio = ["Económica", "Media", "Alta", "Lujo", "Premium"]
df_limpio["categoria_precio"] = pd.cut(df_limpio["precio"], bins=bins_precio, labels=labels_precio)

# Categorización de tamaño
bins_tamano = [0, 100, 200, 300, np.inf]
labels_tamano = ["Pequeña", "Mediana", "Grande", "Muy grande"]
df_limpio["categoria_tamano"] = pd.cut(df_limpio["metros_cuadrados"], bins=bins_tamano, labels=labels_tamano)

print("Nuevas columnas creadas.")
df_limpio[["precio", "metros_cuadrados", "antiguedad", "precio_m2", "categoria_precio", "categoria_tamano"]].head()
"""),
        new_markdown("""
## 5. Transformación y normalización

Se aplican dos técnicas de escalamiento sobre las variables numéricas:
- **MinMaxScaler**: escala entre 0 y 1.
- **StandardScaler**: estandariza a media 0 y desviación estándar 1.
"""),
        new_code("""
# Seleccionar columnas numéricas para escalar
num_cols = ["precio", "metros_cuadrados", "habitaciones", "banos",
            "ano_construccion", "garage", "antiguedad", "precio_m2", "total_ambientes"]

minmax = MinMaxScaler()
std = StandardScaler()

df_minmax = pd.DataFrame(minmax.fit_transform(df_limpio[num_cols]), columns=[c + "_minmax" for c in num_cols])
df_std = pd.DataFrame(std.fit_transform(df_limpio[num_cols]), columns=[c + "_std" for c in num_cols])

# Unir al dataset original
df_final = pd.concat([df_limpio.reset_index(drop=True), df_minmax, df_std], axis=1)

print("Vista de variables escaladas:")
df_final[["precio", "precio_minmax", "precio_std", "metros_cuadrados", "metros_cuadrados_minmax", "metros_cuadrados_std"]].head()
"""),
        new_code("""
# Guardar dataset limpio y transformado
output_path = "info_venta_casa_limpio.csv"
df_final.to_csv(output_path, index=False)
print(f"Dataset final guardado en: {output_path}")
print(f"Dimensiones finales: {df_final.shape}")
"""),
        new_markdown("""
## Conclusiones

- Se importó el dataset sintético de 310 registros y 10 columnas.
- Se identificaron valores nulos en `precio`, `metros_cuadrados`, `banos`, `ano_construccion` y `garage`; se imputaron usando mediana y moda según el tipo de variable.
- Se eliminaron posibles duplicados.
- Se crearon variables derivadas (`antiguedad`, `precio_m2`, `total_ambientes`, `categoria_precio`, `categoria_tamano`) que enriquecen el análisis.
- Se normalizaron las variables numéricas con `MinMaxScaler` y `StandardScaler`, dejando el dataset listo para modelado posterior.
"""),
    ]

    save(nb, "tarea2/Tarea2_VentaCasas.ipynb")


def build_tarea3():
    nb = nbf.v4.new_notebook()
    nb["metadata"] = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        }
    }

    nb.cells = [
        new_markdown("""
# Tarea 3 — Análisis exploratorio y visualización del dataset Titanic

**Diplomado en Ciencia de Datos con Python — Módulo 1, Clase 3**  
**FIME - UANL | Ing. Bárbara Saldaña**

En esta tarea se utiliza el dataset público del Titanic para calcular estadística descriptiva, obtener la matriz de correlación y generar visualizaciones informativas.
"""),
        new_code("""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.io as pio
import ssl

# Evitar error de certificado SSL al descargar datasets públicos
ssl._create_default_https_context = ssl._create_unverified_context

# Renderer adecuado para entornos sin navegador interactivo
pio.renderers.default = "notebook_connected"

sns.set_theme(style="whitegrid")
"""),
        new_markdown("## 1. Carga del dataset"),
        new_code("""
# Cargar desde seaborn (dataset público)
df = sns.load_dataset("titanic")
print(f"Registros: {df.shape[0]}, Columnas: {df.shape[1]}")
df.head()
"""),
        new_markdown("## 2. Estadística descriptiva"),
        new_code("""
# Variables numéricas principales
num_cols = ["survived", "pclass", "age", "sibsp", "parch", "fare"]

print("Media:")
print(df[num_cols].mean(numeric_only=True))
print("Mediana:")
print(df[num_cols].median(numeric_only=True))
print("Moda:")
print(df[num_cols].mode().iloc[0])
print("Desviación estándar:")
print(df[num_cols].std(numeric_only=True))
"""),
        new_code("""
# Resumen compacto
print("Resumen descriptivo:")
df[num_cols].describe()
"""),
        new_markdown("## 3. Matriz de correlación"),
        new_code("""
# Usar solo columnas numéricas
corr = df[num_cols].corr()
print("Matriz de correlación:")
corr
"""),
        new_markdown("## 4. Visualizaciones"),
        new_markdown("### 4.1 Histograma de edad"),
        new_code("""
plt.figure(figsize=(8, 5))
sns.histplot(df["age"].dropna(), bins=30, kde=True, color="steelblue")
plt.title("Distribución de la edad de los pasajeros")
plt.xlabel("Edad (años)")
plt.ylabel("Frecuencia")
plt.show()
"""),
        new_markdown("### 4.2 Gráfico de barras: supervivencia por clase"),
        new_code("""
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="pclass", hue="survived", palette="viridis")
plt.title("Supervivencia por clase de boleto")
plt.xlabel("Clase")
plt.ylabel("Cantidad de pasajeros")
plt.legend(title="Sobrevivió", labels=["No", "Sí"])
plt.show()
"""),
        new_markdown("### 4.3 Scatterplot: edad vs tarifa"),
        new_code("""
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="age", y="fare", hue="survived", alpha=0.7, palette="coolwarm")
plt.title("Edad vs Tarifa pagada (coloreado por supervivencia)")
plt.xlabel("Edad")
plt.ylabel("Tarifa")
plt.show()
"""),
        new_markdown("### 4.4 Heatmap de correlación"),
        new_code("""
plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap="RdBu_r", center=0, fmt=".2f", linewidths=0.5)
plt.title("Mapa de calor de correlaciones")
plt.show()
"""),
        new_markdown("### 4.5 Gráfico interactivo con Plotly"),
        new_code("""
fig = px.scatter(
    df,
    x="age",
    y="fare",
    color="survived",
    symbol="pclass",
    hover_data=["sex", "embarked"],
    title="Edad vs Tarifa pagada (interactivo)",
    labels={"age": "Edad", "fare": "Tarifa", "survived": "Sobrevivió"},
)
fig.show()
"""),
        new_markdown("""
## 5. Conclusiones

- La mayoría de los pasajeros tenían entre 20 y 40 años, con una distribución sesgada hacia adultos jóvenes.
- Se observa una correlación negativa entre `pclass` y `survived`, lo que indica que los pasajeros de primera clase tuvieron mayor probabilidad de sobrevivir.
- `fare` presenta una correlación positiva con `survived`: a mayor tarifa pagada, mayor supervivencia.
- El heatmap permitió identificar rápidamente estas relaciones de manera conjunta.
- El gráfico de barras de supervivencia por clase fue el más útil para comprender el impacto socioeconómico en la supervivencia, ya que muestra claramente la diferencia entre clases.
- El scatterplot interactivo de Plotly aportó la capacidad de explorar combinaciones de edad, tarifa, clase y supervivencia de forma dinámica.
"""),
    ]

    save(nb, "tarea3/Tarea3_Titanic.ipynb")


def build_proyecto():
    nb = nbf.v4.new_notebook()
    nb["metadata"] = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        }
    }

    nb.cells = [
        new_markdown("""
# Proyecto Integrador — Limpieza, KPIs y visualización de un dataset "sucio"

**Diplomado en Ciencia de Datos con Python — Módulo 1, Clase 3**  
**FIME - UANL | Ing. Bárbara Saldaña**

Dataset seleccionado: **ventas sucias de una cadena de tiendas**.  
Contiene problemas reales de calidad: valores nulos, duplicados, formatos inconsistentes en fechas y outliers en ingresos.
"""),
        new_code("""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
pd.set_option("display.max_columns", None)
"""),
        new_markdown("## 1. Carga y exploración del dataset sucio"),
        new_code("""
df = pd.read_csv("ventas_tienda_sucio.csv")
print(f"Registros: {df.shape[0]}, Columnas: {df.shape[1]}")
df.head()
"""),
        new_code("""
print("Información general:")
df.info()
print("Valores nulos:")
print(df.isnull().sum())
print("Duplicados exactos:", df.duplicated().sum())
"""),
        new_markdown("## 2. Limpieza de datos"),
        new_code("""
df_limpio = df.copy()

# Normalizar nombres de columnas
df_limpio.columns = df_limpio.columns.str.strip().str.lower().str.replace(" ", "_")

# Convertir fechas (manejo de formatos mixtos)
df_limpio["fecha"] = pd.to_datetime(df_limpio["fecha"], errors="coerce", dayfirst=True)

# Limpiar texto: categoría y región
df_limpio["categoria"] = df_limpio["categoria"].str.strip().str.title()
df_limpio["region"] = df_limpio["region"].str.strip().str.upper()

# Eliminar duplicados exactos
df_limpio = df_limpio.drop_duplicates()

# Imputar cantidad con la mediana y categoría con "Desconocida"
df_limpio["cantidad"] = df_limpio["cantidad"].fillna(df_limpio["cantidad"].median())
df_limpio["categoria"] = df_limpio["categoria"].fillna("Desconocida")

# Eliminar registros sin fecha (no se puede imputar de forma segura)
df_limpio = df_limpio.dropna(subset=["fecha"])

# Calcular ingreso si falta: cantidad * precio_unitario
mask = df_limpio["ingreso"].isnull()
df_limpio.loc[mask, "ingreso"] = df_limpio.loc[mask, "cantidad"] * df_limpio.loc[mask, "precio_unitario"]

# Tratar outliers extremos en ingreso (método IQR)
Q1 = df_limpio["ingreso"].quantile(0.25)
Q3 = df_limpio["ingreso"].quantile(0.75)
IQR = Q3 - Q1
limite_inferior = Q1 - 3 * IQR
limite_superior = Q3 + 3 * IQR

outliers = df_limpio[(df_limpio["ingreso"] < limite_inferior) | (df_limpio["ingreso"] > limite_superior)]
print(f"Outliers detectados (IQR x3): {len(outliers)}")

# Para este análisis conservamos los outliers moderados, pero truncamos valores imposibles
# (ingreso negativo o cantidad negativa)
df_limpio = df_limpio[(df_limpio["ingreso"] >= 0) & (df_limpio["cantidad"] > 0)]

print("Registros finales después de limpieza:", df_limpio.shape[0])
print("Nulos restantes:")
print(df_limpio.isnull().sum())
"""),
        new_markdown("## 3. Cálculo de KPIs"),
        new_code("""
# Asegurar columnas numéricas
df_limpio["cantidad"] = pd.to_numeric(df_limpio["cantidad"], errors="coerce")
df_limpio["precio_unitario"] = pd.to_numeric(df_limpio["precio_unitario"], errors="coerce")
df_limpio["ingreso"] = pd.to_numeric(df_limpio["ingreso"], errors="coerce")

# KPIs generales
kpi_ingreso_total = df_limpio["ingreso"].sum()
kpi_venta_promedio = df_limpio["ingreso"].mean()
kpi_cantidad_total = df_limpio["cantidad"].sum()
kpi_ticket_promedio = kpi_ingreso_total / df_limpio.shape[0]

print(f"Ingreso total: ${kpi_ingreso_total:,.2f}")
print(f"Venta promedio por transacción: ${kpi_venta_promedio:,.2f}")
print(f"Cantidad total vendida: {kpi_cantidad_total:,.0f}")
print(f"Ticket promedio: ${kpi_ticket_promedio:,.2f}")
"""),
        new_code("""
# KPIs por categoría
kpis_categoria = df_limpio.groupby("categoria").agg(
    ingreso_total=("ingreso", "sum"),
    venta_promedio=("ingreso", "mean"),
    cantidad_total=("cantidad", "sum"),
    transacciones=("ingreso", "count"),
).sort_values("ingreso_total", ascending=False)

kpis_categoria["participacion_ingreso"] = kpis_categoria["ingreso_total"] / kpi_ingreso_total
print(kpis_categoria)
"""),
        new_markdown("## 4. Visualizaciones clave"),
        new_markdown("### 4.1 Ingreso mensual"),
        new_code("""
df_limpio["mes"] = df_limpio["fecha"].dt.to_period("M").astype(str)
ingreso_mensual = df_limpio.groupby("mes")["ingreso"].sum().reset_index()

plt.figure(figsize=(10, 5))
sns.lineplot(data=ingreso_mensual, x="mes", y="ingreso", marker="o", color="teal")
plt.title("Ingreso mensual")
plt.xlabel("Mes")
plt.ylabel("Ingreso ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
"""),
        new_markdown("### 4.2 Top 10 productos por ingreso"),
        new_code("""
top_productos = df_limpio.groupby("producto")["ingreso"].sum().sort_values(ascending=False).head(10).reset_index()

plt.figure(figsize=(10, 6))
sns.barplot(data=top_productos, y="producto", x="ingreso", palette="mako")
plt.title("Top 10 productos por ingreso")
plt.xlabel("Ingreso ($)")
plt.ylabel("Producto")
plt.tight_layout()
plt.show()
"""),
        new_markdown("### 4.3 Distribución de ingresos por región"),
        new_code("""
plt.figure(figsize=(9, 5))
sns.boxplot(data=df_limpio, x="region", y="ingreso", palette="Set2")
plt.title("Distribución de ingresos por región")
plt.xlabel("Región")
plt.ylabel("Ingreso ($)")
plt.tight_layout()
plt.show()
"""),
        new_markdown("## 5. Guardar dataset limpio"),
        new_code("""
df_limpio.to_csv("ventas_tienda_limpio.csv", index=False)
print("Dataset limpio guardado como ventas_tienda_limpio.csv")
print(f"Dimensiones: {df_limpio.shape}")
"""),
    ]

    save(nb, "proyecto_integrador/ProyectoIntegrador_VentasTienda.ipynb")


if __name__ == "__main__":
    build_tarea2()
    build_tarea3()
    build_proyecto()
    print("\nTodos los notebooks fueron generados.")
