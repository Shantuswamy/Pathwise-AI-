import os
import sqlite3
import hashlib
import json
import secrets
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, abort
from engine.career_engine import generate_report, FIELD_SKILLS, EDU_LEVELS, FIELD_DEGREES
from engine.mentor import mentor_reply

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if os.environ.get("VERCEL") or os.path.exists("/var/task"):
    DB_PATH = "/tmp/users.db"
else:
    DB_PATH = os.path.join(BASE_DIR, "data", "users.db")

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", secrets.token_hex(32))

_db_initialized = False


def get_db():
    global _db_initialized
    os.makedirs(os.path.dirname(os.path.abspath(DB_PATH)), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    if not _db_initialized or not os.path.exists(DB_PATH):
        _db_initialized = True
        _create_tables(conn)
    return conn


def _create_tables(conn):
    conn.execute(
        """CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            is_pro INTEGER NOT NULL DEFAULT 0
        )"""
    )
    cols = [r[1] for r in conn.execute("PRAGMA table_info(users)")]
    if "is_pro" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN is_pro INTEGER NOT NULL DEFAULT 0")
    conn.execute(
        """CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            report_json TEXT NOT NULL
        )"""
    )
    conn.commit()


def init_db():
    conn = get_db()
    _create_tables(conn)
    conn.close()


init_db()


def hash_password(password):
    salt = secrets.token_hex(16)
    return salt + "$" + hashlib.sha256((salt + password).encode()).hexdigest()


def verify_password(password, stored):
    salt, digest = stored.split("$")
    return hashlib.sha256((salt + password).encode()).hexdigest() == digest


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "error")
            return redirect(url_for("index"))
        return view(*args, **kwargs)
    return wrapped


def pro_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "error")
            return redirect(url_for("index"))
        if not session.get("is_pro"):
            flash("The PRO Studio is for PRO members only. Unlock it below.", "error")
            return redirect(url_for("about"))
        return view(*args, **kwargs)
    return wrapped


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        conn.close()
        if user and verify_password(password, user["password_hash"]):
            session["user_id"] = user["id"]
            session["name"] = user["name"]
            session["is_pro"] = bool(user["is_pro"])
            flash(f"Welcome back, {user['name']}!", "success")
            return redirect(url_for("about"))
        flash("Invalid email or password.", "error")
    return render_template("login.html", auth_page=True)


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")

        if not name or not email or not password:
            flash("All fields are required.", "error")
        elif password != confirm:
            flash("Passwords do not match.", "error")
        elif len(password) < 6:
            flash("Password must be at least 6 characters.", "error")
        else:
            conn = get_db()
            try:
                conn.execute(
                    "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
                    (name, email, hash_password(password)),
                )
                conn.commit()
                user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
                conn.close()
                session["user_id"] = user["id"]
                session["name"] = user["name"]
                session["is_pro"] = False
                flash("Account created. Welcome!", "success")
                return redirect(url_for("about"))
            except sqlite3.IntegrityError:
                conn.close()
                flash("An account with this email already exists.", "error")
    return render_template("login.html", signup_active=True, auth_page=True)


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("index"))


@app.route("/about")
@login_required
def about():
    return render_template("about.html", name=session.get("name"))


@app.route("/assessment", methods=["GET", "POST"])
@login_required
def assessment():
    if request.method == "POST":
        profile = {
            "age": request.form.get("age"),
            "edu_level": request.form.get("edu_level"),
            "field": request.form.get("field"),
            "interests": request.form.get("interests"),
            "goal": request.form.get("goal"),
            "annual_budget": request.form.get("annual_budget"),
            "hours_per_day": request.form.get("hours_per_day"),
            "skills": request.form.getlist("skills"),
        }
        report = generate_report(profile)
        if report.get("field") == "unclear":
            flash("We could not detect a clear career goal from your answers. Please enter a specific goal (e.g. Doctor, Lawyer, Pilot, IAS Officer, CA, Teacher, Fashion Designer, Psychologist) or pick a field manually.", "error")
            if request.headers.get("X-Requested-With") == "fetch":
                return jsonify(redirect=url_for("assessment"))
            return redirect(url_for("assessment"))
        conn = get_db()
        cur = conn.execute(
            "INSERT INTO reports (user_id, report_json) VALUES (?, ?)",
            (session["user_id"], json.dumps(report)),
        )
        report_id = cur.lastrowid
        conn.commit()
        conn.close()
        if request.headers.get("X-Requested-With") == "fetch":
            return jsonify(redirect=url_for("result", report_id=report_id))
        return render_template("result.html", report=report, name=session.get("name"))
    return render_template(
        "assessment.html",
        name=session.get("name"),
        skill_options=FIELD_SKILLS,
        unique_skills=sorted({s for skills in FIELD_SKILLS.values() for s in skills}),
        edu_levels=EDU_LEVELS,
        field_degrees=FIELD_DEGREES,
    )


@app.route("/result/<int:report_id>")
@login_required
def result(report_id):
    conn = get_db()
    row = conn.execute(
        "SELECT report_json FROM reports WHERE id = ? AND user_id = ?",
        (report_id, session["user_id"]),
    ).fetchone()
    conn.close()
    if not row:
        abort(404)
    return render_template(
        "result.html",
        report=json.loads(row["report_json"]),
        name=session.get("name"),
    )


@app.route("/upgrade", methods=["POST"])
@login_required
def upgrade():
    conn = get_db()
    conn.execute("UPDATE users SET is_pro = 1 WHERE id = ?", (session["user_id"],))
    conn.commit()
    conn.close()
    session["is_pro"] = True
    flash("You are now a PRO member. Welcome to the Studio.", "success")
    return redirect(url_for("pro"))


@app.route("/pro")
@login_required
@pro_required
def pro():
    return render_template("pro.html", name=session.get("name"))


@app.route("/pro/chat", methods=["POST"])
@login_required
@pro_required
def pro_chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify(reply="Say something — I'm listening."), 400
    return jsonify(reply=mentor_reply(message))


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
