import json
import os
import markdown
from flask import Blueprint, render_template

attraction_bp = Blueprint('attractions', __name__)

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "attractions_augmented.json")


def load_attractions():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def load_markdown_file(relative_path):
    try:
        full_path = os.path.join(BASE_DIR, relative_path)

        with open(full_path, "r", encoding="utf-8") as f:
            return markdown.markdown(f.read())

    except:
        return "<p>No details available.</p>"


@attraction_bp.route('/attractions')
def attractions():
    data = load_attractions()
    return render_template("attractions.html", attractions=data)


@attraction_bp.route('/attractions/<slug>')
def attraction_detail(slug):
    data = load_attractions()

    place = next((x for x in data if x["slug"] == slug), None)

    if not place:
        return "Not Found", 404

    content_html = load_markdown_file(place.get("content_file"))

    return render_template(
        "attraction_detail.html",
        place=place,
        content=content_html
    )