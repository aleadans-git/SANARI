import plotly.graph_objects as go

def grafico_barra():
    funcionarios = ["Ana", "Bruno", "Carlos", "Diana"]
    faltas = [3, 5, 2, 4]
    fig = go.Figure(go.Bar(
        x=faltas,
        y=funcionarios,
        orientation='h',
        marker=dict(
            color=faltas,
            colorscale='Viridis',
            line=dict(color='rgba(58,71,80,1.0)', width=2)
        ),
        hovertemplate='<b>%{y}</b><br>Faltas: %{x}<extra></extra>'
    ))
    fig.update_layout(
        title="Faltas por Funcionário",
        template="plotly_dark",
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    return fig