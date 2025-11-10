import dash
from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc

from schermata1 import basket_layout, register_basket_callbacks
from financial import financial_layout, register_financial_callbacks
from schermata3 import type_of_employment_layout, register_type_of_employment_callbacks
from schermata4 import phase1_layout, register_phase1_callbacks
from schermata5 import phase2_layout, register_phase2_callbacks
from schermata6 import phase3_layout, register_phase3_callbacks
from schermata7 import phase4_layout, register_phase4_callbacks
from schermata81 import dati_tecnici_fasi_layout, register_technical_costs_callbacks
from schermata82 import tempi_attrazione_layout, register_technical_times_callbacks





app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True
)
app.title = "Dashboard Debitori"
server = app.server

app.layout = dbc.Container([
    dcc.Location(id="url"),

    dbc.Row([
        dbc.Col([
            html.H2("Menu", style={"textAlign": "center"}),
            dbc.Nav([
                dbc.NavLink("Basket", href="/basket", active="exact"),
                dbc.NavLink("Financial", href="/", active="exact"),
                dbc.NavLink("Type of Employment", href="/type-of-employment", active="exact"),
                dbc.NavLink("Phase 1: Extrajudicial Phase", href="/phase1", active="exact"),
                dbc.NavLink("Phase 2: Injuction", href="/phase2", active="exact"),
                dbc.NavLink("Phase 3: Writ of Enforcement", href="/phase3", active="exact"),
                dbc.NavLink("Phase 4: Seizure", href="/phase4", active="exact"),
                dbc.NavItem(
                    dbc.NavLink("Technical Data", href="#", active="exact", id="technical-data-toggle")
                    ),
                dbc.Collapse([
                    dbc.NavLink("Technical Costs", href="/technical-costs", active="exact"),
                    dbc.NavLink("Technical Times", href="/technical-times", active="exact")
                    ], id="technical-data-collapse", navbar=True)
            ], vertical=True, pills=True)
        ], width=2, style={"backgroundColor": "#f8f9fa", "height": "100vh"}),

        dbc.Col(html.Div(id="page-content"), width=10)
    ])
], fluid=True)


@app.callback(
    Output("technical-data-collapse", "is_open"),
    Input("technical-data-toggle", "n_clicks"),
    prevent_initial_call=True
)
def toggle_technical_data(n):
    return True



@app.callback(
    Output("page-content", "children"),
    Input("url", "pathname")
)
def display_page(pathname):
    if pathname == "/basket":
        return basket_layout()
    elif pathname == "/type-of-employment":
        return type_of_employment_layout()
    elif pathname == "/phase1":
        return phase1_layout()
    elif pathname == "/phase2":
        return phase2_layout()
    elif pathname == "/phase3":
        return phase3_layout()
    elif pathname == "/phase4":
        return phase4_layout()
    if pathname == "/technical-costs":
        return dati_tecnici_fasi_layout()
    elif pathname == "/technical-times":
        return tempi_attrazione_layout()
    elif pathname == "/technical-data":
        return html.Div([
            html.H2("📁 Technical Data", style={"textAlign": "center", "marginBottom": "30px", "color": "#0d6efd"}),
            html.P("Select a sub-section from the menu: Technical Costs or Technical Times.", style={"textAlign": "center"})
        ])
    else:
        return financial_layout()



register_basket_callbacks(app)
register_financial_callbacks(app)
register_type_of_employment_callbacks(app)
register_phase1_callbacks(app)
register_phase2_callbacks(app)
register_phase3_callbacks(app)
register_phase4_callbacks(app)
register_technical_costs_callbacks(app)
register_technical_times_callbacks(app)




if __name__ == "__main__":
    app.run(debug=True)
