from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class BorrowBase(BaseModel):
    reader_id: int
    book_id: int


class BorrowCreate(BorrowBase):
    pass


class BorrowReturn(BaseModel):
    pass


class BorrowResponse(BaseModel):
    id: int
    reader_id: int
    book_id: int
    borrow_date: datetime
    due_date: datetime
    return_date: Optional[datetime] = None
    status: str

    reader_name: Optional[str] = None
    book_title: Optional[str] = None

    class Config:
        from_attributes = True
