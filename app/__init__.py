from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate  # for migrations

# Initialize SQLAlchemy (our ORM to handle DB tables)
db = SQLAlchemy()
migrate = Migrate()  # initialize migrate globally

def create_app():
    """
    Factory function to create and configure the Flask app.
    This allows multiple instances of the app if needed.
    """
    app = Flask(__name__)

    # -----------------------------
    # Database Configuration
    # -----------------------------
    # Replace 'username', 'password', 'smart_job_db' with your MySQL credentials
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:Mayamikh123##@localhost/smart_job_db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Initialize the database with this app
    db.init_app(app)

    # Set up Flask-Migrate
    migrate.init_app(app, db)

    # -----------------------------
    # Import all models so SQLAlchemy knows them
    # -----------------------------
    from .models.user import User
    from .models.job_seeker import JobSeeker
    from .models.recruiter import Recruiter
    from .models.company import Company
    from .models.job import Job
    from .models.application import Application
    from .models.notification import Notification
    from .models.ai_action import AIAction
    from .models.JobSeekerEducation import JobSeekerEducation
    from .models.JobSeekerExperience import JobSeekerExperience 
    from .models.JobSeekerSkills import JobSeekerSkill
    from .models.JobSeekerProjects import JobSeekerProject
    


    # -----------------------------
    # Controllers (optional, for later)
    # -----------------------------
    # from .controllers import main_controller
    # app.register_blueprint(main_controller.bp)

    return app