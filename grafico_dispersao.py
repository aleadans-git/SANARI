import plotly.express as px
import pandas as pd

def grafico_dispersao():
    df = pd.DataFrame({
        "Funcionário": ["Ana", "Bruno", "Carlos", "Diana", "Edu"],
        "Faltas": [3, 5, 2, 4, 6],
        "Projetos": [2, 3, 1, 4, 2]
    })
    fig = px.scatter(df, x="Projetos", y="Faltas", color="Funcionário",
                     size="Faltas", title="Faltas vs Projetos")
    fig.update_layout(template="plotly_dark")
    return fig