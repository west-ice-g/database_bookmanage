from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ReaderBase(BaseModel):
    name: str
    card_no: str
    reader_type: str = "student"
    max_borrow: int = 5
    phone: Optional[str] = None
    email: Optional[str] = None


class ReaderCreate(ReaderBase):
    pass


class ReaderUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    status: Optional[int] = None


class ReaderResponse(ReaderBase):
    id: int
    status: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
