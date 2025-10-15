import plotly.graph_objects as go

def grafico_area():
    x = ["Jan", "Fev", "Mar", "Abr", "Mai"]
    y = [10, 15, 13, 17, 14]
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=x, y=y, fill='tozeroy', mode='none',
        fillcolor='rgba(0,176,246,0.4)'
    ))
    fig.update_layout(title="Evolução de Faltas (Área)", template="plotly_dark")
    return fig