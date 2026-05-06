from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class BookBase(BaseModel):
    isbn: str
    title: str
    author: str
    publisher: Optional[str] = None
    category_id: Optional[int] = None
    stock: int = 0
    total: int = 0
    location: Optional[str] = None


class BookCreate(BookBase):
    pass


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    publisher: Optional[str] = None
    category_id: Optional[int] = None
    stock: Optional[int] = None
    total: Optional[int] = None
    location: Optional[str] = None


class BookResponse(BookBase):
    id: int
    created_at: Optional[datetime] = None
    category_name: Optional[str] = None

    class Config:
        from_attributes = True
