from dash import html, dcc, Input, Output, State, ctx, ALL, MATCH
import dash_bootstrap_components as dbc
import dash

def region_store_default():
    return [
        {"id": "Regione1", "label": "Regione 1"},
        {"id": "Regione2", "label": "Regione 2"},
        {"id": "Regione3", "label": "Regione 3"}
    ]

def financial_layout():
    return html.Div([
        html.H2("Debitors / Financial Status", style={"textAlign": "center"}),

        dbc.Row([
            dbc.Col(dbc.Button("Add Region", id="add_region", color="success"), width="auto"),
            dbc.Col(dbc.Button("Remove Last Region", id="remove_region", color="danger"), width="auto")
        ], justify="start", style={"marginBottom": "20px"}),

        dcc.Store(id="region_store", data=region_store_default()),

        html.Div(id="region_blocks"),
        html.Div(id="validation_output", style={"marginTop": "20px", "fontWeight": "bold", "color": "crimson"})
    ])

def generate_region_block(region, total_regions):
    region_id = region["id"]
    region_label = region["label"]
    default_pop = round(100 / total_regions, 2)
    return dbc.Card([
        dbc.Input(id={"type": "rename_input", "index": region_id}, value=region_label),

        html.Label("Resident Population"),
        dcc.Slider(id={"type": "pop", "index": region_id}, min=0, max=100, value=default_pop, updatemode="drag"),

        html.Label("Employed Debtors"),
        dcc.Slider(id={"type": "employed", "index": region_id}, min=0, max=100, value=10),

        html.Label("Females"),
        dcc.Slider(id={"type": "female", "index": region_id}, min=0, max=100, value=50),

        html.Label("Age < 25"),
        dcc.Slider(id={"type": "age_group", "index": region_id, "subtype": "age25"}, min=0, max=100, value=33, updatemode="drag"),

        html.Label("Age 35–65"),
        dcc.Slider(id={"type": "age_group", "index": region_id, "subtype": "age35_65"}, min=0, max=100, value=33, updatemode="drag"),

        html.Label("Age > 65"),
        dcc.Slider(id={"type": "age_group", "index": region_id, "subtype": "age65"}, min=0, max=100, value=34, updatemode="drag"),

        html.Label("Single"),
        dcc.Slider(id={"type": "status_group", "index": region_id, "subtype": "single"}, min=0, max=100, value=33, updatemode="drag"),

        html.Label("Married"),
        dcc.Slider(id={"type": "status_group", "index": region_id, "subtype": "married"}, min=0, max=100, value=33, updatemode="drag"),

        html.Label("Separated"),
        dcc.Slider(id={"type": "status_group", "index": region_id, "subtype": "separated"}, min=0, max=100, value=34, updatemode="drag"),
    ], body=True, style={"marginBottom": "30px"})

def register_financial_callbacks(app):
    @app.callback(
        Output("region_blocks", "children"),
        Input("region_store", "data")
    )
    def render_regions(region_list):
        total = len(region_list)
        return dbc.Row([
            dbc.Col(generate_region_block(region, total), width=4)
            for region in region_list
        ])

    @app.callback(
        Output("region_store", "data"),
        Input("add_region", "n_clicks"),
        Input("remove_region", "n_clicks"),
        State("region_store", "data"),
        prevent_initial_call=True
    )
    def update_region_list(add_click, remove_click, current_list):
        triggered_id = ctx.triggered_id
        updated = current_list.copy()

        if triggered_id == "add_region":
            new_id = f"Regione{len(updated)+1}"
            updated.append({"id": new_id, "label": f"Regione {len(updated)+1}"})
        elif triggered_id == "remove_region" and updated:
            updated.pop()

        return updated

    @app.callback(
        Output("region_store", "data", allow_duplicate=True),
        Input({"type": "rename_input", "index": ALL}, "value"),
        State("region_store", "data"),
        prevent_initial_call=True
    )
    def rename_regions(new_labels, current_list):
        updated = []
        for i, region in enumerate(current_list):
            new_label = new_labels[i] if i < len(new_labels) else region["label"]
            updated.append({"id": region["id"], "label": new_label})
        return updated

    @app.callback(
        Output({"type": "pop", "index": ALL}, "value"),
        Input({"type": "pop", "index": ALL}, "value"),
        State("region_store", "data"),
        prevent_initial_call=True
    )
    def rebalance_population(values, region_store):
        triggered = ctx.triggered_id
        if not isinstance(triggered, dict) or triggered.get("type") != "pop":
            raise dash.exceptions.PreventUpdate

        changed_index = triggered["index"]
        region_ids = [r["id"] for r in region_store]
        changed_pos = region_ids.index(changed_index)

        new_values = values.copy()
        total_so_far = 0

        for i in range(len(region_ids)):
            if i < changed_pos:
                total_so_far += new_values[i]
            elif i == changed_pos:
                max_available = 100 - total_so_far
                new_values[i] = min(new_values[i], max_available)
                total_so_far += new_values[i]
            else:
                remaining = 100 - total_so_far
                count_remaining = len(region_ids) - i
                new_values[i] = round(remaining / count_remaining, 2)
                total_so_far += new_values[i]

        return new_values
