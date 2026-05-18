# Dashboard Analítico Avanzado – Taller Práctico Clase 4

Proyecto individual de análisis de ventas ecommerce con **Big Data**, **PySpark**, **EDA**, **PCA** y **dashboard interactivo Dash**.

## Estructura del proyecto

```
proyecto_bigdata/
├── data/
│   ├── ventas_100k.csv      # Dataset original
│   └── ventas_500k.csv      # Generado (500k registros)
├── scripts/
│   ├── expandir_dataset.py
│   └── 01_pyspark_procesamiento.py
├── notebooks/
│   └── analisis.ipynb
├── dashboard/
│   └── app.py
├── output/
│   └── ventas_limpio.csv    # Salida tras PySpark
├── docs/
│   └── CONCLUSIONES.md
├── images/
└── requirements.txt
```

## Requisitos previos

- Python 3.10+
- **Java 8 u 11** (necesario para PySpark)
- Variables de entorno: `JAVA_HOME` apuntando a tu JDK

## Instalación

```bash
cd proyecto_bigdata
pip install -r requirements.txt
```

## Ejecución rápida (todo el pipeline)

Doble clic en `ejecutar_todo.bat` o en PowerShell:

```bash
.\ejecutar_todo.bat
```

## Ejecución paso a paso

### 1. Generar dataset de 500k registros

```bash
python scripts/expandir_dataset.py
```

### 2. Procesamiento con PySpark (Parte 1)

```bash
python scripts/01_pyspark_procesamiento.py
```

Genera `output/ventas_limpio.csv` y `output/ventas_limpio.parquet`.

### 3. Análisis exploratorio (Parte 2 y 3)

Abrir y ejecutar `notebooks/analisis.ipynb` en Jupyter o VS Code.

```bash
jupyter notebook notebooks/analisis.ipynb
```

### 4. Dashboard interactivo (Parte 4)

```bash
python dashboard/app.py
```

Abrir en el navegador: **http://127.0.0.1:8050**

## Contenido del dashboard

- **KPIs dinámicos**: ventas totales, utilidad, ticket promedio, número de órdenes
- **Filtros**: región, categoría, segmento, producto, rango de fechas
- **Botón** de restablecer filtros
- **Pestañas**: Resumen, Ventas, Rentabilidad, Análisis Avanzado (PCA)
- **Gráficos**: barras, líneas, histograma, dispersión, correlación, PCA

## Tecnologías

| Herramienta | Uso |
|-------------|-----|
| PySpark | Procesamiento masivo y limpieza |
| Pandas | EDA y carga en dashboard |
| Plotly | Visualizaciones interactivas |
| Dash | Dashboard web |
| Scikit-learn | PCA |

## Entregables del taller

- [x] Código fuente completo
- [x] Dataset (500k+ registros)
- [x] Dashboard funcional
- [x] README
- [x] Conclusiones (`docs/CONCLUSIONES.md`)

Para el **informe PDF**, incluir capturas del dashboard, metodología y conclusiones de `docs/CONCLUSIONES.md`.

## Autor

Taller Práctico – Clase 4 | Fecha de entrega: 17 Mayo 2026
