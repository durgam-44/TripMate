from flask import Blueprint, render_template, request
import json
import os

transport_bp = Blueprint('transport', __name__)

DATA_PATH = os.path.join('data', 'transportation.json')


@transport_bp.route('/transport')
def transport():

    # Load JSON safely
    try:
        with open(DATA_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        return f"Error loading transport data: {e}"

    # ✅ Get all routes
    routes = list(data.keys())

    # ✅ Get selected route from dropdown
    selected_route = request.args.get('route')

    # Default route
    if not selected_route or selected_route not in routes:
        selected_route = routes[0]

    # ✅ Get transports for selected route
    raw_transports = data.get(selected_route, [])

    # ✅ Format data for UI (IMPORTANT)
    transports = []

    for item in raw_transports:
        transport = {
            "type": item.get("type", "Unknown"),
            "time": item.get("time", "N/A"),
            "fare": item.get("fare", "N/A"),
            "ac_fare": item.get("ac_fare"),
            "non_ac_fare": item.get("non_ac_fare"),
            "best_for": item.get("best_for", []),
            "operators": ", ".join(item.get("operators", [])) if isinstance(item.get("operators"), list) else item.get("operators", ""),
            "departure": item.get("departure", "N/A"),
            "arrival": item.get("arrival", "N/A"),
            "notes": item.get("notes", ""),
            "recommended": item.get("recommended", False)
        }

        transports.append(transport)

    # ✅ Send clean data to template
    return render_template(
        'transportation.html',
        routes=routes,
        selected_route=selected_route,
        transports=transports
    )