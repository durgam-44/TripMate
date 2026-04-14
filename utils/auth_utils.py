import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

DB = "data/users.db"


def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            email TEXT UNIQUE,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()


def register_user(username, email, password):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    hashed_pw = generate_password_hash(password)

    try:
        c.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, hashed_pw)
        )
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()


def authenticate_user(username_or_email, password):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute(
        "SELECT * FROM users WHERE username=? OR email=?",
        (username_or_email, username_or_email)
    )

    user = c.fetchone()
    conn.close()

    if user and check_password_hash(user[3], password):
        return user
    return None