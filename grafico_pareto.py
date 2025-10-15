import plotly.graph_objects as go
import pandas as pd

def grafico_pareto():
    df = pd.DataFrame({
        "Funcionário": ["Ana", "Bruno", "Carlos", "Diana"],
        "Faltas": [2, 5, 1, 4]
    }).sort_values("Faltas", ascending=False)
    df["Acumulado"] = df["Faltas"].cumsum() / df["Faltas"].sum() * 100
    fig = go.Figure()
    fig.add_bar(x=df["Funcionário"], y=df["Faltas"], name="Faltas")
    fig.add_scatter(x=df["Funcionário"], y=df["Acumulado"], name="Acumulado (%)", yaxis="y2")
    fig.update_layout(
        title="Gráfico de Pareto das Faltas",
        yaxis=dict(title="Faltas"),
        yaxis2=dict(title="Acumulado (%)", overlaying="y", side="right"),
        template="plotly_dark"
    )
    return fig