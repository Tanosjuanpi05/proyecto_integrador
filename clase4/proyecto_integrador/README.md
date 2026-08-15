# Proyecto Integrador — Análisis de Ventas de Café

## Dataset

`Coffe_sales.csv` contiene 3,547 transacciones de una cafetería durante el año 2024.

**Variables principales:**

- `hour_of_day`: hora en que se realizó la venta.
- `cash_type`: método de pago (en este dataset siempre es `card`).
- `money`: monto de la transacción.
- `coffee_name`: nombre del producto vendido.
- `Time_of_Day`: momento del día (`Morning`, `Afternoon`, `Night`).
- `Weekday` / `Weekdaysort`: día de la semana y su orden.
- `Month_name` / `Monthsort`: mes y su orden.
- `Date` / `Time`: fecha y hora exacta de la transacción.

## Limpieza realizada

1. **Valores nulos:** se verificó que no existen valores nulos en ninguna columna.
2. **Duplicados:** se verificó que no existen filas duplicadas.
3. **Tipos de datos:** la columna `Date` se convirtió a formato `datetime` y se extrajeron `Year` y `Month`.
4. **Consistencia:**
   - Se validó que no haya montos menores o iguales a cero.
   - Se comparó `Month_name`/`Monthsort` con el mes real de `Date`; no se encontraron inconsistencias.
   - Se identificó que los precios varían dentro de un mismo producto, lo cual puede deberse a distintos tamaños, promociones o impuestos; se conservaron los registros por ser numéricamente válidos.

## KPIs calculados

| KPI | Valor |
|---|---|
| Total de ventas | ~$112,243.60 |
| Número de transacciones | 3,547 |
| Ticket promedio | ~$31.65 |
| Producto más vendido (transacciones) | Americano with Milk |
| Día con más ventas | Tue |
| Hora pico | 10:00 h |

## Gráficos incluidos

1. **Ventas totales por producto:** gráfico de barras horizontales que muestra cuáles productos generan más ingresos.
2. **Transacciones por hora del día:** gráfico de líneas que identifica la hora pico de ventas.
3. **Ventas por día de la semana:** gráfico de barras verticales que compara el desempeño entre días.

## Conclusiones principales

- Los productos más populares son `Americano with Milk` y `Latte`, tanto en volumen como en ingresos.
- La hora pico de ventas es la mañana, alrededor de las 10:00 h.
- Los días entre semana generan un volumen de ventas similar al de los fines de semana, por lo que la demanda es estable durante toda la semana.
- El ticket promedio de ~$31.65 permite proyectar ingresos futuros y planificar inventarios.

## Cómo ejecutar el notebook

```bash
# Desde la carpeta del proyecto
jupyter notebook proyecto_integrador.ipynb
```

O con `nbconvert`:

```bash
python -m nbconvert --execute proyecto_integrador.ipynb --to html
```
