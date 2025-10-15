import plotly.express as px
import pandas as pd

def grafico_sunburst():
    df = pd.DataFrame({
        "Departamento": ["RH", "RH", "TI", "TI"],
        "Equipe": ["A", "B", "A", "B"],
        "Funcionário": ["Ana", "Bruno", "Carlos", "Diana"],
        "Faltas": [2, 3, 1, 4]
    })
    fig = px.sunburst(df, path=["Departamento", "Equipe", "Funcionário"], values="Faltas", title="Faltas por Hierarquia")
    fig.update_layout(template="plotly_dark")
    return fig