import plotly.graph_objects as go

def grafico_pizza():
    labels = ["Presenças", "Faltas"]
    values = [90, 10]
    fig = go.Figure(go.Pie(
        labels=labels, values=values, hole=0.5,
        pull=[0, 0.2],
        marker=dict(colors=["#00cc96", "#EF553B"]),
        textinfo='label+percent',
        insidetextorientation='radial'
    ))
    fig.update_layout(
        title="Proporção de Faltas",
        template="plotly_dark",
        showlegend=True
    )
    return fig