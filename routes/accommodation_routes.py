from flask import Blueprint, render_template, request
import json

accommodation_bp = Blueprint('accommodation', __name__)

@accommodation_bp.route('/accommodation')
def accommodation():

    with open('data/accommodation/hotels.json') as f:
        hotels = json.load(f)

    # GET FILTER VALUES
    destination = request.args.get('destination', '').strip().lower()
    tier = request.args.get('tier', '').strip().lower()
    min_price = request.args.get('min_price', type=int)
    max_price = request.args.get('max_price', type=int)

    filtered = []

    for hotel in hotels:

        hotel_location = hotel['location'].lower()
        hotel_tier = hotel['tier'].lower()

        # ✅ FLEXIBLE MATCH (VERY IMPORTANT)
        if destination:
            if destination not in hotel_location:
                continue

        if tier:
            if tier != hotel_tier:
                continue

        if min_price is not None:
            if hotel['price'] < min_price:
                continue

        if max_price is not None:
            if hotel['price'] > max_price:
                continue

        filtered.append(hotel)

    return render_template(
        'accommodation.html',
        hotels=filtered
    )