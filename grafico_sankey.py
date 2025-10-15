import plotly.graph_objects as go

def grafico_sankey():
    fig = go.Figure(data=[go.Sankey(
        node=dict(
            pad=15, thickness=20,
            line=dict(color="black", width=0.5),
            label=["RH", "TI", "Faltas Justificadas", "Faltas Não Justificadas"],
            color=["blue", "green", "orange", "red"]
        ),
        link=dict(
            source=[0, 1, 0, 1],
            target=[2, 2, 3, 3],
            value=[5, 3, 2, 4]
        ))])
    fig.update_layout(title="Fluxo de Faltas entre Departamentos", template="plotly_dark")
    return fig