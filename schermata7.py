from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc

def phase4_layout():
    return html.Div([
        html.H2("🔐 Phase 4 – Seizure", style={"textAlign": "center", "marginBottom": "30px", "color": "#0d6efd"}),

        dbc.Card([
            dbc.CardHeader("📋 Seizure Actions Overview", style={"textAlign": "center", "fontSize": "20px"}),
            dbc.CardBody([
                html.P("This section can include seizure-related metrics, legal actions, asset recovery rates, and timing of enforcement procedures.", style={"textAlign": "center", "fontSize": "16px", "color": "#6c757d"}),
                html.Br(),
                dbc.Row([
                    dbc.Col([
                        html.Label("Seizure Success Rate (%)"),
                        dcc.Slider(id="seizure_success", min=0, max=100, value=50, tooltip={"placement": "bottom"}, updatemode="drag")
                    ], width=4),
                    dbc.Col([
                        html.Label("Average Recovery Time (days)"),
                        dcc.Input(id="recovery_time", type="number", value=180, style={"width": "100%"})
                    ], width=4),
                    dbc.Col([
                        html.Label("Asset Value Recovered (€)"),
                        dcc.Input(id="asset_value", type="number", value=10000, style={"width": "100%"})
                    ], width=4)
                ])
            ])
        ], style={"marginBottom": "30px"}),

        dbc.Card([
            dbc.CardHeader("💶 Source of Incoming Cash Flows", style={"textAlign": "center", "fontSize": "20px"}),
            dbc.CardBody([
                html.Div("PHASE 1", style={"fontSize": "18px", "color": "#0d6efd", "textAlign": "center"}),
                html.Ul([
                    html.Li("a) Welcome POSITIVE patrimonial clients"),
                    html.Li("b) Welcome NEGATIVE patrimonial clients")
                ]),
                html.Hr(),
                html.Div("PHASE 2", style={"fontSize": "18px", "color": "#0d6efd", "textAlign": "center"}),
                html.Div("Injunction Order", style={"marginLeft": "20px"}),
                html.Hr(),
                html.Div("PHASE 3", style={"fontSize": "18px", "color": "#0d6efd", "textAlign": "center"}),
                html.Div("Payment Order", style={"marginLeft": "20px"}),
                html.Hr(),
                html.Div("PHASE 4", style={"fontSize": "18px", "color": "#418AC9", "textAlign": "center"}),
                html.Div("Seizure", style={"marginLeft": "20px"})
            ])
        ])
    ])

def register_phase4_callbacks(app):
    @app.callback(
        Output("asset_value", "value"),
        Input("seizure_success", "value"),
        Input("recovery_time", "value")
    )
    def simulate_asset_value(success, time):
        # Simulazione: più successo e meno tempo → più valore recuperato
        base = 10000
        modifier = (success / 100) * (365 / max(time, 1))
        return round(base * modifier, 2)