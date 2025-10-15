import plotly.express as px
import numpy as np
import pandas as pd

def grafico_heatmap():
    data = np.random.randint(0, 5, size=(5, 4))
    df = pd.DataFrame(data, columns=["Ana", "Bruno", "Carlos", "Diana"], index=["Seg", "Ter", "Qua", "Qui", "Sex"])
    fig = px.imshow(
        df,
        text_auto=True,
        color_continuous_scale="Turbo",
        aspect="auto",
        title="Mapa de calor de faltas"
    )
    fig.update_layout(
        template="plotly_dark",
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    return fig