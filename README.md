# Proyecto Integrador — Limpieza, KPIs y Visualización de un Dataset "Sucio"

**Diplomado en Ciencia de Datos con Python — Módulo 1, Clase 3**  
**FIME - UANL | Ing. Bárbara Saldaña**

## Repositorio

> **Nota:** Este repositorio fue preparado localmente. El enlace a GitHub se agregará una vez que se cuente con las credenciales de acceso para subirlo.

## Descripción del proyecto

Este proyecto aplica el ciclo completo de análisis de datos sobre un dataset intencionalmente "sucio" de ventas de una cadena de tiendas. El objetivo es demostrar las técnicas de limpieza, cálculo de indicadores clave (KPIs) y visualización vistas en clase.

## Dataset

- **Nombre:** `ventas_tienda_sucio.csv`
- **Registros iniciales:** 512
- **Columnas:** `id_venta`, `fecha`, `producto`, `categoria`, `region`, `cantidad`, `precio_unitario`, `ingreso`
- **Problemas de calidad incluidos:**
  - Valores nulos en `categoria`, `cantidad` e `ingreso`.
  - Registros duplicados.
  - Formatos inconsistentes en fechas (`dd/mm/aaaa` y `aaaa-mm-dd`).
  - Texto inconsistente en `region` (mayúsculas/minúsculas y espacios).
  - Outliers y valores imposibles (ingresos negativos, cantidades negativas).

## Metodología

1. **Carga y exploración:** se identificaron los problemas de calidad con `.info()`, `.isnull().sum()` y `.duplicated().sum()`.
2. **Limpieza:**
   - Normalización de nombres de columnas.
   - Estandarización de fechas, categorías y regiones.
   - Eliminación de duplicados exactos.
   - Imputación de valores faltantes en `cantidad` (mediana), `categoria` ("Desconocida") e `ingreso` (`cantidad × precio_unitario`).
   - Eliminación de registros con valores imposibles.
3. **KPIs:** se calcularon ingreso total, venta promedio, cantidad total vendida, ticket promedio y desglose por categoría.
4. **Visualizaciones:**
   - Ingreso mensual (línea).
   - Top 10 productos por ingreso (barras horizontales).
   - Distribución de ingresos por región (boxplot).

## Hallazgos principales

- Las categorías de **Tecnología** y **Oficina** concentran la mayor parte del ingreso total.
- Existe una estacionalidad mensual que puede observarse en la serie de ingresos.
- La región **Norte** presenta la mayor dispersión en el monto de las transacciones.

## Archivos del repositorio

| Archivo | Descripción |
|---|---|
| `ventas_tienda_sucio.csv` | Dataset original con problemas de calidad. |
| `ventas_tienda_limpio.csv` | Dataset limpio generado por el notebook. |
| `ProyectoIntegrador_VentasTienda.ipynb` | Notebook con el análisis completo. |
| `ProyectoIntegrador_VentasTienda_ejecutado.ipynb` | Notebook con las celdas ya ejecutadas. |
| `README.md` | Este documento. |

## Cómo ejecutar

```bash
# Desde esta carpeta, crear y activar entorno virtual
python3 -m venv .venv
source .venv/bin/activate  # En Windows: .venv\Scripts\activate

# Instalar dependencias
pip install pandas matplotlib seaborn jupyter

# Ejecutar el notebook
jupyter notebook ProyectoIntegrador_VentasTienda.ipynb
```

> En este entregable se usó un entorno virtual ubicado en la carpeta raíz del diplomado (`../.venv`). Si prefieres, puedes crear uno propio dentro de esta carpeta del proyecto.

## Conclusiones

El proyecto demuestra que un análisis robusto comienza con una limpieza adecuada de los datos. Una vez estandarizados e imputados los valores faltantes, los KPIs y las visualizaciones permiten tomar decisiones informadas sobre inventario, marketing y distribución regional.
