from flask import Flask
from routes.overview_routes import overview_bp
from routes.attraction_routes import attraction_bp
from routes.itinerary_routes import itinerary_bp
from routes.accommodation_routes import accommodation_bp
from routes.nearby_routes import nearby_bp
from routes.transport_routes import transport_bp
from routes.auth_routes import auth_bp
app = Flask(__name__)

# Register all routes
app.secret_key = "super_secret_key_123"
app.register_blueprint(auth_bp)
app.register_blueprint(overview_bp)
app.register_blueprint(attraction_bp)
app.register_blueprint(itinerary_bp)
app.register_blueprint(accommodation_bp)
app.register_blueprint(nearby_bp)
app.register_blueprint(transport_bp)

if __name__ == "__main__":
    app.run(debug=True)