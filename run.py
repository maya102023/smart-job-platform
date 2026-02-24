# app/routes.py (or inside run.py if you keep it simple)
from flask import Flask, render_template, request, redirect, url_for, flash, session
from datetime import datetime

app = Flask(__name__, template_folder="app/templates")
app.secret_key = "your_secret_key_here"  # needed for session and flash messages

# Dummy users for demonstration (replace with your DB models later)
users = {
    "job_seeker": {"testuser": "password123"},
    "employer": {"employer1": "password456"}
}

@app.route("/")
def home():
    return render_template("base.html", current_year=datetime.now().year)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user_type = request.form.get("user_type")
        username = request.form.get("username_or_email")
        password = request.form.get("password")

        # Check if user exists
        if username in users.get(user_type, {}) and users[user_type][username] == password:
            session["username"] = username
            session["user_type"] = user_type
            flash("Logged in successfully!", "success")
            # Redirect based on type
            if user_type == "job_seeker":
                return redirect(url_for("home"))  # later change to job seeker dashboard
            else:
                return redirect(url_for("home"))  # later change to employer dashboard
        else:
            flash("Invalid username or password", "error")

    return render_template("accounts/login.html")
# ... your existing routes above ...
@app.route("/signup", methods=["GET", "POST"])
def signup():
    # For now just a placeholder page
    return "Signup page coming soon"

if __name__ == "__main__":
    app.run(debug=True)