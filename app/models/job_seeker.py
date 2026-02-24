import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, Text, ForeignKey
from .. import db

class JobSeeker(db.Model):
    """
    JobSeeker profile table:
    Stores additional info for users with role 'job_seeker'
    """
    __tablename__ = 'job_seekers'

    # Primary key UUID
    job_seeker_id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    # Foreign key to User table
    user_id = Column(String(36), ForeignKey('users.user_id'), nullable=False)

    # Profile info
    full_name = Column(String(255), nullable=False)
    phone_number = Column(String(20))
    cv_file_path = Column(String(255))  # path to uploaded CV
    skills = Column(Text)  # text or JSON string of skills
    experience_years = Column(Integer)
    location = Column(String(255))

    # Timestamps
    created_at = Column(db.DateTime, default=datetime.utcnow)
    updated_at = Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<JobSeeker {self.full_name}>"