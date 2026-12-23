from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3, os
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-secret-key")
DB_PATH = os.path.join(os.path.dirname(__file__), "webnova.db")
ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "ChangeMe123!")

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS inquiries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT,
                business TEXT,
                service TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("admin_login"))
        return fn(*args, **kwargs)
    return wrapper

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    business = request.form.get("business", "").strip()
    service = request.form.get("service", "").strip()
    message = request.form.get("message", "").strip()

    if not all([name, email, service, message]):
        flash("Please complete all required fields.", "error")
        return redirect(url_for("home") + "#contact")

    with db() as conn:
        conn.execute(
            "INSERT INTO inquiries (name,email,phone,business,service,message,created_at) VALUES (?,?,?,?,?,?,?)",
            (name, email, phone, business, service, message, datetime.now().strftime("%d %b %Y, %I:%M %p"))
        )
    flash("Thanks! Your project inquiry has been received. We will contact you soon.", "success")
    return redirect(url_for("home") + "#contact")

@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    if session.get("admin"):
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("dashboard"))
        flash("Incorrect username or password.", "error")
    return render_template("login.html")

@app.route("/admin/dashboard")
@login_required
def dashboard():
    with db() as conn:
        inquiries = conn.execute("SELECT * FROM inquiries ORDER BY id DESC").fetchall()
    return render_template("dashboard.html", inquiries=inquiries)

@app.route("/admin/logout")
def logout():
    session.clear()
    return redirect(url_for("admin_login"))

@app.route("/admin/delete/<int:inquiry_id>", methods=["POST"])
@login_required
def delete_inquiry(inquiry_id):
    with db() as conn:
        conn.execute("DELETE FROM inquiries WHERE id = ?", (inquiry_id,))
    flash("Inquiry deleted.", "success")
    return redirect(url_for("dashboard"))

init_db()

if __name__ == "__main__":
    app.run(debug=True)
