from flask import Blueprint, render_template, request, redirect, session, flash
from utils.auth_utils import register_user, authenticate_user, init_db

auth_bp = Blueprint('auth', __name__)

init_db()


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form['username']
        password = request.form['password']

        auth_user = authenticate_user(user, password)

        if auth_user:
            session['user'] = auth_user[1]  # username
            return redirect('/overview')
        else:
            flash("Invalid credentials")

    return render_template('login.html')


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if not username or not email or not password:
            flash("All fields required")
            return redirect('/login')

        success = register_user(username, email, password)

        if success:
            flash("Account created! Please login.")
        else:
            flash("Username or email already exists")

        return redirect('/login')

    return redirect('/login')


@auth_bp.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')