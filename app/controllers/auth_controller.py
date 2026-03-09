from flask import Blueprint, render_template

# Blueprint for auth/signup pages
auth_bp = Blueprint("auth", __name__, template_folder="../templates", url_prefix="")

# Route for the signup choice page
@auth_bp.route("/signup")
def signup_choice():
    return render_template("accounts/signup.html")