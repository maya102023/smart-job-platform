# app/__init__.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.secret_key = "your_secret_key_here"

    # DB config
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Mayamikh123##@localhost/smart_job_db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Init DB and Migrate
    db.init_app(app)
    migrate.init_app(app, db)

    # Import models
    from .models.user import User
    from .models.job_seeker import JobSeeker
    from .models.company import Company
    from .models.recruiter import Recruiter

    # Register blueprints
    from .controllers.jobseeker_controller import jobseeker_bp
    app.register_blueprint(jobseeker_bp)

    from .controllers.employer_controller import employer_bp
    app.register_blueprint(employer_bp)  # now /employer/signup will work
    from .controllers.auth_controller import auth_bp
    app.register_blueprint(auth_bp)

    return app