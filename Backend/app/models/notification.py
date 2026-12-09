
from sqlalchemy import (
    Column, Integer, String, Text, Boolean,
    TIMESTAMP, ForeignKey, text
)
from app.database import Base


class Notification(Base):
    __tablename__ = "notifications"

    notification_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    user_id = Column(
        String(50),
        ForeignKey("users.user_id"),
        nullable=False
    )

    title = Column(String(200), nullable=False)
    message = Column(Text, nullable=False)
    notification_type = Column(String(50), nullable=True)

    is_read = Column(
        Boolean,
        server_default=text("0")
    )

    related_request_id = Column(
        String(50),
        ForeignKey("assistance_requests.request_id"),
        nullable=True
    )

    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )
