import plotly.graph_objects as go

def grafico_radar():
    categorias = ['Pontualidade', 'Assiduidade', 'Produtividade', 'Colaboração', 'Iniciativa']
    valores = [80, 70, 90, 85, 75]
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=valores,
        theta=categorias,
        fill='toself',
        name='Funcionário X'
    ))
    fig.update_layout(
        polar=dict(bgcolor="rgba(0,0,0,0)"),
        template="plotly_dark",
        title="Radar de Indicadores"
    )
    return fig