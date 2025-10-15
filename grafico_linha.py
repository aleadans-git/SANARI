import plotly.graph_objects as go

def grafico_linha():
    dias = ["Seg", "Ter", "Qua", "Qui", "Sex"]
    faltas = [1, 3, 2, 4, 1]
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dias, y=faltas, mode='lines+markers',
        line=dict(color='deepskyblue', width=4, shape='spline'),
        marker=dict(size=12, color='orange', line=dict(width=2, color='darkblue')),
        fill='tozeroy',
        hovertemplate='Dia: %{x}<br>Faltas: %{y}<extra></extra>'
    ))
    fig.update_layout(
        title="Faltas ao longo da semana",
        template="plotly_dark",
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    return fig