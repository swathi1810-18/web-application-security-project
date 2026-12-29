from flask import Flask, render_template, request, redirect, url_for, session 
from flask_wtf.csrf import CSRFProtect
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.serving import WSGIRequestHandler

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY","local-development-key-change-before-publishing")
csrf = CSRFProtect(app)
# Session security settings
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_SECURE'] = False

DATABASE = "users.db"


# Security headers
@app.after_request
def add_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Content-Security-Policy'] = (
        "default-src 'self'; "
        "form-action 'self'; "
        "object-src 'none'; "
        "frame-ancestors 'none'; "
        "base-uri 'self'"
    )
    return response


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')

        if not username or not email or not password:
            return "All fields are required."

        if len(password) < 8:
            return "Password must contain at least 8 characters."

        hashed_password = generate_password_hash(password)
        conn = get_db_connection()

        try:
            conn.execute(
                "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                (username, email, hashed_password)
            )
            conn.commit()
            return "Registration successful!"

        except sqlite3.IntegrityError:
            return "Username or email already exists."

        finally:
            conn.close()

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        conn = get_db_connection()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()
        conn.close()

        if user and check_password_hash(user['password'], password):
            session['username'] = user['username']
            return "Login successful!"

        return "Invalid username or password."

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('home'))


@app.route('/search', methods=['GET', 'POST'])
def search():
    results = []
    keyword = ''

    if request.method == 'POST':
        keyword = request.form.get('keyword', '').strip()

        conn = get_db_connection()
        results = conn.execute(
            "SELECT * FROM posts WHERE content LIKE ?",
            ('%' + keyword + '%',)
        ).fetchall()
        conn.close()

    return render_template(
        'search.html',
        results=results,
        keyword=keyword
    )


@app.route('/comments', methods=['GET', 'POST'])
def comments():
    if 'username' not in session:
        return redirect(url_for('login'))

    conn = get_db_connection()

    if request.method == 'POST':
        content = request.form.get('content', '').strip()

        if content:
            conn.execute(
                "INSERT INTO comments (username, content) VALUES (?, ?)",
                (session['username'], content)
            )
            conn.commit()

    all_comments = conn.execute(
        "SELECT * FROM comments ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template(
        'comments.html',
        comments=all_comments
    )


if __name__ == '__main__':
    create_table()

    # Hide Werkzeug server version in HTTP responses
    class CustomRequestHandler(WSGIRequestHandler):
        def version_string(self):
            return ""

    app.run(
        debug=True,
        request_handler=CustomRequestHandler
    )
