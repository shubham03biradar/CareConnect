
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional


# User registration validation
class UserRegister(BaseModel):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    phone: Optional[str] = None


# User login validation
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Response after successful authentication
class UserResponse(BaseModel):
    user_id: str
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    role: str
    status: str

    model_config = ConfigDict(from_attributes=True)


# JWT token response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse
