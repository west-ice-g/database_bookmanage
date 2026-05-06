from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func

from app.database import Base


class Book(Base):
    __tablename__ = "book"

    id = Column(Integer, primary_key=True, autoincrement=True)
    isbn = Column(String(20), unique=True, nullable=False)
    title = Column(String(200), nullable=False)
    author = Column(String(100), nullable=False)
    publisher = Column(String(100))
    category_id = Column(Integer, ForeignKey("category.id"))
    stock = Column(Integer, default=0)
    total = Column(Integer, default=0)
    location = Column(String(50))
    created_at = Column(DateTime, default=func.now())
