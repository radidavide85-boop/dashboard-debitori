from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc

def phase1_layout():
    return html.Div([
        html.H2("📬 Phase 1 – Notification & Welcome", style={"textAlign": "center", "marginBottom": "30px", "color": "#0d6efd"}),

        dbc.Card([
            dbc.CardHeader("📨 Registered Letter Notification – Reception Rate", style={"textAlign": "center", "fontSize": "20px"}),
            dbc.CardBody([
                dbc.Row([
                    dbc.Col([
                        html.Label("Round 1"),
                        dcc.Slider(id="RAround1", min=0, max=100, value=33,
                                   tooltip={"placement": "bottom"}, updatemode="drag")
                    ], width=4),
                    dbc.Col([
                        html.Label("Round 2"),
                        dcc.Slider(id="RAround2", min=0, max=100, value=33,
                                   tooltip={"placement": "bottom"}, updatemode="drag")
                    ], width=4),
                    dbc.Col([
                        html.Label("Round 3"),
                        dcc.Slider(id="RAround3", min=0, max=100, value=33,
                                   tooltip={"placement": "bottom"}, updatemode="drag")
                    ], width=4)
                ], style={"marginBottom": "20px"}),

                dbc.Row([
                    dbc.Col([
                        html.Label("% Discard at Round 3"),
                        dcc.Input(id="percscartoRAround3", type="number", value=0, min=0, max=100, step=0.1,
                                  style={"width": "100%"})
                    ], width=4),
                    dbc.Col(dbc.Card([
                        dbc.CardHeader("% Successful Notification After Discard", style={"textAlign": "center"}),
                        dbc.CardBody(html.Div(id="succround3", style={"textAlign": "center", "fontSize": "20px", "color": "#0d6efd"}))
                    ], color="light"), width=6)
                ])
            ])
        ], style={"marginBottom": "30px"}),

        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardHeader("🟢 Welcome – POSITIVE Patrimonial Clients", style={"textAlign": "center", "fontSize": "18px"}),
                dbc.CardBody([
                    dbc.Card([
                        dbc.CardHeader("Starting value GBV", style={"textAlign": "center"}),
                        dbc.CardBody(html.Div(id="GBVpos", style={"textAlign": "center", "fontSize": "18px", "color": "#0d6efd"}))
                    ], color="light", style={"marginBottom": "20px"}),

                    dbc.Row([
                        dbc.Col([html.Label("% Settlements"), dcc.Input(id="accordipos", type="number", value=10, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("of which, % write-offs"), dcc.Input(id="stralcipos", type="number", value=20, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("% Discount"), dcc.Input(id="scontopos", type="number", value=70, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("Number of Days"), dcc.Input(id="giornipos", type="number", value=10, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("% Repayment Plan"), dcc.Input(id="pianipos", type="number", value=80, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("% Discount (2nd view)"), dcc.Input(id="sconto2vpos", type="number", value=30, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("Number of Installments"), dcc.Input(id="ratepos", type="number", value=3, style={"width": "100%"})], width=6)
                    ])
                ])
            ]), width=6),

            dbc.Col(dbc.Card([
                dbc.CardHeader("🔴 Welcome – NEGATIVE Patrimonial Clients", style={"textAlign": "center", "fontSize": "18px"}),
                dbc.CardBody([
                    dbc.Card([
                        dbc.CardHeader("Starting value GBV", style={"textAlign": "center"}),
                        dbc.CardBody(html.Div(id="GBVneg", style={"textAlign": "center", "fontSize": "18px", "color": "#0d6efd"}))
                    ], color="light", style={"marginBottom": "20px"}),

                    dbc.Row([
                        dbc.Col([html.Label("% Settlements"), dcc.Input(id="accordineg", type="number", value=10, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("of which, % write-offs"), dcc.Input(id="stralcineg", type="number", value=100, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("% Discount"), dcc.Input(id="scontoneg", type="number", value=90, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("Number of Days"), dcc.Input(id="giornineg", type="number", value=10, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("% Repayment Plan"), dcc.Input(id="pianineg", type="number", value=0, style={"width": "100%"})], width=6),
                        dbc.Col([html.Label("% Discount (2nd view)"), dcc.Input(id="sconto2vneg", type="number", value=0, style={"width": "100%"})], width=6)
                    ]),
                    dbc.Row([
                        dbc.Col([html.Label("Number of Installments"), dcc.Input(id="rateneg", type="number", value=0, style={"width": "100%"})], width=6)
                    ])
                ])
            ]), width=6)
        ], style={"marginBottom": "40px"}),

        dbc.Card([
            dbc.CardHeader("💶 Source of Incoming Cash Flows", style={"textAlign": "center", "fontSize": "20px"}),
            dbc.CardBody([
                html.Div("PHASE 1", style={"fontSize": "18px", "color": "#418AC9", "textAlign": "center"}),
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
                html.Div("PHASE 4", style={"fontSize": "18px", "color": "#0d6efd", "textAlign": "center"}),
                html.Div("Seizure", style={"marginLeft": "20px"})
            ])
        ])
    ])



def register_phase1_callbacks(app):
    @app.callback(
        Output("succround3", "children"),
        Input("RAround3", "value"),
        Input("percscartoRAround3", "value")
    )
    def update_success_round3(round3, discard):
        success = round(round3 * (1 - discard / 100), 2)
        return f"{success:.2f} %"

    @app.callback(
        Output("GBVpos", "children"),
        Input("accordipos", "value"),
        Input("stralcipos", "value"),
        Input("scontopos", "value")
    )
    def update_gbv_pos(acc, stralci, sconto):
        gbv = round((acc * (1 - stralci / 100)) * (1 - sconto / 100) * 1000, 2)
        return f"{gbv:,.2f} €"

    @app.callback(
        Output("GBVneg", "children"),
        Input("accordineg", "value"),
        Input("stralcineg", "value"),
        Input("scontoneg", "value")
    )
    def update_gbv_neg(acc, stralci, sconto):
        gbv = round((acc * (1 - stralci / 100)) * (1 - sconto / 100) * 1000, 2)
        return f"{gbv:,.2f} €"
