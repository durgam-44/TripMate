def generate_itinerary(
    start: str,
    destination: str,
    transport: str,
    style: str,
    rooms: int | str = 1,
    people: int = 1,
    days: int = 2
):
    """
    Wrapper function for Flask UI.
    Converts user input → coordinates → cost estimation.
    """

    # convert rooms to int
    try:
        rooms = int(rooms)
    except:
        rooms = 1

    # resolve coordinates
    origin_coords = resolve_city_coords(start)
    dest_coords = resolve_city_coords(destination)

    if not origin_coords or not dest_coords:
        return {
            "error": "Invalid location. Please enter valid district names."
        }

    try:
        result = compute_trip_estimate(
            origin_coords=origin_coords,
            dest_coords=dest_coords,
            mode=transport,
            people=people,
            days=days,
            accommodation_tier=style,
            rooms=rooms,
            food_tier=style
        )

        return result

    except Exception as e:
        return {
            "error": str(e)
        }