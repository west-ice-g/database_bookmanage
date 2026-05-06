from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class AdminLogin(BaseModel):
    username: str
    password: str


class AdminResponse(BaseModel):
    id: int
    username: str
    role: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    username: str
    role: str
    avatar: str = ""


class AdminMeResponse(BaseModel):
    id: int
    username: str
    role: str
    avatar: str = ""

    class Config:
        from_attributes = True
