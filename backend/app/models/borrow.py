from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey, func

from app.database import Base


class Borrow(Base):
    __tablename__ = "borrow"

    id = Column(Integer, primary_key=True, autoincrement=True)
    reader_id = Column(Integer, ForeignKey("reader.id"), nullable=False)
    book_id = Column(Integer, ForeignKey("book.id"), nullable=False)
    borrow_date = Column(DateTime, nullable=False)
    due_date = Column(DateTime, nullable=False)
    return_date = Column(DateTime, nullable=True)
    status = Column(Enum("borrowed", "returned", "overdue"), default="borrowed")
