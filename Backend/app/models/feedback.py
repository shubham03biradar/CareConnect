
from sqlalchemy import (
    Column, Integer, String, Text, TIMESTAMP,
    ForeignKey, CheckConstraint, UniqueConstraint, text
)
from app.database import Base


class Feedback(Base):
    __tablename__ = "feedback"

    feedback_id = Column(Integer, primary_key=True, autoincrement=True)

    request_id = Column(
        String(50),
        ForeignKey("assistance_requests.request_id"),
        nullable=False
    )

    submitted_by = Column(String(100), nullable=False)

    volunteer_id = Column(
        String(50),
        ForeignKey("users.user_id"),
        nullable=False
    )

    rating = Column(Integer, nullable=False)
    comments = Column(Text, nullable=True)

    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )

    __table_args__ = (
        CheckConstraint("rating BETWEEN 1 AND 5", name="chk_feedback_rating"),
        UniqueConstraint("request_id", name="uq_feedback_request"),
    )
