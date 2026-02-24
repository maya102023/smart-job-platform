import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, Integer, Enum, ForeignKey
from .. import db

class Job(db.Model):
    """
    Job table:
    Stores jobs posted by companies and managed by recruiters
    """
    __tablename__ = 'jobs'

    # Primary key UUID
    job_id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    # Foreign keys
    company_id = Column(String(36), ForeignKey('companies.company_id'), nullable=False)
    recruiter_id = Column(String(36), ForeignKey('recruiters.recruiter_id'), nullable=False)

    # Job details
    title = Column(String(255), nullable=False)
    description = Column(Text)
    required_skills = Column(Text)  # text or JSON of skills
    experience_required = Column(Integer)  # in years
    salary_range = Column(String(50))
    location = Column(String(255))
    job_type = Column(Enum('remote', 'onsite', 'hybrid', name='job_type'))

    # Timestamps
    created_at = Column(db.DateTime, default=datetime.utcnow)
    updated_at = Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Job {self.title} ({self.location})>"