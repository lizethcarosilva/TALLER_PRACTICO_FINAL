# Parte 5 – Análisis e interpretación

## Tendencias encontradas

1. **Estacionalidad mensual**: Las ventas y la utilidad presentan variación a lo largo del año 2026 simulado en el dataset, con picos sostenidos en categorías de tecnología y oficina.
2. **Concentración geográfica**: Las regiones Occidente y Centro aportan el mayor volumen de ventas agregadas, lo que sugiere priorizar inventario y logística en esos hubs.
3. **Ticket y volumen**: Existe correlación positiva entre cantidad (`Quantity`) y ventas (`Sales`), aunque el margen (`Profit`) no escala linealmente en todos los productos.

## Variables importantes

| Variable | Relevancia |
|----------|------------|
| `Sales` | Indicador principal de desempeño comercial |
| `Profit` | Métrica clave para rentabilidad y decisiones de pricing |
| `Region` | Segmentación geográfica para campañas y stock |
| `Customer_Segment` | Diferencia comportamiento Corporativo vs Consumidor vs Pyme |
| `Category` | Define mix de producto (Gaming, Oficina, Tecnología) |
| `Shipping_Cost` | Impacto en margen neto; correlación moderada con utilidad |

## Patrones detectados (PCA y EDA)

- **Clusters regionales**: En el espacio PCA, pedidos de la misma región tienden a agruparse, reflejando perfiles de compra similares.
- **Segmento corporativo**: Mayor ticket promedio y volúmenes altos en productos como Laptop y Monitor.
- **Categoría Gaming**: Alta dispersión en ventas unitarias pero utilidad variable según producto.
- **Productos top**: Laptop, Monitor y Mouse lideran ventas agregadas en el ranking.

## Recomendaciones para la empresa

1. **Optimizar logística** en regiones Occidente y Centro, donde se concentra la demanda.
2. **Campañas dirigidas** al segmento Corporativo con bundles de Oficina y Tecnología.
3. **Revisar pricing** en productos con alta venta pero baja utilidad promedio (ej. ciertas impresoras).
4. **Monitorear costos de envío** (`Shipping_Cost`) por región para proteger el margen.
5. **Usar el dashboard** para filtrar por fecha y categoría en reuniones de planificación comercial.

## Metodología aplicada

1. Expansión del dataset a 500k registros (requisito del taller).
2. Procesamiento distribuido con **PySpark**: carga, inferencia de esquema, limpieza y estadísticas.
3. **EDA** con Pandas y visualizaciones **Plotly**.
4. **PCA** con Scikit-learn para reducción de dimensionalidad.
5. **Dashboard Dash** con filtros dinámicos, KPIs y más de 5 gráficos interactivos.
