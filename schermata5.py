from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc

def phase2_layout():
    return html.Div([
        html.H2("📑 Phase 2 – Injunction Order", style={"textAlign": "center", "marginBottom": "30px", "color": "#0d6efd"}),

        dbc.Card([
            dbc.CardHeader("📊 Requested Supplementation (%)", style={"textAlign": "center", "fontSize": "20px"}),
            dbc.CardBody([
                dbc.Row([
                    dbc.Col([html.Label("No"), dcc.Slider(id="noint", min=0, max=100, value=25)], width=3),
                    dbc.Col([html.Label("Accounting"), dcc.Slider(id="intcont", min=0, max=100, value=25)], width=3),
                    dbc.Col([html.Label("Documentary"), dcc.Slider(id="intdoc", min=0, max=100, value=25)], width=3),
                    dbc.Col([html.Label("Acc. and Doc."), dcc.Slider(id="intcontdoc", min=0, max=100, value=25)], width=3)
                ])
            ])
        ], style={"marginBottom": "30px"}),

        dbc.Card([
            dbc.CardHeader("📨 Injunction Notification – Receipt Rate", style={"textAlign": "center", "fontSize": "20px"}),
            dbc.CardBody([
                dbc.Row([
                    dbc.Col([html.Label("Round 1"), dcc.Slider(id="DIround1", min=0, max=100, value=33)], width=4),
                    dbc.Col([html.Label("Round 2"), dcc.Slider(id="DIround2", min=0, max=100, value=33)], width=4),
                    dbc.Col([html.Label("Round 3"), dcc.Slider(id="DIround3", min=0, max=100, value=33)], width=4)
                ]),
                html.Br(),
                dbc.Row([
                    dbc.Col([
                        html.Label("% Discard at Round 3"),
                        dcc.Input(id="percscartoDIround3", type="number", value=0, min=0, max=100, step=0.1, style={"width": "100%"})
                    ], width=4),
                    dbc.Col(dbc.Card([
                        dbc.CardHeader("% Successful Notification After Discard", style={"textAlign": "center"}),
                        dbc.CardBody(html.Div(id="succround3DI", style={"textAlign": "center", "fontSize": "20px", "color": "#0d6efd"}))
                    ], color="light"), width=6)
                ])
            ])
        ], style={"marginBottom": "30px"}),

        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardHeader("📤 Submission of Injunction Documents", style={"textAlign": "center", "fontSize": "20px"}),
                dbc.CardBody([
                    html.Label("0 – 1100 €"), dcc.Slider(id="min1100", min=0, max=100, value=20),
                    html.Label("1100 – 5200 €"), dcc.Slider(id="min5200", min=0, max=100, value=40),
                    html.Label("5200 – 26000 €"), dcc.Slider(id="min26000", min=0, max=100, value=40),
                    html.Label("26000 € or more"), dcc.Slider(id="min52000", min=0, max=100, value=0)
                ])
            ]), width=4),

            dbc.Col(dbc.Card([
                dbc.CardHeader("📞 Outbound Calls After Injunction", style={"textAlign": "center", "fontSize": "20px"}),
                dbc.CardBody([
                    dbc.Row([
                        dbc.Col([html.Label("% Settlements"), dcc.Input(id="accordiDI", type="number", value=10, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("of which, % write-offs"), dcc.Input(id="stralciDI", type="number", value=20, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("% Discount"), dcc.Input(id="scontoDI", type="number", value=70, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("Number of Days"), dcc.Input(id="giorniDI", type="number", value=10, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("% Repayment Plan"), dcc.Input(id="pianiDI", type="number", value=80, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("% Discount (2nd view)"), dcc.Input(id="sconto2vDI", type="number", value=20, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("Number of Installments"), dcc.Input(id="rateDI", type="number", value=3, style={"width": "100%"})], width=6)
                    ])
                ])
            ]), width=4),

            dbc.Col(dbc.Card([
                dbc.CardHeader("💶 Source of Incoming Cash Flows", style={"textAlign": "center", "fontSize": "20px"}),
                dbc.CardBody([
                    html.Div("PHASE 1", style={"fontSize": "18px", "color": "#0d6efd", "textAlign": "center"}),
                    html.Ul([
                        html.Li("a) Welcome POSITIVE patrimonial clients"),
                        html.Li("b) Welcome NEGATIVE patrimonial clients")
                    ]),
                    html.Hr(),
                    html.Div("PHASE 2", style={"fontSize": "18px", "color": "#418AC9", "textAlign": "center"}),
                    html.Div("Injunction Order", style={"marginLeft": "20px"}),
                    html.Hr(),
                    html.Div("PHASE 3", style={"fontSize": "18px", "color": "#0d6efd", "textAlign": "center"}),
                    html.Div("Payment Order", style={"marginLeft": "20px"}),
                    html.Hr(),
                    html.Div("PHASE 4", style={"fontSize": "18px", "color": "#0d6efd", "textAlign": "center"}),
                    html.Div("Seizure", style={"marginLeft": "20px"})
                ])
            ]), width=4)
        ])
    ])

def register_phase2_callbacks(app):
    @app.callback(
        Output("succround3DI", "children"),
        Input("DIround3", "value"),
        Input("percscartoDIround3", "value")
    )
    def update_success_di(round3, discard):
        success = round(round3 * (1 - discard / 100), 2)
        return f"{success:.2f} %"
