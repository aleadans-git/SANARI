import plotly.express as px
import pandas as pd

def grafico_box():
    df = pd.DataFrame({
        "Departamento": ["RH", "TI", "RH", "TI", "RH", "TI"],
        "Faltas": [2, 5, 3, 6, 4, 7]
    })
    fig = px.box(df, x="Departamento", y="Faltas", color="Departamento",
                 title="Distribuição de Faltas por Departamento")
    fig.update_layout(template="plotly_dark")
    return fig