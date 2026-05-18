# Informe PDF – Taller Práctico Clase 4

Use este documento como base para su entrega en PDF.

---

## 1. Introducción

Este proyecto analiza **500.000 transacciones de ventas ecommerce** para apoyar decisiones estratégicas de una empresa comercial. Se aplicaron técnicas de Big Data, EDA, reducción de dimensionalidad (PCA) y un dashboard interactivo con Dash.

## 2. Objetivos

- Procesar datos masivos con PySpark.
- Realizar análisis exploratorio y visualización con Plotly.
- Identificar patrones mediante PCA.
- Construir un dashboard con KPIs y filtros dinámicos.
- Formular recomendaciones de negocio.

## 3. Metodología

| Fase | Herramienta | Actividad |
|------|-------------|-----------|
| 1 | PySpark | Carga CSV, limpieza, estadísticas |
| 2 | Pandas + Plotly | EDA y gráficos obligatorios |
| 3 | Scikit-learn | PCA (2 componentes) |
| 4 | Dash | Dashboard interactivo |
| 5 | Documento | Conclusiones y recomendaciones |

**Dataset:** ventas ecommerce (Order_ID, Product, Category, Region, Sales, Profit, Quantity, Customer_Segment, Shipping_Cost, Order_Date).

## 4. Capturas del dashboard

*(Inserte capturas de: página principal con KPIs, pestaña Ventas, Rentabilidad, PCA, filtros activos)*

## 5. Explicación del análisis

- **Ventas totales y por región:** distribución equilibrada entre Centro, Occidente, Norte y Sur.
- **Productos líderes:** Mouse, Impresora, Monitor, Teclado y Tablet concentran el mayor volumen.
- **Correlaciones:** relación débil entre Sales y Profit; el margen depende más del mix de producto.
- **PCA:** agrupaciones visibles por región y segmento de cliente.

## 6. Conclusiones

Ver archivo completo: `docs/CONCLUSIONES.md`

**Recomendaciones clave:**
1. Priorizar logística en Centro y Occidente.
2. Campañas al segmento Corporativo.
3. Revisar pricing en productos de alto volumen y baja utilidad.
4. Monitorear costos de envío por región.

---

**Fecha de entrega:** 17 Mayo 2026
