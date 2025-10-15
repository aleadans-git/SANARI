import plotly.express as px
import pandas as pd

def grafico_treemap():
    df = pd.DataFrame({
        "Departamento": ["RH", "RH", "TI", "TI"],
        "Funcionário": ["Ana", "Bruno", "Carlos", "Diana"],
        "Faltas": [2, 3, 1, 4]
    })
    fig = px.treemap(df, path=["Departamento", "Funcionário"], values="Faltas", title="Proporção de Faltas por Funcionário")
    fig.update_layout(template="plotly_dark")
    return fig