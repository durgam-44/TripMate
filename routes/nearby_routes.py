from flask import Blueprint, render_template
import json

nearby_bp = Blueprint('nearby', __name__)

@nearby_bp.route('/nearby')
def nearby():
    with open('data/nearby_trips.json') as f:
        trips = json.load(f)

    return render_template('nearby_trips.html', trips=trips)