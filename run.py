from flask import Flask, render_template, request, redirect, url_for, flash, session
from datetime import datetime

# --- CREATE FLASK APP INSTANCE ---
app = Flask(__name__, template_folder="app/templates")
app.secret_key = "your_secret_key_here"  # needed for session and flash messages

# --- Dummy users for demonstration ---
users = {
    "job_seeker": {"testuser": "password123"},
    "employer": {"employer1": "password456"}
}

# --- HOME ROUTE ---
@app.route("/")
def home():
    return render_template("base.html", current_year=datetime.now().year)

# --- LOGIN ROUTE ---

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user_type = request.form.get("user_type")
        username = request.form.get("username_or_email")
        password = request.form.get("password")

        if username in users.get(user_type, {}) and users[user_type][username] == password:
            session["username"] = username
            session["user_type"] = user_type
            flash("Logged in successfully!", "success")
            return redirect(url_for("home"))
        else:
            flash("Invalid username or password", "error")

    return render_template("accounts/login.html")

# --- SIGNUP ROUTES ---
@app.route("/signup", methods=["GET", "POST"])
def signup():
    return render_template("accounts/signup.html")

@app.route("/signup")
def signup_choice():
    return render_template("accounts/signup.html")

# --- REGISTER BLUEPRINTS ---
from app.controllers.jobseeker_controller import jobseeker_bp
app.register_blueprint(jobseeker_bp)  # /jobseeker/signup

from app.controllers.employer_controller import employer_bp
app.register_blueprint(employer_bp)  # /employer/signup
from app.controllers.auth_controller import auth_bp
app.register_blueprint(auth_bp)
# --- DASHBOARDS ---
@app.route("/dashboard")
def dashboard_jobseeker():
    applications = [
        {
            "application_id": "1",
            "status": "pending",
            "applied_at": "2026-02-20 10:00",
            "job": {
                "job_id": "101",
                "title": "Frontend Developer",
                "location": "Beirut, Lebanon",
                "salary_range": "$1000-$1500",
                "job_type": "remote",
                "employer": {"company_name": "Tech Corp"}
            }
        },
        {
            "application_id": "2",
            "status": "accepted",
            "applied_at": "2026-02-15 14:30",
            "job": {
                "job_id": "102",
                "title": "Backend Developer",
                "location": "Tripoli, Lebanon",
                "salary_range": "$1200-$1700",
                "job_type": "onsite",
                "employer": {"company_name": "Soft Solutions"}
            }
        },
        {
            "application_id": "3",
            "status": "rejected",
            "applied_at": "2026-02-10 09:00",
            "job": {
                "job_id": "103",
                "title": "Fullstack Engineer",
                "location": "Sidon, Lebanon",
                "salary_range": "$1300-$1800",
                "job_type": "hybrid",
                "employer": {"company_name": "WebWorks"}
            }
        },
    ]

    total_applications = len(applications)
    pending_applications = sum(1 for a in applications if a['status'] == 'pending')
    accepted_applications = sum(1 for a in applications if a['status'] == 'accepted')

    return render_template(
        "dashboard/dashboard_jobseeker.html",
        applications=applications,
        total_applications=total_applications,
        pending_applications=pending_applications,
        accepted_applications=accepted_applications
    )

@app.route("/dashboard/recruiter")
def dashboard_recruiter():
    return render_template("dashboard/dashboard_recruiter.html")


from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)