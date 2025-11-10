from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc

def tempi_attrazione_layout():
    return html.Div([
        html.H2("⏱️ Tempi di Attrazione per Regioni", style={"textAlign": "center", "marginBottom": "30px", "color": "#0d6efd"}),

        dbc.Row([
            dbc.Col(html.Div("Northern region", style={"textAlign": "center", "fontSize": "30px"}), width=3),
            dbc.Col(html.Div(style={"height": "34px", "borderRight": "2px solid gray"}), width=1),
            dbc.Col(html.Div("Central region", style={"textAlign": "center", "fontSize": "30px"}), width=3),
            dbc.Col(html.Div(style={"height": "34px", "borderRight": "2px solid gray"}), width=1),
            dbc.Col(html.Div("Southern region", style={"textAlign": "center", "fontSize": "30px"}), width=3)
        ]),

        html.Hr(),

        html.Div(id="TT"),  # contenuto dinamico generato via callback

        html.Div(id="mediatt", style={"textAlign": "center", "fontSize": "16px", "marginTop": "20px"})
    ])

def register_technical_times_callbacks(app):
    @app.callback(
        Output("valtabpro2", "children"),
        Output("valtabpro3", "children"),
        Input("table1", "data"),
        Input("table3", "data")
    )
    def update_table_info(data1, data3):
        count1 = len(data1) if data1 else 0
        count3 = len(data3) if data3 else 0
        return (
            f"📍 Table 1 (Phase 1) contains {count1} rows",
            f"📍 Table 3 (Phase 3) contains {count3} rows"
        )
