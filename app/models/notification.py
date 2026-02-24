import uuid
from datetime import datetime
from sqlalchemy import Column, String, Boolean, ForeignKey
from .. import db

class Notification(db.Model):
    """
    Notification table:
    Stores notifications sent to JobSeekers for jobs or AI suggestions
    """
    __tablename__ = 'notifications'

    # Primary key UUID
    notification_id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))

    # Foreign keys
    job_seeker_id = Column(String(36), ForeignKey('job_seekers.job_seeker_id'), nullable=False)
    job_id = Column(String(36), ForeignKey('jobs.job_id'), nullable=True)  # optional, for job-related notifications

    # Notification content
    message = Column(String(255), nullable=False)
    is_read = Column(Boolean, default=False)

    # Timestamps
    created_at = Column(db.DateTime, default=datetime.utcnow)
    updated_at = Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Notification {self.notification_id} - Read: {self.is_read}>"