from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc

def phase3_layout():
    return html.Div([
        html.H2("📄 Phase 3 – Payment Order", style={"textAlign": "center", "marginBottom": "30px", "color": "#0d6efd"}),

        dbc.Card([
            dbc.CardHeader("📨 Payment Order Notification – Receipt Percentage", style={"textAlign": "center", "fontSize": "20px"}),
            dbc.CardBody([
                dbc.Row([
                    dbc.Col([html.Label("Round 1"), dcc.Slider(id="Pround1", min=0, max=100, value=33)], width=4),
                    dbc.Col([html.Label("Round 2"), dcc.Slider(id="Pround2", min=0, max=100, value=33)], width=4),
                    dbc.Col([html.Label("Round 3"), dcc.Slider(id="Pround3", min=0, max=100, value=33)], width=4)
                ])
            ])
        ], style={"marginBottom": "30px"}),

        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardHeader("📞 Outbound Call After Payment Order", style={"textAlign": "center", "fontSize": "20px"}),
                dbc.CardBody([
                    dbc.Row([
                        dbc.Col([html.Label("% Settlements"), dcc.Input(id="accordipre", type="number", value=10, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("of which, % write-offs"), dcc.Input(id="stralcipre", type="number", value=20, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("% Discount"), dcc.Input(id="scontopre", type="number", value=70, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("Number of Days"), dcc.Input(id="giornipre", type="number", value=10, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("% Repayment Plans"), dcc.Input(id="pianipre", type="number", value=80, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("% Discount (2nd view)"), dcc.Input(id="sconto2vpre", type="number", value=20, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("Number of Installments"), dcc.Input(id="ratepre", type="number", value=3, style={"width": "100%"})], width=6)
                    ])
                ])
            ]), width=4),

            dbc.Col(dbc.Card([
                dbc.CardHeader("📆 Installment Follow-up", style={"textAlign": "center", "fontSize": "20px"}),
                dbc.CardBody([
                    dbc.Row([
                        dbc.Col([html.Label("First Installment Days"), dcc.Input(id="ggprimarata", type="number", value=60, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("Days from Second Installment"), dcc.Input(id="ggsecondarata", type="number", value=30, style={"width": "100%"})], width=6)
                    ]),
                    html.Hr(),
                    html.Label("% of Missed Installments"),
                    dbc.Row([
                        dbc.Col([html.Label("1st"), dcc.Input(id="primedisatt", type="number", value=5, style={"width": "100%"})], width=4),
                        dbc.Col([html.Label("2nd"), dcc.Input(id="secondedisatt", type="number", value=5, style={"width": "100%"})], width=4),
                        dbc.Col([html.Label("3rd"), dcc.Input(id="terzedisatt", type="number", value=5, style={"width": "100%"})], width=4)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("4th"), dcc.Input(id="quartedisatt", type="number", value=5, style={"width": "100%"})], width=4),
                        dbc.Col([html.Label("5th"), dcc.Input(id="quintedisatt", type="number", value=5, style={"width": "100%"})], width=4),
                        dbc.Col([html.Label("6th"), dcc.Input(id="sestedisatt", type="number", value=5, style={"width": "100%"})], width=4)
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
                    html.Div("PHASE 2", style={"fontSize": "18px", "color": "#0d6efd", "textAlign": "center"}),
                    html.Div("Injunction Order", style={"marginLeft": "20px"}),
                    html.Hr(),
                    html.Div("PHASE 3", style={"fontSize": "18px", "color": "#418AC9", "textAlign": "center"}),
                    html.Div("Payment Order", style={"marginLeft": "20px"}),
                    html.Hr(),
                    html.Div("PHASE 4", style={"fontSize": "18px", "color": "#0d6efd", "textAlign": "center"}),
                    html.Div("Seizure", style={"marginLeft": "20px"})
                ])
            ]), width=4)
        ])
    ])

def register_phase3_callbacks(app):
    @app.callback(
        Output("ratepre", "value"),
        Input("pianipre", "value")
    )
    def update_rate_from_plan(plan):
        # Esempio: se il piano è 0, rate = 0; altrimenti default 3
        return 0 if plan == 0 else 3

    @app.callback(
        Output("primedisatt", "value"),
        Output("secondedisatt", "value"),
        Output("terzedisatt", "value"),
        Output("quartedisatt", "value"),
        Output("quintedisatt", "value"),
        Output("sestedisatt", "value"),
        Input("ratepre", "value")
    )
    def reset_disattese(rate):
        # Se rate è 0, azzera tutte le disattese
        if rate == 0:
            return 0, 0, 0, 0, 0, 0
        return 5, 5, 5, 5, 5, 5  # default

    # Puoi aggiungere altri callback per simulazioni di flusso o calcolo GBV se necessario

