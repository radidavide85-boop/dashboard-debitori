from dash import html, dash_table, Input, Output
import dash_bootstrap_components as dbc

def dati_tecnici_fasi_layout():
    return html.Div([
        html.H2("📊 Dati Tecnici per Fasi", style={"textAlign": "center", "marginBottom": "30px", "color": "#0d6efd"}),

        html.Hr(),

        dbc.Row([
            dbc.Col(html.Div("PHASE 1: Out-of-court", style={"textAlign": "center", "fontSize": "30px"}), width=5),
            dbc.Col(html.Div(style={"height": "45px", "borderRight": "2px solid gray"}), width=1),
            dbc.Col(html.Div("PHASE 2: Injunction order", style={"textAlign": "center", "fontSize": "30px"}), width=5)
        ]),

        html.Hr(),

        dbc.Row([
            dbc.Col(dash_table.DataTable(id="table1", style_table={"overflowX": "auto"}), width=5),
            dbc.Col(html.Div(style={"height": "690px", "borderRight": "2px solid gray"}), width=1),
            dbc.Col(html.Div([
                dash_table.DataTable(id="table21", style_table={"overflowX": "auto"}),
                html.Div(style={"marginTop": "-420px"}),
                dash_table.DataTable(id="table22", style_table={"overflowX": "auto"})
            ]), width=5)
        ]),

        html.Hr(),

        dbc.Row([
            dbc.Col(html.Div("PHASE 3: Payment order", style={"textAlign": "center", "fontSize": "30px"}), width=5),
            dbc.Col(html.Div(style={"height": "45px", "borderRight": "2px solid gray"}), width=1),
            dbc.Col(html.Div("PHASE 4: Seizure", style={"textAlign": "center", "fontSize": "30px"}), width=5)
        ]),

        html.Hr(),

        dbc.Row([
            dbc.Col(dash_table.DataTable(id="table3", style_table={"overflowX": "auto"}), width=5),
            dbc.Col(html.Div(style={"height": "375px", "borderRight": "2px solid gray"}), width=1),
            dbc.Col(dash_table.DataTable(id="table4", style_table={"overflowX": "auto"}), width=5)
        ]),

        html.Hr(),

        html.Div(id="valtabpro2", style={"textAlign": "center", "fontSize": "16px", "marginBottom": "10px"}),
        html.Div(id="valtabpro3", style={"textAlign": "center", "fontSize": "16px"})
    ])




def register_technical_costs_callbacks(app):
    @app.callback(
        Output("valtabpro1", "children"),
        Input("table1", "data")
    )
    def update_valtabpro2(data):
        if data:
            return f"Table 1 contains {len(data)} rows"
        return "Table 1 is empty"
