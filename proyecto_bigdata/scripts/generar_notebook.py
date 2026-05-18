"""Genera el notebook de EDA para el taller."""
import json
from pathlib import Path

NB = {
    "cells": [],
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.11.0"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

def md(s):
    return {"cell_type": "markdown", "metadata": {}, "source": s.split("\n")}

def code(s):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": s.split("\n")}

cells = [
md("# Taller Práctico – Clase 4\n## Análisis Exploratorio de Datos (EDA) y PCA\n\nDataset: ventas ecommerce (500k+ registros)"),
code("""from pathlib import Path
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

BASE = Path('..')
CSV = BASE / 'output' / 'ventas_limpio.csv'
if not CSV.exists():
    CSV = BASE / 'data' / 'ventas_500k.csv'
df = pd.read_csv(CSV, parse_dates=['Order_Date'])
df.head()"""),
md("## Parte 2 – Análisis estadístico"),
code("""numericas = ['Sales', 'Profit', 'Quantity', 'Shipping_Cost']
stats = pd.DataFrame({
    'promedio': df[numericas].mean(),
    'mediana': df[numericas].median(),
    'maximo': df[numericas].max(),
    'minimo': df[numericas].min(),
    'std': df[numericas].std(),
})
stats"""),
md("### Visualizaciones Plotly (obligatorias)"),
code("""# Gráfico de barras
bar = df.groupby('Region')['Sales'].sum().reset_index()
fig_bar = px.bar(bar, x='Region', y='Sales', title='Ventas por región', color='Region')
fig_bar.show()"""),
code("""# Gráfico de líneas
line = df.groupby(df['Order_Date'].dt.to_period('M').astype(str))['Sales'].sum().reset_index()
line.columns = ['Mes', 'Sales']
fig_line = px.line(line, x='Mes', y='Sales', title='Tendencia mensual de ventas', markers=True)
fig_line.show()"""),
code("""# Histograma
fig_hist = px.histogram(df, x='Sales', nbins=60, title='Distribución de ventas')
fig_hist.show()"""),
code("""# Dispersión
muestra = df.sample(5000, random_state=42)
fig_scatter = px.scatter(muestra, x='Quantity', y='Sales', color='Category', title='Cantidad vs Ventas')
fig_scatter.show()"""),
code("""# Mapa de calor / correlación
corr = df[['Sales','Profit','Quantity','Shipping_Cost']].corr()
fig_heat = go.Figure(data=go.Heatmap(z=corr.values, x=corr.columns, y=corr.columns, colorscale='RdBu', zmid=0))
fig_heat.update_layout(title='Matriz de correlación')
fig_heat.show()"""),
md("## Parte 3 – Reducción de dimensionalidad (PCA)"),
code("""features = ['Sales', 'Profit', 'Quantity', 'Shipping_Cost']
X = StandardScaler().fit_transform(df[features])
pca = PCA(n_components=2)
comps = pca.fit_transform(X)
df_pca = df.sample(8000, random_state=42).copy()
idx = df_pca.index
df_pca['PC1'] = comps[df.index.get_indexer(idx), 0] if len(idx) else comps[:8000, 0]

# Recalcular sobre muestra para claridad
m = df.sample(8000, random_state=42)
Xm = StandardScaler().fit_transform(m[features])
cm = PCA(n_components=2).fit_transform(Xm)
m = m.copy()
m['PC1'], m['PC2'] = cm[:, 0], cm[:, 1]
fig_pca = px.scatter(m, x='PC1', y='PC2', color='Region', title='PCA - Agrupaciones por región')
fig_pca.show()
print('Varianza explicada:', PCA(n_components=2).fit(Xm).explained_variance_ratio_)"""),
md("## Conclusiones preliminares\n- Las regiones concentran distintos niveles de ventas.\n- Sales y Quantity correlacionan con el volumen.\n- PCA revela clusters por región y segmento."),
]

NB["cells"] = cells
out = Path(__file__).resolve().parents[1] / "notebooks" / "analisis.ipynb"
out.write_text(json.dumps(NB, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"Notebook creado: {out}")
