from flask import Blueprint, render_template, redirect, url_for

overview_bp = Blueprint('overview', __name__)

@overview_bp.route('/')
def home():
    return redirect(url_for('auth.login'))

@overview_bp.route('/overview')
def overview():
    return render_template('overview.html')