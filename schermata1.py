from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc
import plotly.graph_objs as go
import numpy as np

def basket_layout():
    # Dati per il grafico S-shaped
    x = np.linspace(0, 24, 100)
    y = 20000 / (1 + np.exp(-0.3 * (x - 12))) - 10000
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=y, mode='lines', name='Valore'))
    fig.update_layout(
        title="📈 Andamento Valore nel Tempo",
        xaxis_title="Tempo (mesi)",
        yaxis_title="Valore (€)",
        plot_bgcolor="#f8f9fa",
        paper_bgcolor="#f8f9fa"
    )

    return html.Div([
        html.H2("🧺 Basket Overview", style={"textAlign": "center", "marginBottom": "30px", "color": "#0d6efd"}),

        #dcc.Graph(figure=fig, style={"marginBottom": "40px"}),
        dcc.Graph(figure=fig, style={"height": "300px", "marginBottom": "40px"}),

        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardHeader("📊 Portfolio Inputs", style={"fontSize": "20px", "textAlign": "center"}),
                dbc.CardBody([
                    dbc.Row([
                        dbc.Col([
                            html.Label("Gross Book Value (GBV)", style={"fontWeight": "bold"}),
                            dcc.Input(id="ImportoGBV", type="number", value=40000000, style={"width": "100%"})
                        ], width=6),
                        dbc.Col([
                            html.Label("Number of Debit Positions", style={"fontWeight": "bold"}),
                            dcc.Input(id="NPosizioni", type="number", value=1000, style={"width": "100%"})
                        ], width=6)
                    ], style={"marginBottom": "20px"}),

                    dbc.Row([
                        dbc.Col([
                            html.Label("% Price", style={"fontWeight": "bold"}),
                            dcc.Input(id="Prezzoperc", type="number", value=1.55, min=0, max=100, step=0.05, style={"width": "100%"})
                        ], width=6),
                        dbc.Col([
                            html.Label("% Statute of Limitations", style={"fontWeight": "bold"}),
                            dcc.Input(id="Prescrizione", type="number", value=0, min=0, max=100, step=0.1, style={"width": "100%"})
                        ], width=6)
                    ], style={"marginBottom": "20px"}),

                    html.Label("Acquisition Date", style={"fontWeight": "bold"}),
                    dcc.DatePickerSingle(id="Dataacq", date="2025-01-01", style={"width": "100%"})
                ])
            ], style={"marginBottom": "30px"}), width=12)
        ]),

        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardHeader("💰 Actual Purchase Price", style={"fontSize": "20px", "textAlign": "center"}),
                dbc.CardBody(html.Div(id="Prezzoacq", style={"fontSize": "28px", "textAlign": "center", "color": "#0d6efd"}))
            ], color="light"), width=6),

            dbc.Col(dbc.Card([
                dbc.CardHeader("🎟️ Average Credit Ticket", style={"fontSize": "20px", "textAlign": "center"}),
                dbc.CardBody(html.Div(id="Tickmedio", style={"fontSize": "28px", "textAlign": "center", "color": "#0d6efd"}))
            ], color="light"), width=6)
        ])
    ])

def register_basket_callbacks(app):
    @app.callback(
        Output("Prezzoacq", "children"),
        Output("Tickmedio", "children"),
        Input("ImportoGBV", "value"),
        Input("NPosizioni", "value"),
        Input("Prezzoperc", "value")
    )
    def update_outputs(gbv, npos, price_perc):
        prezzo_acq = round(gbv * (price_perc / 100), 2) if gbv and price_perc else 0
        tick_medio = round(gbv / npos, 2) if gbv and npos else 0
        return f"{prezzo_acq:,.2f} €", f"{tick_medio:,.2f} €"
