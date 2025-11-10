from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc

def type_of_employment_layout():
    return html.Div([
        html.H2("Type of Employment", style={"textAlign": "center", "marginBottom": "30px"}),

        dcc.Store(id="region_store"),

        dbc.Row([
            dbc.Col(html.Div(id="employment_blocks"), width=12)
        ])
    ])

def generate_employment_block(region):
    region_id = region["id"]
    region_label = region["label"]

    return dbc.Card([
        html.H4(region_label, style={"textAlign": "center", "color": "#007BFF", "marginBottom": "20px"}),

        html.Label("Employees", style={"marginTop": "10px", "fontWeight": "bold"}),
        html.Div([
            dcc.Slider(
                id=f"dip{region_id}",
                min=0,
                max=100,
                value=50,
                tooltip={"placement": "bottom"},
                updatemode="drag",
                marks={0: "0%", 50: "50%", 100: "100%"}
            )
        ], style={"marginBottom": "20px"}),
        
        dbc.Row([
            dbc.Col([
                html.Label("Permanent", style={"fontWeight": "bold"}),
                dcc.Input(id=f"ind{region_id}", type="number", value=1500,
                  debounce=True, style={"width": "100%"})
                ], width=4),
            dbc.Col([
                html.Label("Temporary", style={"fontWeight": "bold"}),
                dcc.Input(id=f"det{region_id}", type="number", value=1500,
                  debounce=True, style={"width": "100%"})
                ], width=4),
            dbc.Col([
                html.Label("Seasonal", style={"fontWeight": "bold"}),
                dcc.Input(id=f"sta{region_id}", type="number", value=1500,
                  debounce=True, style={"width": "100%"})
                ], width=4),
            ], style={"marginBottom": "20px"}),




        dbc.Row([
            dbc.Col(dbc.Card([
                html.H6("Average Salary", style={"textAlign": "center", "marginBottom": "5px"}),
                html.Div(id=f"stimedio{region_id}", style={"textAlign": "center"})
            ], body=True, color="primary"), width=6),

            dbc.Col(dbc.Card([
                html.H6("1/5 Portion Attachable", style={"textAlign": "center", "marginBottom": "5px"}),
                html.Div(id=f"impign{region_id}", style={"textAlign": "center"})
            ], body=True, color="primary"), width=6)
        ], style={"marginBottom": "20px"}),

        html.Label("Garnishment Exemption", style={"marginTop": "10px", "fontWeight": "bold"}),
        dcc.Input(id=f"quota{region_id}", type="number", value=700,
                  debounce=True, style={"marginBottom": "20px", "width": "100%"}),

        html.Label("Self-employed Worker", style={"fontWeight": "bold"}),
        html.Div([
            dcc.Slider(
                id=f"aut{region_id}",
                min=0,
                max=100,
                value=50,
                tooltip={"placement": "bottom"},
                updatemode="drag",
                marks={0: "0%", 50: "50%", 100: "100%"}
            )
        ], style={"marginBottom": "20px"}),

        dbc.Row([
            dbc.Col(dcc.Input(id=f"pro{region_id}", type="number", value=2500,
                              placeholder="Professional", debounce=True,
                              style={"width": "100%"}), width=6),
            dbc.Col(dcc.Input(id=f"imp{region_id}", type="number", value=2500,
                              placeholder="Entrepreneurial", debounce=True,
                              style={"width": "100%"}), width=6),
        ])
    ], body=True, style={
        "marginBottom": "30px",
        "padding": "20px",
        "boxShadow": "0 0 10px rgba(0,0,0,0.1)",
        "borderRadius": "10px",
        "backgroundColor": "#f9f9f9"
    })

def register_type_of_employment_callbacks(app):
    @app.callback(
        Output("employment_blocks", "children"),
        Input("region_store", "data")
    )
    def render_employment_blocks(region_list):
        if not region_list:
            return html.Div("⚠️ Nessuna regione disponibile. Aggiungi regioni nella tab Financial.")

        return dbc.Row([
            dbc.Col(generate_employment_block(region), width=4)
            for region in region_list
        ])

    for region in ["Regione1", "Regione2", "Regione3"]:
        app.callback(
            Output(f"stimedio{region}", "children"),
            Output(f"impign{region}", "children"),
            Input(f"ind{region}", "value"),
            Input(f"det{region}", "value"),
            Input(f"sta{region}", "value"),
            Input(f"quota{region}", "value")
        )(generate_salary_callback(region))

def generate_salary_callback(region_id):
    def callback(ind, det, sta, quota):
        avg = round((ind + det + sta) / 3, 2)
        attachable = round(max(avg - quota, 0) / 5, 2)
        return f"{avg} €", f"{attachable} €"
    return callback
