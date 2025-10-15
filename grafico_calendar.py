import plotly.express as px
import pandas as pd

def grafico_calendar():
    df = pd.DataFrame({
        "Data": pd.date_range("2023-10-01", periods=30),
        "Faltas": [abs((i*3)%5-2) for i in range(30)]
    })
    df["Dia"] = df["Data"].dt.day
    df["Semana"] = df["Data"].dt.isocalendar().week
    fig = px.density_heatmap(
        df,
        x="Semana",
        y="Dia",
        z="Faltas",
        color_continuous_scale="Turbo",
        title="Heatmap de Faltas por semana (Calendário)"
    )
    fig.update_layout(template="plotly_dark")
    return fig