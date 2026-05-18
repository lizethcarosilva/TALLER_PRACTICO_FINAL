"""
Parte 4 - Dashboard interactivo con Dash
Dashboard analítico de ventas ecommerce con KPIs y visualizaciones dinámicas.
"""
from pathlib import Path

import dash
import dash_bootstrap_components as dbc
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Input, Output, State, dcc, html
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

BASE = Path(__file__).resolve().parents[1]
DATA_CSV = BASE / "output" / "ventas_limpio.csv"
DATA_FALLBACK = BASE / "data" / "ventas_500k.csv"


def cargar_datos():
    ruta = DATA_CSV if DATA_CSV.exists() else DATA_FALLBACK
    if not ruta.exists():
        raise FileNotFoundError(
            "Ejecute primero: python scripts/expandir_dataset.py "
            "y python scripts/01_pyspark_procesamiento.py"
        )
    df = pd.read_csv(
        ruta,
        parse_dates=["Order_Date"],
        dtype={
            "Product": "category",
            "Category": "category",
            "Region": "category",
            "Customer_Segment": "category",
        },
    )
    df["Mes"] = df["Order_Date"].dt.to_period("M").astype(str)
    df["Margen"] = df["Profit"] / df["Sales"].replace(0, np.nan)
    return df


DF = cargar_datos()

REGIONS = sorted(DF["Region"].unique())
CATEGORIES = sorted(DF["Category"].unique())
SEGMENTS = sorted(DF["Customer_Segment"].unique())
PRODUCTS = sorted(DF["Product"].unique())
MIN_DATE = DF["Order_Date"].min().date()
MAX_DATE = DF["Order_Date"].max().date()

# PCA precalculado para pestaña avanzada
FEATURES_PCA = ["Sales", "Profit", "Quantity", "Shipping_Cost"]
X = StandardScaler().fit_transform(DF[FEATURES_PCA].fillna(0))
PCA_COMPONENTS = PCA(n_components=2, random_state=42).fit_transform(X)
DF_PCA = DF.copy()
DF_PCA["PC1"] = PCA_COMPONENTS[:, 0]
DF_PCA["PC2"] = PCA_COMPONENTS[:, 1]

app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.FLATLY, dbc.icons.BOOTSTRAP],
    suppress_callback_exceptions=True,
    title="Dashboard Ventas Ecommerce",
)
server = app.server

COLOR_PRIMARY = "#1a5276"
COLOR_ACCENT = "#2e86c1"


def filtrar_df(regiones, categorias, segmentos, productos, fecha_inicio, fecha_fin):
    mask = (
        DF["Region"].isin(regiones)
        & DF["Category"].isin(categorias)
        & DF["Customer_Segment"].isin(segmentos)
        & DF["Product"].isin(productos)
    )
    if fecha_inicio and fecha_fin:
        mask &= (DF["Order_Date"] >= pd.Timestamp(fecha_inicio)) & (
            DF["Order_Date"] <= pd.Timestamp(fecha_fin)
        )
    return DF[mask]


def tarjeta_kpi(titulo, valor, icono, color="primary"):
    return dbc.Col(
        dbc.Card(
            dbc.CardBody(
                [
                    html.Div(
                        [
                            html.I(className=f"bi bi-{icono} fs-2 text-{color}"),
                            html.Div(
                                [
                                    html.P(titulo, className="text-muted mb-0 small"),
                                    html.H4(valor, className="fw-bold mb-0"),
                                ],
                                className="ms-3",
                            ),
                        ],
                        className="d-flex align-items-center",
                    )
                ]
            ),
            className="shadow-sm border-0 h-100",
        ),
        md=3,
        sm=6,
        xs=12,
        className="mb-3",
    )


sidebar = dbc.Card(
    [
        html.H5("Filtros", className="fw-bold mb-3"),
        html.Label("Región", className="small fw-semibold"),
        dcc.Dropdown(
            id="filtro-region",
            options=[{"label": r, "value": r} for r in REGIONS],
            value=REGIONS,
            multi=True,
            placeholder="Seleccione región",
        ),
        html.Label("Categoría", className="small fw-semibold mt-3"),
        dcc.Dropdown(
            id="filtro-categoria",
            options=[{"label": c, "value": c} for c in CATEGORIES],
            value=CATEGORIES,
            multi=True,
        ),
        html.Label("Segmento cliente", className="small fw-semibold mt-3"),
        dcc.Dropdown(
            id="filtro-segmento",
            options=[{"label": s, "value": s} for s in SEGMENTS],
            value=SEGMENTS,
            multi=True,
        ),
        html.Label("Producto", className="small fw-semibold mt-3"),
        dcc.Dropdown(
            id="filtro-producto",
            options=[{"label": p, "value": p} for p in PRODUCTS],
            value=PRODUCTS,
            multi=True,
        ),
        html.Label("Rango de fechas", className="small fw-semibold mt-3"),
        dcc.DatePickerRange(
            id="filtro-fechas",
            min_date_allowed=MIN_DATE,
            max_date_allowed=MAX_DATE,
            start_date=MIN_DATE,
            end_date=MAX_DATE,
            display_format="YYYY-MM-DD",
        ),
        dbc.Button(
            "Restablecer filtros",
            id="btn-reset",
            color="secondary",
            outline=True,
            className="w-100 mt-4",
        ),
    ],
    body=True,
    className="shadow-sm",
)

app.layout = dbc.Container(
    [
        dbc.Row(
            dbc.Col(
                [
                    html.H2(
                        "Dashboard Analítico de Ventas Ecommerce",
                        className="fw-bold",
                        style={"color": COLOR_PRIMARY},
                    ),
                    html.P(
                        "Análisis de 500k+ transacciones para decisiones estratégicas. "
                        "Incluye procesamiento Big Data (PySpark), EDA, PCA y visualización interactiva.",
                        className="text-muted",
                    ),
                ]
            ),
            className="py-4",
        ),
        dbc.Row(
            [
                dbc.Col(sidebar, md=3),
                dbc.Col(
                    [
                        html.Div(id="kpis-container"),
                        dcc.Tabs(
                            id="tabs",
                            value="tab-ventas",
                            children=[
                                dcc.Tab(label="Resumen", value="tab-resumen"),
                                dcc.Tab(label="Ventas", value="tab-ventas"),
                                dcc.Tab(label="Rentabilidad", value="tab-rent"),
                                dcc.Tab(label="Análisis Avanzado (PCA)", value="tab-pca"),
                            ],
                            className="mb-3",
                        ),
                        html.Div(id="tab-content"),
                    ],
                    md=9,
                ),
            ]
        ),
    ],
    fluid=True,
    className="pb-5",
)


@app.callback(
    Output("filtro-region", "value"),
    Output("filtro-categoria", "value"),
    Output("filtro-segmento", "value"),
    Output("filtro-producto", "value"),
    Output("filtro-fechas", "start_date"),
    Output("filtro-fechas", "end_date"),
    Input("btn-reset", "n_clicks"),
    prevent_initial_call=True,
)
def reset_filtros(_):
    return REGIONS, CATEGORIES, SEGMENTS, PRODUCTS, MIN_DATE, MAX_DATE


@app.callback(
    Output("kpis-container", "children"),
    Output("tab-content", "children"),
    Input("filtro-region", "value"),
    Input("filtro-categoria", "value"),
    Input("filtro-segmento", "value"),
    Input("filtro-producto", "value"),
    Input("filtro-fechas", "start_date"),
    Input("filtro-fechas", "end_date"),
    Input("tabs", "value"),
)
def actualizar_dashboard(regiones, categorias, segmentos, productos, f_ini, f_fin, tab):
    if not all([regiones, categorias, segmentos, productos]):
        return html.Div(), html.P("Seleccione al menos un valor en cada filtro.")

    df = filtrar_df(regiones, categorias, segmentos, productos, f_ini, f_fin)
    if df.empty:
        return html.Div(), dbc.Alert("No hay datos para los filtros seleccionados.", color="warning")

    total_ventas = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    ticket_promedio = df["Sales"].mean()
    n_ordenes = len(df)

    kpis = dbc.Row(
        [
            tarjeta_kpi("Ventas totales", f"${total_ventas:,.0f}", "cart-check", "primary"),
            tarjeta_kpi("Utilidad total", f"${total_profit:,.0f}", "graph-up-arrow", "success"),
            tarjeta_kpi("Ticket promedio", f"${ticket_promedio:,.0f}", "receipt", "info"),
            tarjeta_kpi("Órdenes", f"{n_ordenes:,}", "box-seam", "warning"),
        ]
    )

    if tab == "tab-resumen":
        contenido = layout_resumen(df)
    elif tab == "tab-ventas":
        contenido = layout_ventas(df)
    elif tab == "tab-rent":
        contenido = layout_rentabilidad(df)
    else:
        contenido = layout_pca(df, regiones, categorias, segmentos, productos, f_ini, f_fin)

    return kpis, contenido


def layout_resumen(df):
    por_region = df.groupby("Region", as_index=False)["Sales"].sum()
    fig_bar = px.bar(
        por_region, x="Region", y="Sales", title="Ventas por región",
        color="Region", template="plotly_white",
    )
    fig_bar.update_layout(showlegend=False, height=380)

    por_mes = df.groupby("Mes", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
    fig_line = px.line(
        por_mes, x="Mes", y=["Sales", "Profit"],
        title="Evolución mensual de ventas y utilidad", template="plotly_white",
    )
    fig_line.update_layout(height=380, legend_title="Métrica")

    return dbc.Row(
        [
            dbc.Col(dcc.Graph(figure=fig_bar), md=6),
            dbc.Col(dcc.Graph(figure=fig_line), md=6),
        ]
    )


def layout_ventas(df):
    por_producto = df.groupby("Product", as_index=False)["Sales"].sum().nlargest(10, "Sales")
    fig_bar = px.bar(
        por_producto, x="Product", y="Sales", title="Top 10 productos por ventas",
        color="Sales", color_continuous_scale="Blues", template="plotly_white",
    )

    fig_hist = px.histogram(
        df, x="Sales", nbins=50, title="Distribución de ventas (histograma)",
        marginal="box", template="plotly_white",
    )

    fig_scatter = px.scatter(
        df.sample(min(5000, len(df)), random_state=42),
        x="Quantity", y="Sales", color="Category", size="Profit",
        hover_data=["Product", "Region"], title="Cantidad vs Ventas (dispersión)",
        template="plotly_white", opacity=0.7,
    )

    return dbc.Row(
        [
            dbc.Col(dcc.Graph(figure=fig_bar), md=12, className="mb-3"),
            dbc.Col(dcc.Graph(figure=fig_hist), md=6),
            dbc.Col(dcc.Graph(figure=fig_scatter), md=6),
        ]
    )


def layout_rentabilidad(df):
    corr = df[["Sales", "Profit", "Quantity", "Shipping_Cost", "Margen"]].corr()
    fig_heat = go.Figure(
        data=go.Heatmap(
            z=corr.values, x=corr.columns, y=corr.columns,
            colorscale="RdBu", zmid=0, text=np.round(corr.values, 2),
            texttemplate="%{text}", textfont={"size": 10},
        )
    )
    fig_heat.update_layout(title="Mapa de correlación", height=420, template="plotly_white")

    por_segmento = df.groupby("Customer_Segment", as_index=False).agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum")
    )
    fig_line = px.line(
        por_segmento, x="Customer_Segment", y="Profit", markers=True,
        title="Utilidad por segmento de cliente", template="plotly_white",
    )

    por_cat = df.groupby("Category")["Profit"].mean().reset_index()
    fig_bar = px.bar(
        por_cat, x="Category", y="Profit", title="Utilidad promedio por categoría",
        color="Profit", color_continuous_scale="Greens", template="plotly_white",
    )

    return dbc.Row(
        [
            dbc.Col(dcc.Graph(figure=fig_heat), md=6),
            dbc.Col(dcc.Graph(figure=fig_line), md=6, className="mb-3"),
            dbc.Col(dcc.Graph(figure=fig_bar), md=12),
        ]
    )


def layout_pca(df, regiones, categorias, segmentos, productos, f_ini, f_fin):
    mask = (
        DF_PCA["Region"].isin(regiones)
        & DF_PCA["Category"].isin(categorias)
        & DF_PCA["Customer_Segment"].isin(segmentos)
        & DF_PCA["Product"].isin(productos)
    )
    if f_ini and f_fin:
        mask &= (DF_PCA["Order_Date"] >= pd.Timestamp(f_ini)) & (
            DF_PCA["Order_Date"] <= pd.Timestamp(f_fin)
        )
    df_pca = DF_PCA[mask].sample(min(8000, mask.sum()), random_state=42)

    fig_pca = px.scatter(
        df_pca, x="PC1", y="PC2", color="Region", symbol="Customer_Segment",
        hover_data=["Product", "Sales", "Profit"],
        title="PCA: patrones y agrupaciones en ventas",
        template="plotly_white", opacity=0.75,
    )
    fig_pca.update_layout(height=500)

    explicacion = dbc.Alert(
        [
            html.Strong("Interpretación PCA: "),
            "Los componentes principales condensan Sales, Profit, Quantity y Shipping_Cost. "
            "Agrupaciones cercanas indican comportamientos comerciales similares entre regiones y segmentos.",
        ],
        color="info",
    )

    return html.Div([explicacion, dcc.Graph(figure=fig_pca)])


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=8050)
