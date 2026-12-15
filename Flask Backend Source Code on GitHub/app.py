from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy
from functools import wraps
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db = SQLAlchemy(app)


# User database model
def login_required(route_function):
    @wraps(route_function)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to access this page.")
            return redirect(url_for("login"))

        return route_function(*args, **kwargs)

    return wrapper
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(100), nullable=False
    )

    email = db.Column(
        db.String(120), unique=True, nullable=False
    )

    password = db.Column(
        db.String(255), nullable=False
    )


@app.route("/")
def home():
    return render_template("index.html")
    @app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
email = request.form.get("email", "").strip().lower()
password = request.form.get("password", "")

if not name or not email or not password:
    flash("Please fill in all fields.")
    return redirect(url_for("register"))

if len(password) < 8:
    flash("Password must be at least 8 characters long.")
    return redirect(url_for("register"))

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered.")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)

        new_user = User(
            name=name,
            email=email,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! Please log in.")
        return redirect(url_for("login"))

    return render_template("register.html")
    @app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
       email = request.form.get("email", "").strip().lower()
password = request.form.get("password", "")

if not email or not password:
    flash("Please enter both email and password.")
    return redirect(url_for("login"))

        user = User.query.filter_by(email=email).first()

       if user and check_password_hash(user.password, password):
    session["user_id"] = user.id
    session["user_name"] = user.name

    flash("Login successful!")
    return redirect(url_for("home"))

        flash("Invalid email or password.")
        return redirect(url_for("login"))

    return render_template("login.html")
@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("home"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
