import uuid
from datetime import datetime
from sqlalchemy import Column, String, Float, Enum, ForeignKey
from .. import db

class Application(db.Model):
    """
    Application table:
    Stores applications submitted by JobSeekers to Jobs
    """
    __tablename__ = 'applications'

    # Primary key UUID
    application_id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    # Foreign keys
    job_id = Column(String(36), ForeignKey('jobs.job_id'), nullable=False)
    job_seeker_id = Column(String(36), ForeignKey('job_seekers.job_seeker_id'), nullable=False)

    # Application details
    status = Column(Enum('pending', 'accepted', 'rejected', name='application_status'), default='pending')
    match_score = Column(Float)  # AI-calculated match score
    cv_file_path = Column(String(255))  # optional if sending a different CV

    # Timestamps
    applied_at = Column(db.DateTime, default=datetime.utcnow)
    updated_at = Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Application {self.application_id} - {self.status}>"