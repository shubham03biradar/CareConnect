
from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, ForeignKey, text
from app.database import Base


class RequestTimeline(Base):
    __tablename__ = "request_timeline"

    timeline_id = Column(Integer, primary_key=True, autoincrement=True)

    request_id = Column(
        String(50),
        ForeignKey("assistance_requests.request_id"),
        nullable=False
    )

    updated_by = Column(
        String(50),
        ForeignKey("users.user_id"),
        nullable=True
    )

    old_status = Column(String(30), nullable=True)
    new_status = Column(String(30), nullable=False)
    note = Column(Text, nullable=True)

    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )
