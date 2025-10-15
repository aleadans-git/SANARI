import sys
import os

# Patch para Python 3.12+: restaurar pkgutil.find_loader
import pkgutil
if not hasattr(pkgutil, "find_loader"):
    import importlib.util
    def find_loader(module_name):
        spec = importlib.util.find_spec(module_name)
        return spec.loader if spec else None
    pkgutil.find_loader = find_loader

import dash
from dash import html, dcc
from grafico_barra import grafico_barra
from grafico_linha import grafico_linha
from grafico_pizza import grafico_pizza
from grafico_heatmap import grafico_heatmap
from grafico_area import grafico_area
from grafico_dispersao import grafico_dispersao
from grafico_box import grafico_box
from grafico_radar import grafico_radar
from grafico_gantt import grafico_gantt
from grafico_sunburst import grafico_sunburst
from grafico_treemap import grafico_treemap
from grafico_pareto import grafico_pareto
from grafico_bolha import grafico_bolha
from grafico_calendar import grafico_calendar
from grafico_sankey import grafico_sankey
from grafico_barra_empilhada import grafico_barra_empilhada

app = dash.Dash(__name__)

app.layout = html.Div(
    [
        html.H1("Dashboard de Faltas", style={"color": "white"}),
        dcc.Graph(figure=grafico_barra()),
        dcc.Graph(figure=grafico_linha()),
        dcc.Graph(figure=grafico_pizza()),
        dcc.Graph(figure=grafico_heatmap()),
        dcc.Graph(figure=grafico_area()),
        dcc.Graph(figure=grafico_dispersao()),
        dcc.Graph(figure=grafico_box()),
        dcc.Graph(figure=grafico_radar()),
        dcc.Graph(figure=grafico_gantt()),
        dcc.Graph(figure=grafico_sunburst()),
        dcc.Graph(figure=grafico_treemap()),
        dcc.Graph(figure=grafico_pareto()),

        dcc.Graph(figure=grafico_calendar()),
        dcc.Graph(figure=grafico_sankey()),
        dcc.Graph(figure=grafico_barra_empilhada()),
    ],
    style={
        "backgroundColor": "#111111",
        "minHeight": "100vh",
        "padding": "20px"
    }
)

if __name__ == "__main__":
    # Para rodar localmente:
    app.run(debug=True)
    
    # Para rodar no Render, use este bloco (descomente se for publicar):
    # port = int(os.environ.get("PORT", 8050))
    # app.run(debug=True, host="0.0.0.0", port=port)

