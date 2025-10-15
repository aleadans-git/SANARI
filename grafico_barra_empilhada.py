import plotly.express as px
import pandas as pd

def grafico_barra_empilhada():
    df = pd.DataFrame({
        "Funcionário": ["Ana", "Bruno", "Carlos", "Diana"],
        "Faltas Justificadas": [1, 2, 1, 2],
        "Faltas Não Justificadas": [2, 3, 1, 2]
    })
    df = df.melt(id_vars="Funcionário", var_name="Tipo", value_name="Faltas")
    fig = px.bar(df, x="Funcionário", y="Faltas", color="Tipo", title="Faltas Justificadas x Não Justificadas (Empilhado)")
    fig.update_layout(template="plotly_dark", barmode="stack")
    return fig