from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash
from app import db
from app.models.user import User
from app.models.job_seeker import JobSeeker

# Blueprint with URL prefix so route becomes /jobseeker/signup
jobseeker_bp = Blueprint(
    "jobseeker",
    __name__,
    template_folder="../templates",  # adjust if needed
    url_prefix="/jobseeker"
)

@jobseeker_bp.route("/signup", methods=["GET", "POST"])
def signup_job_seeker():
    if request.method == "POST":
        full_name = request.form.get("full_name")
        email = request.form.get("email")
        password = request.form.get("password")
        phone_number = request.form.get("phone_number")
        skills = request.form.get("skills")
        experience_years = request.form.get("experience_years")
        location = request.form.get("location")

        # Hash the password
        hashed_password = generate_password_hash(password)

        # Create User
        user = User(email=email, password_hash=hashed_password, role="job_seeker")
        db.session.add(user)
        db.session.commit()  # commit to get user_id

        # Create JobSeeker profile
        job_seeker = JobSeeker(
            full_name=full_name,
            phone_number=phone_number,
            skills=skills,
            experience_years=experience_years,
            location=location,
            user_id=user.user_id
        )
        db.session.add(job_seeker)
        db.session.commit()

        flash("Job seeker account created successfully!", "success")
        return redirect(url_for("jobseeker.signup_job_seeker"))

    return render_template("accounts/signup_jobseeker.html")
@jobseeker_bp.route("/login", methods=["GET", "POST"])
def login():
    # your login logic here
    return render_template("accounts/login.html")
@jobseeker_bp.route("/signup/choice", methods=["GET"])
def signup_choice():
    return render_template("accounts/signup_choice.html")