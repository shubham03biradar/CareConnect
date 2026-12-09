
from sqlalchemy import Column, String, Text, TIMESTAMP, ForeignKey, text
from app.database import Base


class AssistanceRequest(Base):
    __tablename__ = "assistance_requests"

    request_id = Column(String(50), primary_key=True, index=True)

    requester_id = Column(
        String(50),
        ForeignKey("users.user_id"),
        nullable=False
    )

    category = Column(String(100), nullable=False)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    address = Column(Text, nullable=True)

    urgency = Column(String(30), server_default="normal")
    status = Column(String(30), server_default="pending")

    assigned_volunteer_id = Column(
        String(50),
        ForeignKey("users.user_id"),
        nullable=True
    )

    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )

    updated_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP")
    )
