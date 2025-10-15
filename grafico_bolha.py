import plotly.express as px
import pandas as pd

def grafico_bolha():
    df = pd.DataFrame({
        "Funcionário": ["Ana", "Bruno", "Carlos", "Diana"],
        "Faltas": [3, 5, 2, 4],
        "Projetos": [2, 3, 1, 4]
    })
    fig = px.scatter(df, x="Projetos", y="Faltas", size="Faltas", color="Funcionário",
                     title="Faltas vs Projetos (Bolhas)")
    fig.update_layout(template="plotly_dark")
    return fig