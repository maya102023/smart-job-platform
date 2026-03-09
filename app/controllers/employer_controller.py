from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash
from .. import db
from ..models.user import User
from ..models.company import Company
from ..models.recruiter import Recruiter

# Blueprint for employer, URL prefix /employer
employer_bp = Blueprint(
    "employer",
    __name__,
    template_folder="../templates",
    url_prefix="/employer"
)

@employer_bp.route("/signup", methods=["GET", "POST"])
def signup_employer():
    if request.method == "POST":
        full_name = request.form.get("full_name")
        email = request.form.get("email")
        phone_number = request.form.get("phone_number")
        position_title = request.form.get("position_title")
        password1 = request.form.get("password1")
        password2 = request.form.get("password2")


        # Password validation
        if password1 != password2:
            flash("Passwords do not match.", "error")
            return render_template("accounts/signup_employer.html")

        # Check if email already exists
        if User.query.filter_by(email=email).first():
            flash("Email already exists.", "error")
            return render_template("accounts/signup_employer.html")

        

        try:
            # Create user
            user = User(
                email=email,
                password_hash=generate_password_hash(password1),
                role="recruiter"
            )
            db.session.add(user)
            db.session.commit()  # to get user_id

            

            # Create recruiter profile
            recruiter = Recruiter(
                full_name=full_name,
                phone_number=phone_number,
                position_title=position_title,
                user_id=user.user_id,
            company_id=None  # link only if company exists company_id=company.company_id
            )
            db.session.add(recruiter)
            db.session.commit()

            flash("Employer account created successfully!", "success")
            return redirect(url_for("login"))

        except Exception as e:
            db.session.rollback()
            flash(f"Error creating account: {str(e)}", "error")
            return render_template("accounts/signup_employer.html")

    return render_template("accounts/signup_employer.html")