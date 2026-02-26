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
    return render_template("accounts/signup.html")
@app.route("/signup")
def signup_choice():
    return render_template("accounts/signup.html")
@app.route('/signup/job_seeker', methods=['GET', 'POST'])
def signup_job_seeker():
    if request.method == 'POST':
        # collect form data
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        password = request.form.get('password')
        phone_number = request.form.get('phone_number')
        skills = request.form.get('skills')
        experience_years = request.form.get('experience_years')
        location = request.form.get('location')
        # TODO: save to your database (users + job_seekers)
        flash("Job seeker account created successfully!", "success")
        return redirect(url_for('login'))  # redirect to login page

    return render_template('accounts/signup_jobseeker.html')

@app.route("/dashboard")
def dashboard_jobseeker():
    # Mock data for UI testing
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

    # Stats
    total_applications = len(applications)
    pending_applications = sum(1 for a in applications if a['status'] == 'pending')
    accepted_applications = sum(1 for a in applications if a['status'] == 'accepted')

    return render_template("dashboard/dashboard_jobseeker.html", applications=applications,
        total_applications=total_applications,
        pending_applications=pending_applications,
        accepted_applications=accepted_applications
    )
@app.route("/signup/employer", methods=["GET", "POST"])
def signup_employer():
    if request.method == 'POST':
        # collect form data
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        password = request.form.get('password1')  # assuming password1 is the main password field
        phone_number = request.form.get('phone_number')
        position_title = request.form.get('position_title')
        # TODO: save to your database (users + employers)
        flash("Employer account created successfully!", "success")
        return redirect(url_for('login'))  # redirect to login page

    return render_template('accounts/signup_employer.html')

@app.route("/dashboard/recruiter")
def dashboard_recruiter():
    return render_template("dashboard/dashboard_recruiter.html")
 
 

if __name__ == "__main__":
    app.run(debug=True)