
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class RequestCreate(BaseModel):
    category: str = Field(min_length=2, max_length=100)
    title: str = Field(min_length=3, max_length=200)
    description: Optional[str] = None
    address: Optional[str] = None
    urgency: str = "normal"


class RequestResponse(BaseModel):
    request_id: str
    requester_id: str
    category: str
    title: str
    description: Optional[str] = None
    address: Optional[str] = None
    urgency: str
    status: str
    assigned_volunteer_id: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
