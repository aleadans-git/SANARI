import plotly.express as px
import pandas as pd

def grafico_gantt():
    df = pd.DataFrame([
        dict(Tarefa="Ana", Início="2023-10-01", Fim="2023-10-05"),
        dict(Tarefa="Bruno", Início="2023-10-03", Fim="2023-10-07"),
    ])
    fig = px.timeline(df, x_start="Início", x_end="Fim", y="Tarefa", color="Tarefa", title="Períodos de Ausência")
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(template="plotly_dark")
    return fig