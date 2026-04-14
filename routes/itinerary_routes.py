from flask import Blueprint, render_template, request
from utils.itinerary_utils import generate_itinerary

itinerary_bp = Blueprint('itinerary', __name__)


@itinerary_bp.route('/itinerary', methods=['GET', 'POST'])
def itinerary():
    result = None

    if request.method == 'POST':
        try:
            result = generate_itinerary(
                start=request.form.get('start'),
                destination=request.form.get('destination'),
                transport=request.form.get('transport'),
                style=request.form.get('style'),
                rooms=request.form.get('rooms'),
                people=int(request.form.get("people", 1)),
                days=int(request.form.get("days", 1))
            )

        except Exception as e:
            # ALWAYS return dict (NOT string)
            result = {"error": str(e)}

    return render_template('itineraries.html', result=result)